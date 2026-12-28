# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a = False
def fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a, unit_a28d0c353178, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l340_8671252379_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l337_e2a8cb9c5b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l338_73e917c1d2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l339_697156627f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4 = False
def fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4(state, local_t2p_l550_f2642d36b1_0, local_t2p_l551_4aa9d21e64_1, local_t2p_l552_26016538c9_2, local_t2p_l553_2a47907632_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4 = True
    with state._heap.frame(state, (local_t2p_l550_f2642d36b1_0, local_t2p_l551_4aa9d21e64_1, local_t2p_l552_26016538c9_2, local_t2p_l553_2a47907632_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l553_2a47907632_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l551_4aa9d21e64_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ScriptRealmError")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l554_0f472eb6b2_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_14)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = local_t2p_l554_0f472eb6b2_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("stage")
                                _stmt_stack[-1].append(value_18)
                                value_19 = "expose"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_17, value_18, value_21)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_23 = local_t2p_l554_0f472eb6b2_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("realmId")
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l553_2a47907632_3.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("id")
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_29, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_24, value_25, value_32)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_34 = local_t2p_l554_0f472eb6b2_14
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("message")
                                _stmt_stack[-1].append(value_36)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_37 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(True)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        local_t2p_l555_dfdcbc3755_39 = value_39
                                        _roots.scopes[-1].append(local_t2p_l555_dfdcbc3755_39)
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l555_dfdcbc3755_39
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = "stringify"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_42, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        local_t2p_l556_15b400df29_46 = value_46
                                        _roots.scopes[-1].append(local_t2p_l556_15b400df29_46)
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l555_dfdcbc3755_39
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = local_t2p_l556_15b400df29_46
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_49, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        local_t2p_l557_e2803761bd_52 = value_52
                                        _roots.scopes[-1].append(local_t2p_l557_e2803761bd_52)
                                    value_54 = local_t2p_l557_e2803761bd_52
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l555_dfdcbc3755_39
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l556_15b400df29_46
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_60 = local_t2p_l553_2a47907632_3.get()
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _Cell("id")
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_63, value_64)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _roots.keep(_Vector([value_66], 1))
                                            local_t2p_l558_a50ee4c0e6_67 = _roots.bind(_Cell(value_67))
                                        value_69 = _roots.keep(local_t2p_l558_a50ee4c0e6_67)
                                        value_70 = value_69
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_55, value_57, value_59, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = value_72
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_74)
                                value_76 = value_75 + ""
                                value_77 = "script-realms: could not expose bindings in " + value_76
                                value_78 = value_77
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_35, value_36, value_80)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_82 = local_t2p_l554_0f472eb6b2_14
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell("cause")
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l553_2a47907632_3.get()
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("cause_2928")
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_86, value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_83, value_84, value_89)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_91 = local_t2p_l554_0f472eb6b2_14
                            value_92 = value_91
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _roots.keep(_Vector([value_93], 1))
                        local_t2p_l559_2c535902bc_94 = _roots.bind(_Cell(value_94))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l559_2c535902bc_94)
                    value_97 = value_96
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_13, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_100)
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l553_2a47907632_3.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l550_f2642d36b1_0.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l551_4aa9d21e64_1.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l552_26016538c9_2.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                def value_110(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2935_3126__afb372fed2(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_111 = capture0.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture1.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture2.get()
                        value_116 = _Cell(value_115)
                        return value_110(value_112, value_114, value_116)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2935_3126__afb372fed2, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2935_3126__afb372fed2), (state, capture0, capture1, capture2,))
                value_117 = _roots.keep(value_110(value_105, value_107, value_109))
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_103, value_118)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322 = False
def fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322(state, local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1, local_t2p_l566_9f1d9cc683_2, local_t2p_l567_87123bd059_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322, unit_a28d0c353178, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322 = True
    with state._heap.frame(state, (local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1, local_t2p_l566_9f1d9cc683_2, local_t2p_l567_87123bd059_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l567_87123bd059_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_2928")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l567_87123bd059_3.get()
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
                value_13 = local_t2p_l567_87123bd059_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l564_efa1141083_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l565_579a05e406_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l566_9f1d9cc683_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2934_3127__8d2fea11a8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2934_3127__8d2fea11a8, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2934_3127__8d2fea11a8), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd = False
def fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd, unit_36522bb3f655, unit_73e301235121, unit_891d62c5f64a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd = True
    with state._heap.frame(state, (local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l610_8fcb7e5587_3.get()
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
                        local_t2p_l611_023b6f0a0f_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l611_023b6f0a0f_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = local_t2p_l611_023b6f0a0f_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "fromEntries"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l612_762577214f_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l612_762577214f_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l611_023b6f0a0f_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l612_762577214f_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l613_d8b1291d46_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l613_d8b1291d46_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l613_d8b1291d46_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l611_023b6f0a0f_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l612_762577214f_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l610_8fcb7e5587_3.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("entries_2454")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l614_a15f3c9119_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l614_a15f3c9119_33)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_35 = local_t2p_l614_a15f3c9119_33
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = "map"
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_37,))
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_36, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l615_35d3ad9da5_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l615_35d3ad9da5_40)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_42 = local_t2p_l614_a15f3c9119_33
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l615_35d3ad9da5_40
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_43, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l616_95e6760c10_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l616_95e6760c10_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = local_t2p_l616_95e6760c10_46
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l614_a15f3c9119_33
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l615_35d3ad9da5_40
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_54 = _Cell("")
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("([name,value])=>[name,{value,enumerable:true,writable:false,configurable:false}]")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(False)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(True)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l607_d1388aeabe_0.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        def value_61(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_2790____93dccea848(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_62 = capture0.get()
                                                value_63 = _Cell(value_62)
                                                return value_61(value_63)
                                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_2790____93dccea848, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_2790____93dccea848), (state, capture0,))
                                        value_64 = _roots.keep(value_61(value_60))
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_54, value_55, value_56, value_57, value_58, value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _roots.keep(_Vector([value_67], 1))
                                        local_t2p_l617_d121c3d9aa_68 = _roots.bind(_Cell(value_68))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_70 = _roots.keep(local_t2p_l617_d121c3d9aa_68)
                                    value_71 = value_70
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_49, value_51, value_53, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = value_73
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _roots.keep(_Vector([value_75], 1))
                            local_t2p_l618_d76d2823e2_76 = _roots.bind(_Cell(value_76))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l618_d76d2823e2_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l607_d1388aeabe_0.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l608_0813a5c274_1.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l609_8eb6f84026_2.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                def value_93(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_94 = capture0.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture1.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture2.get()
                        value_99 = _Cell(value_98)
                        return value_93(value_95, value_97, value_99)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f), (state, capture0, capture1, capture2,))
                value_100 = _roots.keep(value_93(value_88, value_90, value_92))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_86, value_101)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270 = False
def fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270 = True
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
                value_7 = _Cell("name_2497")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l669_b5eb9cb06d_3.get()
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
                value_13 = local_t2p_l669_b5eb9cb06d_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l666_e16dd55cc3_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l667_78a377b956_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l668_105b601752_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2496_2502__c30cc0b2e5), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91 = False
def fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4):
    "Generated function: fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91"
    global _linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91, unit_8bbb157562b1, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91 = True
    with state._heap.frame(state, (local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l749_43b5bcfde9_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l750_a99328a5cb_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l751_0ff01b33b6_10 = value_10
                _roots.scopes[-1].append(local_t2p_l751_0ff01b33b6_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l751_0ff01b33b6_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:2408:2416:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l750_a99328a5cb_4.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, value_16, value_21)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_23 = local_t2p_l751_0ff01b33b6_10
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("bindings_2408")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("bindings")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, value_25, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_29 = local_t2p_l751_0ff01b33b6_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l746_59fb67cb5d_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l747_6887dac200_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l748_c69dc87999_2.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _Cell(value_38)
                                    value_40 = capture1.get()
                                    value_41 = _Cell(value_40)
                                    value_42 = capture2.get()
                                    value_43 = _Cell(value_42)
                                    return value_37(value_39, value_41, value_43)
                                return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_2401_2408_2416__a755a37329), (state, capture0, capture1, capture2,))
                            value_44 = _roots.keep(value_37(value_32, value_34, value_36))
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_30, value_45)
                            _stmt_stack[-1].append(value_46)
                            raise _Return(value_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l752_f592c34038_46 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l751_0ff01b33b6_10
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l752_f592c34038_46.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_49, value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_53 = local_t2p_l751_0ff01b33b6_10
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    raise _Return(value_55)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1 = False
def fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1(state, local_t2p_l954_f29885f9c6_0, local_t2p_l955_ed4038ec66_1, local_t2p_l956_b36f784e82_2, local_t2p_l957_c869e195b8_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1, unit_a28d0c353178, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1 = True
    with state._heap.frame(state, (local_t2p_l954_f29885f9c6_0, local_t2p_l955_ed4038ec66_1, local_t2p_l956_b36f784e82_2, local_t2p_l957_c869e195b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l957_c869e195b8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l954_f29885f9c6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l955_ed4038ec66_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l956_b36f784e82_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a75de213592d.fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_async_3134_3319_4345__bd35c2967a), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_6, value_21, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b = False
def fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b(state, local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b = True
    with state._heap.frame(state, (local_t2p_l982_9f3ce3e41f_0, local_t2p_l983_a39571ced0_1, local_t2p_l984_4cbc439eff_2, local_t2p_l985_b7ab385b8e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = _Cell("URL")
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(True)
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l985_b7ab385b8e_3.get()
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = _Cell(value_9)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell("script_3142")
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, value_11)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell("url")
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = local_t2p_l985_b7ab385b8e_3.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("pageDocument")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell("baseURI")
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_23, value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _roots.keep(_Vector([value_16, value_26], 2))
                                    local_t2p_l986_7abf4359b2_27 = _roots.bind(_Cell(value_27))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l986_7abf4359b2_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_8, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("href")
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            local_t2p_l987_128bf4d0e4_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l987_128bf4d0e4_35)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l985_b7ab385b8e_3.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("url_3192")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l987_128bf4d0e4_35
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_41, value_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = local_t2p_l987_128bf4d0e4_35
                        value_46 = value_45
                    value_47 = _roots.keep(value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l985_b7ab385b8e_3.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l982_9f3ce3e41f_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l983_a39571ced0_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l984_4cbc439eff_2.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture2.get()
                        value_62 = _Cell(value_61)
                        return value_56(value_58, value_60, value_62)
                    return _Function(fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1), (state, capture0, capture1, capture2,))
                value_63 = _roots.keep(value_56(value_51, value_53, value_55))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_49, value_64)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_6968____72b630295f = False
def fn_resource_0_mjs_t2p_call_6968____72b630295f(state, local_t2p_l1238_cfe46f1cdd_0, local_t2p_l1239_e2d518f83b_1, local_t2p_l1240_56958605a0_2, local_t2p_l1241_07ee27cf61_3):
    "Generated function: fn_resource_0_mjs_t2p_call_6968____72b630295f"
    global _linked_fn_resource_0_mjs_t2p_call_6968____72b630295f, unit_2a4ff9200202
    if not _linked_fn_resource_0_mjs_t2p_call_6968____72b630295f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        _linked_fn_resource_0_mjs_t2p_call_6968____72b630295f = True
    with state._heap.frame(state, (local_t2p_l1238_cfe46f1cdd_0, local_t2p_l1239_e2d518f83b_1, local_t2p_l1240_56958605a0_2, local_t2p_l1241_07ee27cf61_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1241_07ee27cf61_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1238_cfe46f1cdd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1239_e2d518f83b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1240_56958605a0_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_6968____4f280d2303(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92 = False
def fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92"
    global _linked_fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92, unit_2d3b924127bd, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l1383_af411e62a2_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l1383_af411e62a2_3)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = _Cell("Error")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1384_fdd4fd397e_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1384_fdd4fd397e_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1383_af411e62a2_3
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1384_fdd4fd397e_7
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        def value_14(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_7726____b701984a6f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_15 = capture0.get()
                                value_16 = _Cell(value_15)
                                value_17 = capture1.get()
                                value_18 = _storage._copy_1aae260824799b(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_14(value_16, value_19)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_7726____b701984a6f, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_7726____b701984a6f), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_14(value_11, value_13))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1384_fdd4fd397e_7
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_9, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1385_7ba36f6e3a_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1385_7ba36f6e3a_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l1385_7ba36f6e3a_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("prototype")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l1386_3afbee3b07_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l1386_3afbee3b07_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l1383_af411e62a2_3
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l1385_7ba36f6e3a_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l1385_7ba36f6e3a_24
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_10283____61662d23e0 = False
def fn_resource_0_mjs_t2p_call_10283____61662d23e0(state, local_t2p_l1420_5cc24457d0_0, local_t2p_l1421_7a7f85c6ff_1, local_t2p_l1422_0c1ef68a4a_2, local_t2p_l1423_b61c97da51_3, local_t2p_l1424_668479c746_4, local_t2p_l1425_1dcc05f7da_5, local_t2p_l1426_ff7fc8d328_6, local_t2p_l1427_6d872f23b1_7):
    "Generated function: fn_resource_0_mjs_t2p_call_10283____61662d23e0"
    global _linked_fn_resource_0_mjs_t2p_call_10283____61662d23e0, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_10283____61662d23e0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_10283____61662d23e0 = True
    with state._heap.frame(state, (local_t2p_l1420_5cc24457d0_0, local_t2p_l1421_7a7f85c6ff_1, local_t2p_l1422_0c1ef68a4a_2, local_t2p_l1423_b61c97da51_3, local_t2p_l1424_668479c746_4, local_t2p_l1425_1dcc05f7da_5, local_t2p_l1426_ff7fc8d328_6, local_t2p_l1427_6d872f23b1_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1420_5cc24457d0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1421_7a7f85c6ff_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1422_0c1ef68a4a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1423_b61c97da51_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1427_6d872f23b1_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1424_668479c746_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1425_1dcc05f7da_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_10283____243661f576(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_8284____37212e3845 = False
def fn_resource_0_mjs_t2p_call_8284____37212e3845(state, local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4, local_t2p_l1587_003c71ccc2_5):
    "Generated function: fn_resource_0_mjs_t2p_call_8284____37212e3845"
    global _linked_fn_resource_0_mjs_t2p_call_8284____37212e3845, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_8284____37212e3845:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_8284____37212e3845 = True
    with state._heap.frame(state, (local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2, local_t2p_l1585_321631bf4c_3, local_t2p_l1586_768e866e13_4, local_t2p_l1587_003c71ccc2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1582_c8f5bd2fef_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1583_a645ce4491_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1587_003c71ccc2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1584_dc044e874b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1585_321631bf4c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1587_003c71ccc2_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1587_003c71ccc2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_8284____6956285d8c(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_15809____a88a6921df = False
def fn_resource_0_mjs_t2p_call_15809____a88a6921df(state, local_t2p_l2124_0126ad29f4_0, local_t2p_l2125_8e365ce96a_1, local_t2p_l2126_883c1cfee5_2, local_t2p_l2127_9e69c2e225_3, local_t2p_l2128_b9cd7f34da_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15809____a88a6921df"
    global _linked_fn_resource_0_mjs_t2p_call_15809____a88a6921df, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_15809____a88a6921df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_15809____a88a6921df = True
    with state._heap.frame(state, (local_t2p_l2124_0126ad29f4_0, local_t2p_l2125_8e365ce96a_1, local_t2p_l2126_883c1cfee5_2, local_t2p_l2127_9e69c2e225_3, local_t2p_l2128_b9cd7f34da_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2124_0126ad29f4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2125_8e365ce96a_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2126_883c1cfee5_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2127_9e69c2e225_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2128_b9cd7f34da_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a75de213592d.fn_resource_0_mjs_t2p_method_15809____b885762363(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_15854____79d888bcec = False
def fn_resource_0_mjs_t2p_call_15854____79d888bcec(state, local_t2p_l2139_af7692fc3a_0, local_t2p_l2140_a332380b36_1, local_t2p_l2141_f343ed8047_2, local_t2p_l2142_9ddc4df635_3, local_t2p_l2143_af3c324277_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15854____79d888bcec"
    global _linked_fn_resource_0_mjs_t2p_call_15854____79d888bcec, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_15854____79d888bcec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_15854____79d888bcec = True
    with state._heap.frame(state, (local_t2p_l2139_af7692fc3a_0, local_t2p_l2140_a332380b36_1, local_t2p_l2141_f343ed8047_2, local_t2p_l2142_9ddc4df635_3, local_t2p_l2143_af3c324277_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2139_af7692fc3a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2140_a332380b36_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2141_f343ed8047_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2142_9ddc4df635_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2143_af3c324277_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_method_15854____16fc9c5b38(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_16257____ae90b4e125 = False
def fn_resource_0_mjs_t2p_fn_16257____ae90b4e125(state, local_t2p_l2163_6d3055cabd_0, local_t2p_l2164_d42d538b08_1, local_t2p_l2165_2db45e4e8b_2, local_t2p_l2166_d0676de4a1_3, local_t2p_l2167_87c3888e67_4, local_t2p_l2168_ed4a0afd03_5, local_t2p_l2169_c902aa9eac_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_16257____ae90b4e125"
    global _linked_fn_resource_0_mjs_t2p_fn_16257____ae90b4e125, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_16257____ae90b4e125:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_16257____ae90b4e125 = True
    with state._heap.frame(state, (local_t2p_l2163_6d3055cabd_0, local_t2p_l2164_d42d538b08_1, local_t2p_l2165_2db45e4e8b_2, local_t2p_l2166_d0676de4a1_3, local_t2p_l2167_87c3888e67_4, local_t2p_l2168_ed4a0afd03_5, local_t2p_l2169_c902aa9eac_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2169_c902aa9eac_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2170_7df8a7419c_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        local_t2p_l2171_ce8cce2c40_11 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_13 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l2170_7df8a7419c_10.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_16, value_17)
                                    _stmt_stack[-1].append(value_18)
                                    local_t2p_l2171_ce8cce2c40_11.value = value_18
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_14:
                                if value_14.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2172_eb77ed1e84_18 = _roots.bind(_Cell(value_14.value))
                                        with _roots.heap.statement_context:
                                            value_20 = None
                                            try:
                                                try:
                                                    def value_22():
                                                        with _roots.heap.statement_context:
                                                            value_23 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_25 = local_t2p_l2170_7df8a7419c_10.get()
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = _Cell(value_25)
                                                                        _stmt_stack[-1].append(value_26)
                                                                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_26)
                                                                except _Thrown as value_24:
                                                                    if value_24.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2173_c718be7f16_27 = _roots.bind(_Cell(value_24.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_24:
                                                                value_23 = value_24
                                                            if not isinstance(value_23, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_23):
                                                                        pass
                                                                except BaseException as value_24:
                                                                    value_23 = value_24
                                                            if value_23 is not None:
                                                                raise value_23
                                                    value_22()
                                                except _Thrown as value_21:
                                                    if value_21.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2174_e12d54565e_28 = _roots.bind(_Cell(value_21.value))
                                                    else:
                                                        raise
                                            except BaseException as value_21:
                                                value_20 = value_21
                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_20):
                                                        pass
                                                except BaseException as value_21:
                                                    value_20 = value_21
                                            if value_20 is not None:
                                                raise value_20
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = local_t2p_l2172_eb77ed1e84_18.get()
                                            _stmt_stack[-1].append(value_30)
                                            raise _Thrown("_exception_1aae260824799b", value_30, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_14:
                            value_13 = value_14
                        if not isinstance(value_13, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_13):
                                    pass
                            except BaseException as value_14:
                                value_13 = value_14
                        if value_13 is not None:
                            raise value_13
                    value_31 = local_t2p_l2171_ce8cce2c40_11.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
                local_t2p_l2175_b072bcca05_32 = value_32
                _roots.scopes[-1].append(local_t2p_l2175_b072bcca05_32)
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l2170_7df8a7419c_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_35, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = _Cell("node")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l2176_62e1e9d264_40 = value_40
                _roots.scopes[-1].append(local_t2p_l2176_62e1e9d264_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l2176_62e1e9d264_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2164_d42d538b08_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2175_b072bcca05_32
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l2165_2db45e4e8b_2.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _roots.keep(_Vector([value_51, value_55], 2))
                        local_t2p_l2177_1529e6bfb8_56 = _roots.bind(_Cell(value_56))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l2177_1529e6bfb8_56)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_47, value_49, value_60, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l2176_62e1e9d264_40
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                with _roots.heap.scope_context:
                    try:
                        value_70 = 0.0
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_70,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_69, value_74)
                value_76 = value_75
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_76,))
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_78)
                if value_79:
                    with _roots.heap.scope_context:
                        try:
                            value_81 = _Vector([], 0)
                            local_t2p_l2178_38b58ab1e0_81 = _roots.bind(_Cell(value_81))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l2178_38b58ab1e0_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_80 = value_86
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = local_t2p_l2176_62e1e9d264_40
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _roots.keep(_Vector([value_90], 1))
                            local_t2p_l2179_f924bfa8a1_91 = _roots.bind(_Cell(value_91))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = _roots.keep(local_t2p_l2179_f924bfa8a1_91)
                        value_94 = value_93
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_95)
                    _stmt_stack[-1].append(value_96)
                    value_80 = value_96
                raise _Return(value_80)
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_97)
                raise _Return(value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_15937____5913ebae38 = False
def fn_resource_0_mjs_t2p_fn_15937____5913ebae38(state, local_t2p_l2213_3f617efb4d_0, local_t2p_l2214_f5d40c78d1_1, local_t2p_l2215_cc92003ec6_2, local_t2p_l2216_a79b808d12_3, local_t2p_l2217_917c6f84b1_4, local_t2p_l2218_286f39190c_5, local_t2p_l2219_71a3c29293_6, local_t2p_l2220_a1cb645d3d_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_15937____5913ebae38"
    global _linked_fn_resource_0_mjs_t2p_fn_15937____5913ebae38, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_891d62c5f64a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_fn_15937____5913ebae38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_fn_15937____5913ebae38 = True
    with state._heap.frame(state, (local_t2p_l2213_3f617efb4d_0, local_t2p_l2214_f5d40c78d1_1, local_t2p_l2215_cc92003ec6_2, local_t2p_l2216_a79b808d12_3, local_t2p_l2217_917c6f84b1_4, local_t2p_l2218_286f39190c_5, local_t2p_l2219_71a3c29293_6, local_t2p_l2220_a1cb645d3d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("record")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2221_8df52da5c4_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2221_8df52da5c4_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = _Cell("branch")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2222_483c1c1ad0_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2222_483c1c1ad0_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("active")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2223_9cfcc964e7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2223_9cfcc964e7_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = _Cell("children")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l2224_9f4ab76236_23 = value_23
                _roots.scopes[-1].append(local_t2p_l2224_9f4ab76236_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l2221_8df52da5c4_11
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l2214_f5d40c78d1_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("records")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l2225_53e40170c7_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l2225_53e40170c7_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_32 = local_t2p_l2225_53e40170c7_30
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "get"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_33, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l2226_f180f521b0_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l2226_f180f521b0_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l2225_53e40170c7_30
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l2226_f180f521b0_37
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_40, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l2227_2bd3d90331_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l2227_2bd3d90331_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = local_t2p_l2227_2bd3d90331_43
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l2225_53e40170c7_30
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l2226_f180f521b0_37
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    with _roots.heap.scope_context:
                        try:
                            value_51 = local_t2p_l2219_71a3c29293_6.get()
                            value_52 = _Cell(value_51)
                            value_53 = _Vector([value_52], 1)
                            local_t2p_l2228_f8682416b5_53 = _roots.bind(_Cell(value_53))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l2228_f8682416b5_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_46, value_48, value_50, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_60)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_62 = local_t2p_l2221_8df52da5c4_11
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                                _stmt_stack[-1].append(value_64)
                                local_t2p_l2229_0b4e5c2943_64 = value_64
                                _roots.scopes[-1].append(local_t2p_l2229_0b4e5c2943_64)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = local_t2p_l2229_0b4e5c2943_64
                            value_67 = value_66.tag
                            value_68 = value_67 == 0
                            value_69 = value_68
                            if not value_68:
                                value_70 = local_t2p_l2229_0b4e5c2943_64
                                value_71 = value_70.tag
                                value_72 = value_71 == 1
                                value_69 = value_72
                            if value_69:
                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_74)
                                value_73 = value_74
                            else:
                                value_75 = local_t2p_l2229_0b4e5c2943_64
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell("spec")
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_76, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_73 = value_78
                            value_79 = _roots.keep(value_73)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = 0.0
                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_81,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_83)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_80, value_85)
                        value_87 = value_86
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l2230_93866a0b9b_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l2230_93866a0b9b_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l2230_93866a0b9b_88
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_91)
                    if value_92:
                        value_94 = local_t2p_l2230_93866a0b9b_88
                        value_93 = value_94
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_95 = local_t2p_l2220_a1cb645d3d_7.get()
                                local_t2p_l2231_9b2a490b24_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l2231_9b2a490b24_95)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l2231_9b2a490b24_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = "has"
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_99,))
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_98, value_101)
                                _stmt_stack[-1].append(value_102)
                                local_t2p_l2232_404e9e3f0f_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l2232_404e9e3f0f_102)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_104 = local_t2p_l2231_9b2a490b24_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l2232_404e9e3f0f_102
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_105, value_107)
                                _stmt_stack[-1].append(value_108)
                                local_t2p_l2233_2bdeed0a57_108 = value_108
                                _roots.scopes[-1].append(local_t2p_l2233_2bdeed0a57_108)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = local_t2p_l2233_2bdeed0a57_108
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l2231_9b2a490b24_95
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l2232_404e9e3f0f_102
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            with _roots.heap.scope_context:
                                try:
                                    value_116 = local_t2p_l2219_71a3c29293_6.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = _Vector([value_117], 1)
                                    local_t2p_l2234_5f94661316_118 = _roots.bind(_Cell(value_118))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_120 = _roots.keep(local_t2p_l2234_5f94661316_118)
                                value_121 = value_120
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_111, value_113, value_115, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = value_123
                        value_93 = value_124
                    value_125 = _roots.keep(value_93)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_126)
                if value_127:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_128 = 0.0
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_128,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_130)
                            value_131 = value_130
                        _roots.operands[0].append(value_131)
                        return value_131
                    except (_Return, _Thrown) as _stmt_error:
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
                value_132 = local_t2p_l2222_483c1c1ad0_15
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("Set")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(True)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_134, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                with _roots.heap.scope_context:
                    try:
                        value_138 = local_t2p_l2220_a1cb645d3d_7.get()
                        value_139 = _Cell(value_138)
                        value_140 = _Vector([value_139], 1)
                        local_t2p_l2235_c0d4f60c97_140 = _roots.bind(_Cell(value_140))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l2235_c0d4f60c97_140)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_137, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_146)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_148 = local_t2p_l2222_483c1c1ad0_15
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                        _stmt_stack[-1].append(value_150)
                        local_t2p_l2236_4678a28fb0_150 = value_150
                        _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_150)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_152 = local_t2p_l2236_4678a28fb0_150
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = "add"
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_153, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l2237_6750f387a5_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l2237_6750f387a5_157)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_159 = local_t2p_l2236_4678a28fb0_150
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l2237_6750f387a5_157
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_160, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l2238_9b79c57cb6_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = local_t2p_l2238_9b79c57cb6_163
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = local_t2p_l2236_4678a28fb0_150
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l2237_6750f387a5_157
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    with _roots.heap.scope_context:
                        try:
                            value_171 = local_t2p_l2219_71a3c29293_6.get()
                            value_172 = _Cell(value_171)
                            value_173 = _Vector([value_172], 1)
                            local_t2p_l2239_37526dad64_173 = _roots.bind(_Cell(value_173))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_175 = _roots.keep(local_t2p_l2239_37526dad64_173)
                        value_176 = value_175
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_166, value_168, value_170, value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = value_178
            except (_Return, _Thrown) as _stmt_error:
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
                value_180 = local_t2p_l2223_9cfcc964e7_19
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("Set")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_186 = local_t2p_l2214_f5d40c78d1_1.get()
                                local_t2p_l2240_ef94eb23d6_186 = value_186
                                _roots.scopes[-1].append(local_t2p_l2240_ef94eb23d6_186)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l2240_ef94eb23d6_186
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = "entriesOfSlot"
                                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_190,))
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_189, value_192)
                                _stmt_stack[-1].append(value_193)
                                local_t2p_l2241_fc2f39dc5b_193 = value_193
                                _roots.scopes[-1].append(local_t2p_l2241_fc2f39dc5b_193)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_195 = local_t2p_l2240_ef94eb23d6_186
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = local_t2p_l2241_fc2f39dc5b_193
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_196, value_198)
                                _stmt_stack[-1].append(value_199)
                                local_t2p_l2242_5801068fa5_199 = value_199
                                _roots.scopes[-1].append(local_t2p_l2242_5801068fa5_199)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_201 = local_t2p_l2242_5801068fa5_199
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = local_t2p_l2240_ef94eb23d6_186
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l2241_fc2f39dc5b_193
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            with _roots.heap.scope_context:
                                try:
                                    value_207 = local_t2p_l2219_71a3c29293_6.get()
                                    value_208 = _Cell(value_207)
                                    value_209 = _Vector([value_208], 1)
                                    local_t2p_l2243_4c84cda429_209 = _roots.bind(_Cell(value_209))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_211 = _roots.keep(local_t2p_l2243_4c84cda429_209)
                                value_212 = value_211
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_202, value_204, value_206, value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = value_214
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _roots.keep(_Vector([value_216], 1))
                        local_t2p_l2244_fba5a58686_217 = _roots.bind(_Cell(value_217))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_219 = _roots.keep(local_t2p_l2244_fba5a58686_217)
                    value_220 = value_219
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_185, value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_223)
            except (_Return, _Thrown) as _stmt_error:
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
                value_225 = local_t2p_l2224_9f4ab76236_23
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_227 = _Vector([], 0)
                                        local_t2p_l2245_ae922251fc_227 = _roots.bind(_Cell(value_227))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_229 = _roots.keep(local_t2p_l2245_ae922251fc_227)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        def value_231():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_232 = local_t2p_l2214_f5d40c78d1_1.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = _Cell(value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell("records")
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_233, value_234)
                                                    _stmt_stack[-1].append(value_235)
                                                    local_t2p_l2246_14a87b5388_235 = value_235
                                                    _roots.scopes[-1].append(local_t2p_l2246_14a87b5388_235)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_237 = local_t2p_l2246_14a87b5388_235
                                                    value_238 = _Cell(value_237)
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = "entries"
                                                    value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_239,))
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = _Cell(value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_238, value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    local_t2p_l2247_5465214602_242 = value_242
                                                    _roots.scopes[-1].append(local_t2p_l2247_5465214602_242)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_244 = local_t2p_l2246_14a87b5388_235
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = local_t2p_l2247_5465214602_242
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_245, value_247)
                                                    _stmt_stack[-1].append(value_248)
                                                    local_t2p_l2248_74cce6a289_248 = value_248
                                                    _roots.scopes[-1].append(local_t2p_l2248_74cce6a289_248)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_250 = local_t2p_l2248_74cce6a289_248
                                                value_251 = _Cell(value_250)
                                                _stmt_stack[-1].append(value_251)
                                                value_252 = local_t2p_l2246_14a87b5388_235
                                                value_253 = _Cell(value_252)
                                                _stmt_stack[-1].append(value_253)
                                                value_254 = local_t2p_l2247_5465214602_242
                                                value_255 = _Cell(value_254)
                                                _stmt_stack[-1].append(value_255)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_256 = _Vector([], 0)
                                                        local_t2p_l2249_a7ee77522f_256 = _roots.bind(_Cell(value_256))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_258 = _roots.keep(local_t2p_l2249_a7ee77522f_256)
                                                    value_259 = value_258
                                                value_260 = _Cell(value_259)
                                                _stmt_stack[-1].append(value_260)
                                                value_261 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_251, value_253, value_255, value_260)
                                                _stmt_stack[-1].append(value_261)
                                                value_262 = value_261
                                            return value_262
                                        value_263 = _roots.keep(value_231())
                                        value_264 = _Cell(value_263)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_230, value_264)
                                    value_266 = _roots.keep(local_t2p_l2245_ae922251fc_227)
                                    value_267 = value_266
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_268)
                                _stmt_stack[-1].append(value_269)
                                local_t2p_l2250_bc78649bad_269 = value_269
                                _roots.scopes[-1].append(local_t2p_l2250_bc78649bad_269)
                            _stmt_stack.append([])
                            try:
                                value_271 = local_t2p_l2250_bc78649bad_269
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = "filter"
                                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_273,))
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_272, value_275)
                                _stmt_stack[-1].append(value_276)
                                local_t2p_l2251_949fac3eb5_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l2251_949fac3eb5_276)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_278 = local_t2p_l2250_bc78649bad_269
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = local_t2p_l2251_949fac3eb5_276
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_279, value_281)
                                _stmt_stack[-1].append(value_282)
                                local_t2p_l2252_a76c7c5586_282 = value_282
                                _roots.scopes[-1].append(local_t2p_l2252_a76c7c5586_282)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_284 = local_t2p_l2252_a76c7c5586_282
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l2250_bc78649bad_269
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = local_t2p_l2251_949fac3eb5_276
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_290 = _Cell("")
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _Cell("([,candidate])=>candidate.spec!==void 0&&candidate.parent===name")
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = _Cell(False)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _Cell(True)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = local_t2p_l2213_3f617efb4d_0.get()
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell(value_295)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = local_t2p_l2219_71a3c29293_6.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    def value_299(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_16183____6441e338e2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_300 = capture0.get()
                                            value_301 = _Cell(value_300)
                                            value_302 = capture1.get()
                                            value_303 = _storage._copy_1aae260824799b(value_302, True)
                                            value_304 = _Cell(value_303)
                                            return value_299(value_301, value_304)
                                        return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_16183____6441e338e2, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_16183____6441e338e2), (state, capture0, capture1,))
                                    value_305 = _roots.keep(value_299(value_296, value_298))
                                    value_306 = _Cell(value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_290, value_291, value_292, value_293, value_294, value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _roots.keep(_Vector([value_308], 1))
                                    local_t2p_l2253_3096a5c0b8_309 = _roots.bind(_Cell(value_309))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_311 = _roots.keep(local_t2p_l2253_3096a5c0b8_309)
                                value_312 = value_311
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_285, value_287, value_289, value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = value_314
                        local_t2p_l2254_daef655804_315 = value_315
                        _roots.scopes[-1].append(local_t2p_l2254_daef655804_315)
                    _stmt_stack.append([])
                    try:
                        value_317 = local_t2p_l2254_daef655804_315
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = "flatMap"
                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_319,))
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_318, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l2255_f5ea7e0899_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l2255_f5ea7e0899_322)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_324 = local_t2p_l2254_daef655804_315
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l2255_f5ea7e0899_322
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_325, value_327)
                        _stmt_stack[-1].append(value_328)
                        local_t2p_l2256_ff1c995bc5_328 = value_328
                        _roots.scopes[-1].append(local_t2p_l2256_ff1c995bc5_328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_330 = local_t2p_l2256_ff1c995bc5_328
                    value_331 = _Cell(value_330)
                    _stmt_stack[-1].append(value_331)
                    value_332 = local_t2p_l2254_daef655804_315
                    value_333 = _Cell(value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = local_t2p_l2255_f5ea7e0899_322
                    value_335 = _Cell(value_334)
                    _stmt_stack[-1].append(value_335)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_336 = _Cell("")
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(1.0)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell("([child])=>{const node=buildSlot(child,branch);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(False)
                            _stmt_stack[-1].append(value_339)
                            value_340 = _Cell(True)
                            _stmt_stack[-1].append(value_340)
                            value_341 = local_t2p_l2213_3f617efb4d_0.get()
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = local_t2p_l2215_cc92003ec6_2.get()
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = local_t2p_l2222_483c1c1ad0_15
                            value_346 = _Cell(value_345)
                            _stmt_stack[-1].append(value_346)
                            def value_347(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_16257____6c055a238d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_348 = capture0.get()
                                    value_349 = _Cell(value_348)
                                    value_350 = capture1.get()
                                    value_351 = _Cell(value_350)
                                    value_352 = capture2.get()
                                    value_353 = _Cell(value_352)
                                    return value_347(value_349, value_351, value_353)
                                return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_16257____6c055a238d, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_16257____6c055a238d), (state, capture0, capture1, capture2,))
                            value_354 = _roots.keep(value_347(value_342, value_344, value_346))
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_336, value_337, value_338, value_339, value_340, value_355)
                            _stmt_stack[-1].append(value_356)
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = _roots.keep(_Vector([value_357], 1))
                            local_t2p_l2257_6d9a03741a_358 = _roots.bind(_Cell(value_358))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_360 = _roots.keep(local_t2p_l2257_6d9a03741a_358)
                        value_361 = value_360
                    value_362 = _Cell(value_361)
                    _stmt_stack[-1].append(value_362)
                    value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_331, value_333, value_335, value_362)
                    _stmt_stack[-1].append(value_363)
                    value_364 = value_363
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_365)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_367 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_367)
                        local_t2p_l2258_4d645b49bd_367 = value_367
                        _roots.scopes[-1].append(local_t2p_l2258_4d645b49bd_367)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_369 = local_t2p_l2258_4d645b49bd_367
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell("type")
                        _stmt_stack[-1].append(value_371)
                        value_372 = "slot"
                        value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_372,))
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_370, value_371, value_374)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_376 = local_t2p_l2258_4d645b49bd_367
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell("name")
                        _stmt_stack[-1].append(value_378)
                        value_379 = local_t2p_l2219_71a3c29293_6.get()
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_377, value_378, value_380)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_382 = local_t2p_l2258_4d645b49bd_367
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell("kind")
                        _stmt_stack[-1].append(value_384)
                        value_385 = local_t2p_l2221_8df52da5c4_11
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell("spec")
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_388, value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = _Cell("kind")
                        _stmt_stack[-1].append(value_392)
                        value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_391, value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_383, value_384, value_394)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_396 = local_t2p_l2258_4d645b49bd_367
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell("scope")
                        _stmt_stack[-1].append(value_398)
                        value_399 = local_t2p_l2221_8df52da5c4_11
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell("spec")
                        _stmt_stack[-1].append(value_403)
                        value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_402, value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell("scope")
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_405, value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_397, value_398, value_408)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_410 = local_t2p_l2258_4d645b49bd_367
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = local_t2p_l2221_8df52da5c4_11
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_413)
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell("declaredBy")
                        _stmt_stack[-1].append(value_416)
                        value_417 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_415, value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        with _roots.heap.scope_context:
                            try:
                                value_419 = 0.0
                                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_419,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_421)
                            value_422 = value_421
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_418, value_423)
                        value_425 = value_424
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_425,))
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_427)
                        if value_428:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_430 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_430)
                                    local_t2p_l2259_01420724b8_430 = value_430
                                    _roots.scopes[-1].append(local_t2p_l2259_01420724b8_430)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_432 = local_t2p_l2259_01420724b8_430
                                value_433 = value_432
                            value_429 = value_433
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_434 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_434)
                                    local_t2p_l2260_0b6b92a911_434 = value_434
                                    _roots.scopes[-1].append(local_t2p_l2260_0b6b92a911_434)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_436 = local_t2p_l2260_0b6b92a911_434
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    value_438 = _Cell("declaredBy")
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = local_t2p_l2221_8df52da5c4_11
                                    value_440 = _Cell(value_439)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440)
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell("declaredBy")
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_442, value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = _Cell(value_444)
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_437, value_438, value_445)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_447 = local_t2p_l2260_0b6b92a911_434
                                value_448 = value_447
                            value_429 = value_448
                        value_449 = _Cell(value_429)
                        _stmt_stack[-1].append(value_449)
                        value_450 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_411, value_449)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_451 = local_t2p_l2258_4d645b49bd_367
                        value_452 = _Cell(value_451)
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell("occupants")
                        _stmt_stack[-1].append(value_453)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_454 = local_t2p_l2221_8df52da5c4_11
                                value_455 = _Cell(value_454)
                                _stmt_stack[-1].append(value_455)
                                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                _stmt_stack[-1].append(value_456)
                                value_457 = _Cell(value_456)
                                _stmt_stack[-1].append(value_457)
                                value_458 = _Cell("entries")
                                _stmt_stack[-1].append(value_458)
                                value_459 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_457, value_458)
                                _stmt_stack[-1].append(value_459)
                                local_t2p_l2261_060daab1a6_459 = value_459
                                _roots.scopes[-1].append(local_t2p_l2261_060daab1a6_459)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_461 = local_t2p_l2261_060daab1a6_459
                                value_462 = _Cell(value_461)
                                _stmt_stack[-1].append(value_462)
                                value_463 = "map"
                                value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_463,))
                                _stmt_stack[-1].append(value_464)
                                value_465 = _Cell(value_464)
                                _stmt_stack[-1].append(value_465)
                                value_466 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_462, value_465)
                                _stmt_stack[-1].append(value_466)
                                local_t2p_l2262_1bffba8a5f_466 = value_466
                                _roots.scopes[-1].append(local_t2p_l2262_1bffba8a5f_466)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_468 = local_t2p_l2261_060daab1a6_459
                                value_469 = _Cell(value_468)
                                _stmt_stack[-1].append(value_469)
                                value_470 = local_t2p_l2262_1bffba8a5f_466
                                value_471 = _Cell(value_470)
                                _stmt_stack[-1].append(value_471)
                                value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_469, value_471)
                                _stmt_stack[-1].append(value_472)
                                local_t2p_l2263_2b24e2487d_472 = value_472
                                _roots.scopes[-1].append(local_t2p_l2263_2b24e2487d_472)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_474 = local_t2p_l2263_2b24e2487d_472
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = local_t2p_l2261_060daab1a6_459
                            value_477 = _Cell(value_476)
                            _stmt_stack[-1].append(value_477)
                            value_478 = local_t2p_l2262_1bffba8a5f_466
                            value_479 = _Cell(value_478)
                            _stmt_stack[-1].append(value_479)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_480 = _Cell("")
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = _Cell("entry=>({...entry.registrant===void 0?{}:{registrant:entry.registrant},...entry.options.key===void 0?{}:{key:entry.options.key},...entry.options.id===void 0?{}:{id:entry.options.id},...entry.options.order===void 0?{}:{order:entry.options.order},priority:entry.options.priority??0,active:active.has(entry)})")
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = _Cell(False)
                                    _stmt_stack[-1].append(value_483)
                                    value_484 = _Cell(True)
                                    _stmt_stack[-1].append(value_484)
                                    value_485 = local_t2p_l2213_3f617efb4d_0.get()
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = _Cell(value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = local_t2p_l2223_9cfcc964e7_19
                                    value_488 = _Cell(value_487)
                                    _stmt_stack[-1].append(value_488)
                                    def value_489(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_a75de213592d.fn_resource_0_mjs_t2p_call_16500____57f6b12aac(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_490 = capture0.get()
                                            value_491 = _Cell(value_490)
                                            value_492 = capture1.get()
                                            value_493 = _Cell(value_492)
                                            return value_489(value_491, value_493)
                                        return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_16500____57f6b12aac, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_16500____57f6b12aac), (state, capture0, capture1,))
                                    value_494 = _roots.keep(value_489(value_486, value_488))
                                    value_495 = _Cell(value_494)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_480, value_481, value_482, value_483, value_484, value_495)
                                    _stmt_stack[-1].append(value_496)
                                    value_497 = _Cell(value_496)
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = _roots.keep(_Vector([value_497], 1))
                                    local_t2p_l2264_adfcef743e_498 = _roots.bind(_Cell(value_498))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_500 = _roots.keep(local_t2p_l2264_adfcef743e_498)
                                value_501 = value_500
                            value_502 = _Cell(value_501)
                            _stmt_stack[-1].append(value_502)
                            value_503 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_475, value_477, value_479, value_502)
                            _stmt_stack[-1].append(value_503)
                            value_504 = value_503
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        value_506 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_452, value_453, value_505)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_507 = local_t2p_l2258_4d645b49bd_367
                        value_508 = _Cell(value_507)
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell("children")
                        _stmt_stack[-1].append(value_509)
                        value_510 = local_t2p_l2224_9f4ab76236_23
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        value_512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_508, value_509, value_513)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_515 = local_t2p_l2258_4d645b49bd_367
                    value_516 = value_515
                _roots.operands[0].append(value_516)
                return value_516
            except (_Return, _Thrown) as _stmt_error:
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
                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_517)
                return value_517
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_17952____62b86be1dc = False
def fn_resource_0_mjs_t2p_fn_17952____62b86be1dc(state, local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_17952____62b86be1dc"
    global _linked_fn_resource_0_mjs_t2p_fn_17952____62b86be1dc, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_17952____62b86be1dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_17952____62b86be1dc = True
    with state._heap.frame(state, (local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2480_39ca7350e3_2.get()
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
                        local_t2p_l2484_685fbd6362_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2484_685fbd6362_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l2484_685fbd6362_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "delete"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2485_7e5f9709db_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2485_7e5f9709db_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l2484_685fbd6362_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2485_7e5f9709db_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2486_f5e8b2ce39_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2486_f5e8b2ce39_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l2486_f5e8b2ce39_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2484_685fbd6362_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2485_7e5f9709db_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = local_t2p_l2479_deeb509f92_1.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l2487_86a6c07906_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l2487_86a6c07906_35)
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

def fn_resource_0_mjs_t2p_call_17952____1f0bdd43ae(state, local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, local_t2p_l2490_26289bbcad_2, local_t2p_l2491_5427362200_3, local_t2p_l2492_b9faeb7ac9_4, local_t2p_l2493_7c5d8d9b30_5, local_t2p_l2494_0722de456a_6):
    "Generated function: fn_resource_0_mjs_t2p_call_17952____1f0bdd43ae"
    with state._heap.frame(state, (local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, local_t2p_l2490_26289bbcad_2, local_t2p_l2491_5427362200_3, local_t2p_l2492_b9faeb7ac9_4, local_t2p_l2493_7c5d8d9b30_5, local_t2p_l2494_0722de456a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2488_bd340704ae_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2489_cb340ed380_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2490_26289bbcad_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2494_0722de456a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2491_5427362200_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2492_b9faeb7ac9_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_resource_0_mjs_t2p_fn_17952____62b86be1dc(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_26720____7c78d92c02 = False
def fn_resource_0_mjs_t2p_call_26720____7c78d92c02(state, local_t2p_l3193_041b641ba6_0, local_t2p_l3194_6a413ece88_1, local_t2p_l3195_833c4616c9_2, local_t2p_l3196_207b7dbd25_3, local_t2p_l3197_f2851362a1_4, local_t2p_l3198_29602ec731_5):
    "Generated function: fn_resource_0_mjs_t2p_call_26720____7c78d92c02"
    global _linked_fn_resource_0_mjs_t2p_call_26720____7c78d92c02, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_26720____7c78d92c02:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_26720____7c78d92c02 = True
    with state._heap.frame(state, (local_t2p_l3193_041b641ba6_0, local_t2p_l3194_6a413ece88_1, local_t2p_l3195_833c4616c9_2, local_t2p_l3196_207b7dbd25_3, local_t2p_l3197_f2851362a1_4, local_t2p_l3198_29602ec731_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3193_041b641ba6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3194_6a413ece88_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3198_29602ec731_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3195_833c4616c9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3196_207b7dbd25_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3197_f2851362a1_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3198_29602ec731_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_26720____4b697e3a96(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_fn_27533____8353500cb1 = False
def fn_resource_0_mjs_t2p_fn_27533____8353500cb1(state, local_t2p_l3237_7843472b51_0, local_t2p_l3238_a976f5c348_1, local_t2p_l3239_84e9b8a2b7_2, local_t2p_l3240_5ba4a7421c_3, local_t2p_l3241_7e66dcc557_4, local_t2p_l3242_1bd6788164_5, local_t2p_l3243_a3f2d213e8_6, local_t2p_l3244_26532435f3_7, local_t2p_l3245_dbf40dde5a_8, local_t2p_l3246_930081bc08_9, local_t2p_l3247_7657c92deb_10, local_t2p_l3248_bc24b03d78_11):
    "Generated function: fn_resource_0_mjs_t2p_fn_27533____8353500cb1"
    global _linked_fn_resource_0_mjs_t2p_fn_27533____8353500cb1, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_27533____8353500cb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_27533____8353500cb1 = True
    with state._heap.frame(state, (local_t2p_l3237_7843472b51_0, local_t2p_l3238_a976f5c348_1, local_t2p_l3239_84e9b8a2b7_2, local_t2p_l3240_5ba4a7421c_3, local_t2p_l3241_7e66dcc557_4, local_t2p_l3242_1bd6788164_5, local_t2p_l3243_a3f2d213e8_6, local_t2p_l3244_26532435f3_7, local_t2p_l3245_dbf40dde5a_8, local_t2p_l3246_930081bc08_9, local_t2p_l3247_7657c92deb_10, local_t2p_l3248_bc24b03d78_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("call")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3249_def8bdce5f_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l3249_def8bdce5f_15.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3239_84e9b8a2b7_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l3241_7e66dcc557_4.get()
                        value_26 = _Cell(value_25)
                        value_27 = local_t2p_l3246_930081bc08_9.get()
                        value_28 = _Cell(value_27)
                        value_29 = local_t2p_l3247_7657c92deb_10.get()
                        value_30 = _Cell(value_29)
                        value_31 = local_t2p_l3248_bc24b03d78_11.get()
                        value_32 = _Cell(value_31)
                        value_33 = _Vector([value_26, value_28, value_30, value_32], 4)
                        local_t2p_l3250_07b3ddc1e1_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l3250_07b3ddc1e1_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("keyedHookCall")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_22, value_24, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l3237_7843472b51_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l3249_def8bdce5f_15.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("key")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = 0.0
                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_56,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_55, value_60)
                                value_62 = value_61
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_62,))
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_64)
                                if value_65:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_67 = 0.0
                                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_67,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = value_69
                                    value_66 = value_70
                                else:
                                    value_71 = local_t2p_l3249_def8bdce5f_15.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("member")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_74, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_78 = 0.0
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_78,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_80
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_77, value_82)
                                    value_84 = value_83
                                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_84,))
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_86)
                                    if value_87:
                                        value_89 = local_t2p_l3240_5ba4a7421c_3.get()
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        def value_93():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_94 = local_t2p_l3249_def8bdce5f_15.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = _Cell(value_94)
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = _Cell("key")
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_97, value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _roots.keep(_Vector([value_100], 1))
                                                    local_t2p_l3251_10fe7ea290_101 = _roots.bind(_Cell(value_101))
                                                value_103 = _roots.keep(local_t2p_l3251_10fe7ea290_101)
                                                value_104 = value_103
                                            return value_104
                                        value_105 = _roots.keep(value_93())
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell("source")
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(True)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_90, value_92, value_106, value_107, value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_88 = value_109
                                    else:
                                        value_110 = local_t2p_l3240_5ba4a7421c_3.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        def value_114():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_115 = local_t2p_l3249_def8bdce5f_15.get()
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell("key")
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_118, value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l3249_def8bdce5f_15.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell("member")
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_125, value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = _roots.keep(_Vector([value_121, value_128], 2))
                                                    local_t2p_l3252_199b5cb9bc_129 = _roots.bind(_Cell(value_129))
                                                value_131 = _roots.keep(local_t2p_l3252_199b5cb9bc_129)
                                                value_132 = value_131
                                            return value_132
                                        value_133 = _roots.keep(value_114())
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell("source")
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(True)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_111, value_113, value_134, value_135, value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_88 = value_137
                                    value_66 = value_88
                                local_t2p_l3253_937408518c_137 = value_66
                                _roots.scopes[-1].append(local_t2p_l3253_937408518c_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = local_t2p_l3253_937408518c_137
                            value_140 = value_139.tag
                            value_141 = value_140 == 0
                            value_142 = value_141
                            if not value_141:
                                value_143 = local_t2p_l3253_937408518c_137
                                value_144 = value_143.tag
                                value_145 = value_144 == 1
                                value_142 = value_145
                            if value_142:
                                value_147 = local_t2p_l3238_a976f5c348_1.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148)
                                _stmt_stack[-1].append(value_149)
                                value_146 = value_149
                            else:
                                value_150 = local_t2p_l3253_937408518c_137
                                value_146 = value_150
                            value_151 = _roots.keep(value_146)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _roots.keep(_Vector([value_152], 1))
                        local_t2p_l3254_959eb5e5ea_153 = _roots.bind(_Cell(value_153))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_155 = _roots.keep(local_t2p_l3254_959eb5e5ea_153)
                    value_156 = value_155
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell("observableHook")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(True)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_46, value_48, value_157, value_158, value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l3249_def8bdce5f_15.get()
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell("selector")
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_167, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l3255_b5ae313434_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l3255_b5ae313434_169)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_171 = local_t2p_l3255_b5ae313434_169
                            value_172 = value_171.tag
                            value_173 = value_172 == 0
                            value_174 = value_173
                            if not value_173:
                                value_175 = local_t2p_l3255_b5ae313434_169
                                value_176 = value_175.tag
                                value_177 = value_176 == 1
                                value_174 = value_177
                            if value_174:
                                value_179 = local_t2p_l3242_1bd6788164_5.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_178 = value_181
                            else:
                                value_182 = local_t2p_l3255_b5ae313434_169
                                value_178 = value_182
                            value_183 = _roots.keep(value_178)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l3249_def8bdce5f_15.get()
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell("equal")
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_188, value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _roots.keep(_Vector([value_184, value_191], 2))
                        local_t2p_l3256_7af833cd4c_192 = _roots.bind(_Cell(value_192))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_194 = _roots.keep(local_t2p_l3256_7af833cd4c_192)
                    value_195 = value_194
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell("observableHook(...)")
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(True)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_161, value_163, value_196, value_197, value_198)
                _stmt_stack[-1].append(value_199)
                _roots.operands[0].append(value_199)
                return value_199
            except (_Return, _Thrown) as _stmt_error:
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
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_200)
                return value_200
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_36206____9240ef612b = False
def fn_resource_0_mjs_t2p_fn_36206____9240ef612b(state, local_t2p_l4121_d223039a50_0, local_t2p_l4122_5101f5d3d0_1, local_t2p_l4123_e08087cbf6_2, local_t2p_l4124_75a8497273_3, local_t2p_l4125_91372ee6be_4, local_t2p_l4126_930318b9f3_5, local_t2p_l4127_6c655f8061_6, local_t2p_l4128_8377bd7df0_7, local_t2p_l4129_b6e6d2a2b4_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_36206____9240ef612b"
    global _linked_fn_resource_0_mjs_t2p_fn_36206____9240ef612b, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_36206____9240ef612b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_36206____9240ef612b = True
    with state._heap.frame(state, (local_t2p_l4121_d223039a50_0, local_t2p_l4122_5101f5d3d0_1, local_t2p_l4123_e08087cbf6_2, local_t2p_l4124_75a8497273_3, local_t2p_l4125_91372ee6be_4, local_t2p_l4126_930318b9f3_5, local_t2p_l4127_6c655f8061_6, local_t2p_l4128_8377bd7df0_7, local_t2p_l4129_b6e6d2a2b4_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("subscription")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4130_e1626dc40e_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4130_e1626dc40e_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l4130_e1626dc40e_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4129_b6e6d2a2b4_8.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = 0.0
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_18,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_20)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_17, value_22)
                value_24 = not (value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_27)
                if value_28:
                    value_30 = local_t2p_l4124_75a8497273_3.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l4129_b6e6d2a2b4_8.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l4131_f8055f8a50_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l4131_f8055f8a50_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell("localeSubscription")
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(True)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_33, value_35, value_42, value_43, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_29 = value_45
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_46 = 0.0
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_46,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_49 = value_48
                    value_29 = value_49
                value_50 = _Cell(value_29)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = 0.0
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_52,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l4121_d223039a50_0.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell("useSyncExternalStore")
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_64 = local_t2p_l4130_e1626dc40e_12
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                                        _stmt_stack[-1].append(value_66)
                                        local_t2p_l4132_b949fb7162_66 = value_66
                                        _roots.scopes[-1].append(local_t2p_l4132_b949fb7162_66)
                                    value_68 = local_t2p_l4132_b949fb7162_66
                                    value_69 = value_68.tag
                                    value_70 = value_69 == 0
                                    value_71 = value_70
                                    if not value_70:
                                        value_72 = local_t2p_l4132_b949fb7162_66
                                        value_73 = value_72.tag
                                        value_74 = value_73 == 1
                                        value_71 = value_74
                                    if value_71:
                                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_76)
                                        value_75 = value_76
                                    else:
                                        value_77 = local_t2p_l4132_b949fb7162_66
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell("subscribe")
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_78, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_75 = value_80
                                    value_81 = _roots.keep(value_75)
                                local_t2p_l4133_36500eb007_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l4133_36500eb007_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = local_t2p_l4133_36500eb007_81
                            value_84 = value_83.tag
                            value_85 = value_84 == 0
                            value_86 = value_85
                            if not value_85:
                                value_87 = local_t2p_l4133_36500eb007_81
                                value_88 = value_87.tag
                                value_89 = value_88 == 1
                                value_86 = value_89
                            if value_86:
                                value_91 = local_t2p_l4122_5101f5d3d0_1.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                                _stmt_stack[-1].append(value_93)
                                value_90 = value_93
                            else:
                                value_94 = local_t2p_l4133_36500eb007_81
                                value_90 = value_94
                            value_95 = _roots.keep(value_90)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_97 = local_t2p_l4130_e1626dc40e_12
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                        _stmt_stack[-1].append(value_99)
                                        local_t2p_l4134_2cc0873372_99 = value_99
                                        _roots.scopes[-1].append(local_t2p_l4134_2cc0873372_99)
                                    value_101 = local_t2p_l4134_2cc0873372_99
                                    value_102 = value_101.tag
                                    value_103 = value_102 == 0
                                    value_104 = value_103
                                    if not value_103:
                                        value_105 = local_t2p_l4134_2cc0873372_99
                                        value_106 = value_105.tag
                                        value_107 = value_106 == 1
                                        value_104 = value_107
                                    if value_104:
                                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_109)
                                        value_108 = value_109
                                    else:
                                        value_110 = local_t2p_l4134_2cc0873372_99
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell("getRevision")
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_111, value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_108 = value_113
                                    value_114 = _roots.keep(value_108)
                                local_t2p_l4135_7e50de63f2_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l4135_7e50de63f2_114)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_116 = local_t2p_l4135_7e50de63f2_114
                            value_117 = value_116.tag
                            value_118 = value_117 == 0
                            value_119 = value_118
                            if not value_118:
                                value_120 = local_t2p_l4135_7e50de63f2_114
                                value_121 = value_120.tag
                                value_122 = value_121 == 1
                                value_119 = value_122
                            if value_119:
                                value_124 = local_t2p_l4123_e08087cbf6_2.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_123 = value_126
                            else:
                                value_127 = local_t2p_l4135_7e50de63f2_114
                                value_123 = value_127
                            value_128 = _roots.keep(value_123)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _roots.keep(_Vector([value_96, value_129], 2))
                        local_t2p_l4136_2bf4e64c3c_130 = _roots.bind(_Cell(value_130))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l4136_2bf4e64c3c_130)
                    value_133 = value_132
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(False)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_61, value_63, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                _roots.operands[0].append(value_137)
                return value_137
            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_138)
                return value_138
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_43101____53f025da24 = False
def fn_resource_0_mjs_t2p_call_43101____53f025da24(state, local_t2p_l4665_317fbb2f6e_0, local_t2p_l4666_6836ffe01e_1, local_t2p_l4667_5998f2e3bb_2, local_t2p_l4668_5202ee960e_3, local_t2p_l4669_b64005cd76_4, local_t2p_l4670_2cc61d2c6c_5, local_t2p_l4671_263e64a001_6, local_t2p_l4672_9ac4ba9167_7, local_t2p_l4673_a9ada30453_8):
    "Generated function: fn_resource_0_mjs_t2p_call_43101____53f025da24"
    global _linked_fn_resource_0_mjs_t2p_call_43101____53f025da24, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_43101____53f025da24:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_43101____53f025da24 = True
    with state._heap.frame(state, (local_t2p_l4665_317fbb2f6e_0, local_t2p_l4666_6836ffe01e_1, local_t2p_l4667_5998f2e3bb_2, local_t2p_l4668_5202ee960e_3, local_t2p_l4669_b64005cd76_4, local_t2p_l4670_2cc61d2c6c_5, local_t2p_l4671_263e64a001_6, local_t2p_l4672_9ac4ba9167_7, local_t2p_l4673_a9ada30453_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4665_317fbb2f6e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4666_6836ffe01e_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4667_5998f2e3bb_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4668_5202ee960e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4669_b64005cd76_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4673_a9ada30453_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4670_2cc61d2c6c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4671_263e64a001_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4672_9ac4ba9167_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4673_a9ada30453_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_43101____a85b0bb758(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_48588____a726ca08e1 = False
def fn_resource_0_mjs_t2p_fn_48588____a726ca08e1(state, local_t2p_l5086_94a7490b89_0, local_t2p_l5087_f02fa06080_1, local_t2p_l5088_652994e2e3_2, local_t2p_l5089_e805c2227d_3, local_t2p_l5090_4b9058437e_4, local_t2p_l5091_0baa3d47ab_5, local_t2p_l5092_2f067398e0_6, local_t2p_l5093_99d1ecb983_7, local_t2p_l5094_bfed0206d6_8, local_t2p_l5095_9a905ebc83_9, local_t2p_l5096_dcb36aefd5_10, local_t2p_l5097_1c3b9fc206_11, local_t2p_l5098_0bf17748fd_12, local_t2p_l5099_e5e79b65eb_13, local_t2p_l5100_e87849f283_14, local_t2p_l5101_605a439bf7_15):
    "Generated function: fn_resource_0_mjs_t2p_fn_48588____a726ca08e1"
    global _linked_fn_resource_0_mjs_t2p_fn_48588____a726ca08e1, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_48588____a726ca08e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_48588____a726ca08e1 = True
    with state._heap.frame(state, (local_t2p_l5086_94a7490b89_0, local_t2p_l5087_f02fa06080_1, local_t2p_l5088_652994e2e3_2, local_t2p_l5089_e805c2227d_3, local_t2p_l5090_4b9058437e_4, local_t2p_l5091_0baa3d47ab_5, local_t2p_l5092_2f067398e0_6, local_t2p_l5093_99d1ecb983_7, local_t2p_l5094_bfed0206d6_8, local_t2p_l5095_9a905ebc83_9, local_t2p_l5096_dcb36aefd5_10, local_t2p_l5097_1c3b9fc206_11, local_t2p_l5098_0bf17748fd_12, local_t2p_l5099_e5e79b65eb_13, local_t2p_l5100_e87849f283_14, local_t2p_l5101_605a439bf7_15,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_17 = _Cell("standard")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l5102_9cdc7caa64_19 = value_19
                _roots.scopes[-1].append(local_t2p_l5102_9cdc7caa64_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = _Cell("registrationKit")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l5103_e7d95fd790_23 = value_23
                _roots.scopes[-1].append(local_t2p_l5103_e7d95fd790_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = _Cell("scoped")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l5104_7ab4c773ea_27 = value_27
                _roots.scopes[-1].append(local_t2p_l5104_7ab4c773ea_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = _Cell("store")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l5105_12cbc62b74_31 = value_31
                _roots.scopes[-1].append(local_t2p_l5105_12cbc62b74_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = _Cell("childKit")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l5106_3121d7484e_35 = value_35
                _roots.scopes[-1].append(local_t2p_l5106_3121d7484e_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l5102_9cdc7caa64_19
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5091_0baa3d47ab_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l5098_0bf17748fd_12.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("scope")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l5099_e5e79b65eb_13.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l5100_e87849f283_14.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _roots.keep(_Vector([value_49, value_51, value_53], 3))
                        local_t2p_l5107_9899a2a582_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l5107_9899a2a582_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("standardProps")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_42, value_44, value_58, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l5103_e7d95fd790_23
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l5108_c86d92b8e9_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l5108_c86d92b8e9_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l5108_c86d92b8e9_66
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("renderFactorySlot")
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l5088_652994e2e3_2.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        with _roots.heap.scope_context:
                            try:
                                value_77 = local_t2p_l5098_0bf17748fd_12.get()
                                value_78 = _Cell(value_77)
                                value_79 = _Vector([value_78], 1)
                                local_t2p_l5109_18e1990d97_79 = _roots.bind(_Cell(value_79))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = _roots.keep(local_t2p_l5109_18e1990d97_79)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("boundRenderFactorySlot")
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(True)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_74, value_76, value_83, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_69, value_70, value_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l5108_c86d92b8e9_66
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_91)
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l5098_0bf17748fd_12.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("locale")
                _stmt_stack[-1].append(value_95)
                value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                with _roots.heap.scope_context:
                    try:
                        value_98 = 0.0
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_98,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_100)
                    value_101 = value_100
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_97, value_102)
                value_104 = not (value_103)
                value_105 = value_104
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_105,))
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_107)
                if value_108:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = _Cell("face")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_109, value_110)
                            _stmt_stack[-1].append(value_111)
                            local_t2p_l5110_1825155b5e_111 = _roots.bind(_Cell(value_111))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_113 = local_t2p_l5110_1825155b5e_111.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l5097_1c3b9fc206_11.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell("locale")
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_116, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_119)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_121 = local_t2p_l5110_1825155b5e_111.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            with _roots.heap.scope_context:
                                try:
                                    value_125 = 0.0
                                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_125,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_127)
                                value_128 = value_127
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_124, value_129)
                            value_131 = value_130
                            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_131,))
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_133)
                            if value_134:
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l5086_94a7490b89_0.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_139 = local_t2p_l5098_0bf17748fd_12.get()
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell("locale")
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_140, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_143)
                                            value_145 = value_144 + "' but no locale face is installed"
                                            value_146 = "factory declares locale namespace '" + value_145
                                            value_147 = value_146
                                            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_147,))
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _roots.keep(_Vector([value_149], 1))
                                            local_t2p_l5111_ff43bcb939_150 = _roots.bind(_Cell(value_150))
                                        value_152 = _roots.keep(local_t2p_l5111_ff43bcb939_150)
                                        value_153 = value_152
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_138, value_154)
                                    _stmt_stack[-1].append(value_155)
                                    raise _Thrown("_exception_1aae260824799b", value_155, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_156 = local_t2p_l5103_e7d95fd790_23
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                                    _stmt_stack[-1].append(value_158)
                                    local_t2p_l5112_716a788377_158 = value_158
                                    _roots.scopes[-1].append(local_t2p_l5112_716a788377_158)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_160 = "t"
                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_160,))
                                    local_t2p_l5113_53ddac1dc7_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l5113_53ddac1dc7_161)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_163 = local_t2p_l5090_4b9058437e_4.get()
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        def value_169():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_170 = local_t2p_l5110_1825155b5e_111.get()
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = _Cell(value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = _Cell(value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = local_t2p_l5098_0bf17748fd_12.get()
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = _Cell(value_174)
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = _Cell("locale")
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_175, value_176)
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _roots.keep(_Vector([value_173, value_178], 2))
                                                    local_t2p_l5114_ab114b2219_179 = _roots.bind(_Cell(value_179))
                                                value_181 = _roots.keep(local_t2p_l5114_ab114b2219_179)
                                                value_182 = value_181
                                            return value_182
                                        value_183 = _roots.keep(value_169())
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell("localeSeat")
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell(True)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_166, value_168, value_184, value_185, value_186)
                                        _stmt_stack[-1].append(value_187)
                                        local_t2p_l5115_5a6b861f4d_187 = value_187
                                        _roots.scopes[-1].append(local_t2p_l5115_5a6b861f4d_187)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_189 = local_t2p_l5112_716a788377_158
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = local_t2p_l5113_53ddac1dc7_161
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = local_t2p_l5115_5a6b861f4d_187
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _Cell(True)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_190, value_192, value_194, value_195)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_197 = local_t2p_l5115_5a6b861f4d_187
                                    value_198 = value_197
                                value_199 = _roots.keep(value_198)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_200 = local_t2p_l5104_7ab4c773ea_27
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                with _roots.heap.scope_context:
                    try:
                        value_202 = local_t2p_l5100_e87849f283_14.get()
                        local_t2p_l5116_5f7f03c124_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l5116_5f7f03c124_202)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_204 = local_t2p_l5116_5f7f03c124_202
                    value_205 = value_204.tag
                    value_206 = value_205 == 0
                    value_207 = value_206
                    if not value_206:
                        value_208 = local_t2p_l5116_5f7f03c124_202
                        value_209 = value_208.tag
                        value_210 = value_209 == 1
                        value_207 = value_210
                    if value_207:
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_212)
                        value_211 = value_212
                    else:
                        value_213 = local_t2p_l5116_5f7f03c124_202
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("key")
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_214, value_215)
                        _stmt_stack[-1].append(value_216)
                        value_211 = value_216
                    value_217 = _roots.keep(value_211)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                with _roots.heap.scope_context:
                    try:
                        value_219 = 0.0
                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_219,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_221)
                    value_222 = value_221
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_218, value_223)
                value_225 = value_224
                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_225,))
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_227)
                if value_228:
                    with _roots.heap.scope_context:
                        try:
                            value_230 = 0.0
                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_230,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_232)
                        value_233 = value_232
                    value_229 = value_233
                else:
                    value_234 = local_t2p_l5100_e87849f283_14.get()
                    _stmt_stack[-1].append(value_234)
                    value_229 = value_234
                value_235 = _Cell(value_229)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_201, value_235)
            except (_Return, _Thrown) as _stmt_error:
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
                value_237 = local_t2p_l5105_12cbc62b74_31
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                with _roots.heap.scope_context:
                    try:
                        value_239 = local_t2p_l5097_1c3b9fc206_11.get()
                        local_t2p_l5117_2a07da5e21_239 = value_239
                        _roots.scopes[-1].append(local_t2p_l5117_2a07da5e21_239)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l5117_2a07da5e21_239
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = "factoryStoreOf"
                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_243,))
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_242, value_245)
                        _stmt_stack[-1].append(value_246)
                        local_t2p_l5118_dd1d7919ea_246 = value_246
                        _roots.scopes[-1].append(local_t2p_l5118_dd1d7919ea_246)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_248 = local_t2p_l5117_2a07da5e21_239
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l5118_dd1d7919ea_246
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_249, value_251)
                        _stmt_stack[-1].append(value_252)
                        local_t2p_l5119_2489c7a614_252 = value_252
                        _roots.scopes[-1].append(local_t2p_l5119_2489c7a614_252)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_254 = local_t2p_l5119_2489c7a614_252
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    value_256 = local_t2p_l5117_2a07da5e21_239
                    value_257 = _Cell(value_256)
                    _stmt_stack[-1].append(value_257)
                    value_258 = local_t2p_l5118_dd1d7919ea_246
                    value_259 = _Cell(value_258)
                    _stmt_stack[-1].append(value_259)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_260 = local_t2p_l5098_0bf17748fd_12.get()
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = local_t2p_l5104_7ab4c773ea_27
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = local_t2p_l5101_605a439bf7_15.get()
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = _roots.keep(_Vector([value_261, value_265, value_267], 3))
                            local_t2p_l5120_13718f2fa0_268 = _roots.bind(_Cell(value_268))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_270 = _roots.keep(local_t2p_l5120_13718f2fa0_268)
                        value_271 = value_270
                    value_272 = _Cell(value_271)
                    _stmt_stack[-1].append(value_272)
                    value_273 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_255, value_257, value_259, value_272)
                    _stmt_stack[-1].append(value_273)
                    value_274 = value_273
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_238, value_275)
            except (_Return, _Thrown) as _stmt_error:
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
                value_277 = local_t2p_l5105_12cbc62b74_31
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                with _roots.heap.scope_context:
                    try:
                        value_281 = 0.0
                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_281,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_283)
                    value_284 = value_283
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_280, value_285)
                value_287 = not (value_286)
                value_288 = value_287
                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_288,))
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_290)
                if value_291:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_292 = local_t2p_l5103_e7d95fd790_23
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                                _stmt_stack[-1].append(value_294)
                                local_t2p_l5121_b1fec94539_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l5121_b1fec94539_294)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_296 = "useStore"
                                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_296,))
                                local_t2p_l5122_a4baffda4e_297 = value_297
                                _roots.scopes[-1].append(local_t2p_l5122_a4baffda4e_297)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_299 = local_t2p_l5087_f02fa06080_1.get()
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_305 = local_t2p_l5105_12cbc62b74_31
                                            value_306 = _Cell(value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                            _stmt_stack[-1].append(value_307)
                                            value_308 = _Cell(value_307)
                                            _stmt_stack[-1].append(value_308)
                                            value_309 = _roots.keep(_Vector([value_308], 1))
                                            local_t2p_l5123_15171601e6_309 = _roots.bind(_Cell(value_309))
                                        value_311 = _roots.keep(local_t2p_l5123_15171601e6_309)
                                        value_312 = value_311
                                    value_313 = _Cell(value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = _Cell("observableHook")
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(True)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_302, value_304, value_313, value_314, value_315)
                                    _stmt_stack[-1].append(value_316)
                                    local_t2p_l5124_177bda7da7_316 = value_316
                                    _roots.scopes[-1].append(local_t2p_l5124_177bda7da7_316)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_318 = local_t2p_l5121_b1fec94539_294
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = local_t2p_l5122_a4baffda4e_297
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = local_t2p_l5124_177bda7da7_316
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(True)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_319, value_321, value_323, value_324)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_326 = local_t2p_l5124_177bda7da7_316
                                value_327 = value_326
                            value_328 = _roots.keep(value_327)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_329 = local_t2p_l5103_e7d95fd790_23
                                value_330 = _Cell(value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_330)
                                _stmt_stack[-1].append(value_331)
                                local_t2p_l5125_dd178df534_331 = value_331
                                _roots.scopes[-1].append(local_t2p_l5125_dd178df534_331)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_333 = "actions"
                                value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_333,))
                                local_t2p_l5126_347077fd7e_334 = value_334
                                _roots.scopes[-1].append(local_t2p_l5126_347077fd7e_334)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_336 = local_t2p_l5105_12cbc62b74_31
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell("actions")
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_339, value_340)
                                    _stmt_stack[-1].append(value_341)
                                    local_t2p_l5127_2a060867ab_341 = value_341
                                    _roots.scopes[-1].append(local_t2p_l5127_2a060867ab_341)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_343 = local_t2p_l5125_dd178df534_331
                                    value_344 = _Cell(value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = local_t2p_l5126_347077fd7e_334
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = local_t2p_l5127_2a060867ab_341
                                    value_348 = _Cell(value_347)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(True)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_344, value_346, value_348, value_349)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_351 = local_t2p_l5127_2a060867ab_341
                                value_352 = value_351
                            value_353 = _roots.keep(value_352)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_354 = local_t2p_l5106_3121d7484e_35
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = local_t2p_l5089_e805c2227d_3.get()
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                with _roots.heap.scope_context:
                    try:
                        value_362 = local_t2p_l5097_1c3b9fc206_11.get()
                        value_363 = _Cell(value_362)
                        value_364 = local_t2p_l5098_0bf17748fd_12.get()
                        value_365 = _Cell(value_364)
                        value_366 = local_t2p_l5098_0bf17748fd_12.get()
                        value_367 = _Cell(value_366)
                        value_368 = _Vector([value_363, value_365, value_367], 3)
                        local_t2p_l5128_701481e2a3_368 = _roots.bind(_Cell(value_368))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_370 = _roots.keep(local_t2p_l5128_701481e2a3_368)
                    value_371 = value_370
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell("factoryChildKit")
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell(True)
                _stmt_stack[-1].append(value_374)
                value_375 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_359, value_361, value_372, value_373, value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_355, value_376)
            except (_Return, _Thrown) as _stmt_error:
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
                value_378 = local_t2p_l5106_3121d7484e_35
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell(value_380)
                _stmt_stack[-1].append(value_381)
                with _roots.heap.scope_context:
                    try:
                        value_382 = 0.0
                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_382,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_384)
                    value_385 = value_384
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_381, value_386)
                value_388 = not (value_387)
                value_389 = value_388
                value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_389,))
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_391)
                if value_392:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_393 = local_t2p_l5103_e7d95fd790_23
                                value_394 = _Cell(value_393)
                                _stmt_stack[-1].append(value_394)
                                value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394)
                                _stmt_stack[-1].append(value_395)
                                local_t2p_l5129_cfd9917c6d_395 = value_395
                                _roots.scopes[-1].append(local_t2p_l5129_cfd9917c6d_395)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_397 = "renderSlot"
                                value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_397,))
                                local_t2p_l5130_5ee4417f09_398 = value_398
                                _roots.scopes[-1].append(local_t2p_l5130_5ee4417f09_398)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_400 = local_t2p_l5106_3121d7484e_35
                                    value_401 = _Cell(value_400)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = _Cell(value_402)
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell("renderSlot")
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_403, value_404)
                                    _stmt_stack[-1].append(value_405)
                                    local_t2p_l5131_07cf8b373b_405 = value_405
                                    _roots.scopes[-1].append(local_t2p_l5131_07cf8b373b_405)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_407 = local_t2p_l5129_cfd9917c6d_395
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = local_t2p_l5130_5ee4417f09_398
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = local_t2p_l5131_07cf8b373b_405
                                    value_412 = _Cell(value_411)
                                    _stmt_stack[-1].append(value_412)
                                    value_413 = _Cell(True)
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_408, value_410, value_412, value_413)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_415 = local_t2p_l5131_07cf8b373b_405
                                value_416 = value_415
                            value_417 = _roots.keep(value_416)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_418 = local_t2p_l5106_3121d7484e_35
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell("renderSlotChain")
                        _stmt_stack[-1].append(value_422)
                        value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_421, value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        with _roots.heap.scope_context:
                            try:
                                value_425 = 0.0
                                value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_425,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_427)
                            value_428 = value_427
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_424, value_429)
                        value_431 = not (value_430)
                        value_432 = value_431
                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_432,))
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_434)
                        if value_435:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_436 = local_t2p_l5103_e7d95fd790_23
                                        value_437 = _Cell(value_436)
                                        _stmt_stack[-1].append(value_437)
                                        value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437)
                                        _stmt_stack[-1].append(value_438)
                                        local_t2p_l5132_c82286ea7c_438 = value_438
                                        _roots.scopes[-1].append(local_t2p_l5132_c82286ea7c_438)
                                    try:
                                        value_440 = "renderSlotChain"
                                        value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_440,))
                                        local_t2p_l5133_d4927b6047_441 = value_441
                                        _roots.scopes[-1].append(local_t2p_l5133_d4927b6047_441)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_443 = local_t2p_l5106_3121d7484e_35
                                            value_444 = _Cell(value_443)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                            _stmt_stack[-1].append(value_445)
                                            value_446 = _Cell(value_445)
                                            _stmt_stack[-1].append(value_446)
                                            value_447 = _Cell("renderSlotChain")
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_446, value_447)
                                            _stmt_stack[-1].append(value_448)
                                            local_t2p_l5134_58904e9598_448 = value_448
                                            _roots.scopes[-1].append(local_t2p_l5134_58904e9598_448)
                                        with _roots.heap.statement_context:
                                            value_450 = local_t2p_l5132_c82286ea7c_438
                                            value_451 = _Cell(value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = local_t2p_l5133_d4927b6047_441
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = local_t2p_l5134_58904e9598_448
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = _Cell(True)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_451, value_453, value_455, value_456)
                                        value_458 = local_t2p_l5134_58904e9598_448
                                        value_459 = value_458
                                    value_460 = _roots.keep(value_459)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_461 = local_t2p_l5098_0bf17748fd_12.get()
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell("children")
                _stmt_stack[-1].append(value_463)
                value_464 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_462, value_463)
                _stmt_stack[-1].append(value_464)
                value_465 = _Cell(value_464)
                _stmt_stack[-1].append(value_465)
                with _roots.heap.scope_context:
                    try:
                        value_466 = 0.0
                        value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_466,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_468)
                    value_469 = value_468
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_465, value_470)
                value_472 = not (value_471)
                value_473 = value_472
                value_474 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_473,))
                _stmt_stack[-1].append(value_474)
                value_475 = _Cell(value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_475)
                if value_476:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_477 = _Cell("Object")
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = _Cell(True)
                                        _stmt_stack[-1].append(value_478)
                                        value_479 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_477, value_478)
                                        _stmt_stack[-1].append(value_479)
                                        local_t2p_l5135_efb7981da2_479 = value_479
                                        _roots.scopes[-1].append(local_t2p_l5135_efb7981da2_479)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_481 = local_t2p_l5135_efb7981da2_479
                                        value_482 = _Cell(value_481)
                                        _stmt_stack[-1].append(value_482)
                                        value_483 = "values"
                                        value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_483,))
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = _Cell(value_484)
                                        _stmt_stack[-1].append(value_485)
                                        value_486 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_482, value_485)
                                        _stmt_stack[-1].append(value_486)
                                        local_t2p_l5136_285d015c89_486 = value_486
                                        _roots.scopes[-1].append(local_t2p_l5136_285d015c89_486)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_488 = local_t2p_l5135_efb7981da2_479
                                        value_489 = _Cell(value_488)
                                        _stmt_stack[-1].append(value_489)
                                        value_490 = local_t2p_l5136_285d015c89_486
                                        value_491 = _Cell(value_490)
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_489, value_491)
                                        _stmt_stack[-1].append(value_492)
                                        local_t2p_l5137_815c76d678_492 = value_492
                                        _roots.scopes[-1].append(local_t2p_l5137_815c76d678_492)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_494 = local_t2p_l5137_815c76d678_492
                                    value_495 = _Cell(value_494)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = local_t2p_l5135_efb7981da2_479
                                    value_497 = _Cell(value_496)
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = local_t2p_l5136_285d015c89_486
                                    value_499 = _Cell(value_498)
                                    _stmt_stack[-1].append(value_499)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_500 = local_t2p_l5098_0bf17748fd_12.get()
                                            _stmt_stack[-1].append(value_500)
                                            value_501 = _Cell(value_500)
                                            _stmt_stack[-1].append(value_501)
                                            value_502 = _Cell("children")
                                            _stmt_stack[-1].append(value_502)
                                            value_503 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_501, value_502)
                                            _stmt_stack[-1].append(value_503)
                                            value_504 = _Cell(value_503)
                                            _stmt_stack[-1].append(value_504)
                                            value_505 = _roots.keep(_Vector([value_504], 1))
                                            local_t2p_l5138_76934c2220_505 = _roots.bind(_Cell(value_505))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_507 = _roots.keep(local_t2p_l5138_76934c2220_505)
                                        value_508 = value_507
                                    value_509 = _Cell(value_508)
                                    _stmt_stack[-1].append(value_509)
                                    value_510 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_495, value_497, value_499, value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = value_510
                                local_t2p_l5139_961742bf94_511 = value_511
                                _roots.scopes[-1].append(local_t2p_l5139_961742bf94_511)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_513 = local_t2p_l5139_961742bf94_511
                                value_514 = _Cell(value_513)
                                _stmt_stack[-1].append(value_514)
                                value_515 = "some"
                                value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_515,))
                                _stmt_stack[-1].append(value_516)
                                value_517 = _Cell(value_516)
                                _stmt_stack[-1].append(value_517)
                                value_518 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_514, value_517)
                                _stmt_stack[-1].append(value_518)
                                local_t2p_l5140_bc0e41b71c_518 = value_518
                                _roots.scopes[-1].append(local_t2p_l5140_bc0e41b71c_518)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_520 = local_t2p_l5139_961742bf94_511
                                value_521 = _Cell(value_520)
                                _stmt_stack[-1].append(value_521)
                                value_522 = local_t2p_l5140_bc0e41b71c_518
                                value_523 = _Cell(value_522)
                                _stmt_stack[-1].append(value_523)
                                value_524 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_521, value_523)
                                _stmt_stack[-1].append(value_524)
                                local_t2p_l5141_9443f3676e_524 = value_524
                                _roots.scopes[-1].append(local_t2p_l5141_9443f3676e_524)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_526 = local_t2p_l5141_9443f3676e_524
                            value_527 = _Cell(value_526)
                            _stmt_stack[-1].append(value_527)
                            value_528 = local_t2p_l5139_961742bf94_511
                            value_529 = _Cell(value_528)
                            _stmt_stack[-1].append(value_529)
                            value_530 = local_t2p_l5140_bc0e41b71c_518
                            value_531 = _Cell(value_530)
                            _stmt_stack[-1].append(value_531)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_532 = _Cell("")
                                    _stmt_stack[-1].append(value_532)
                                    value_533 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_533)
                                    value_534 = _Cell("spec=>spec.scope!==`root`")
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = _Cell(False)
                                    _stmt_stack[-1].append(value_535)
                                    value_536 = _Cell(True)
                                    _stmt_stack[-1].append(value_536)
                                    def value_537():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_49593____95dccc3c3b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_537()
                                        return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_49593____95dccc3c3b, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_49593____95dccc3c3b), (state, ))
                                    value_538 = _roots.keep(value_537())
                                    value_539 = _Cell(value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_532, value_533, value_534, value_535, value_536, value_539)
                                    _stmt_stack[-1].append(value_540)
                                    value_541 = _Cell(value_540)
                                    _stmt_stack[-1].append(value_541)
                                    value_542 = _roots.keep(_Vector([value_541], 1))
                                    local_t2p_l5142_c12829ff89_542 = _roots.bind(_Cell(value_542))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_544 = _roots.keep(local_t2p_l5142_c12829ff89_542)
                                value_545 = value_544
                            value_546 = _Cell(value_545)
                            _stmt_stack[-1].append(value_546)
                            value_547 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_527, value_529, value_531, value_546)
                            _stmt_stack[-1].append(value_547)
                            value_548 = value_547
                        value_549 = _Cell(value_548)
                        _stmt_stack[-1].append(value_549)
                        value_550 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_549)
                        if value_550:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_551 = _Cell("sessionAdapter")
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = _Cell(False)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_551, value_552)
                                    _stmt_stack[-1].append(value_553)
                                    local_t2p_l5143_9370364352_553 = _roots.bind(_Cell(value_553))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_555 = local_t2p_l5143_9370364352_553.get()
                                    _stmt_stack[-1].append(value_555)
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_557 = local_t2p_l5097_1c3b9fc206_11.get()
                                            local_t2p_l5144_7e438ece30_557 = value_557
                                            _roots.scopes[-1].append(local_t2p_l5144_7e438ece30_557)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_559 = local_t2p_l5144_7e438ece30_557
                                            value_560 = _Cell(value_559)
                                            _stmt_stack[-1].append(value_560)
                                            value_561 = "scope"
                                            value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_561,))
                                            _stmt_stack[-1].append(value_562)
                                            value_563 = _Cell(value_562)
                                            _stmt_stack[-1].append(value_563)
                                            value_564 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_560, value_563)
                                            _stmt_stack[-1].append(value_564)
                                            local_t2p_l5145_02db990865_564 = value_564
                                            _roots.scopes[-1].append(local_t2p_l5145_02db990865_564)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_566 = local_t2p_l5144_7e438ece30_557
                                            value_567 = _Cell(value_566)
                                            _stmt_stack[-1].append(value_567)
                                            value_568 = local_t2p_l5145_02db990865_564
                                            value_569 = _Cell(value_568)
                                            _stmt_stack[-1].append(value_569)
                                            value_570 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_567, value_569)
                                            _stmt_stack[-1].append(value_570)
                                            local_t2p_l5146_2095f91711_570 = value_570
                                            _roots.scopes[-1].append(local_t2p_l5146_2095f91711_570)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_572 = local_t2p_l5146_2095f91711_570
                                        value_573 = _Cell(value_572)
                                        _stmt_stack[-1].append(value_573)
                                        value_574 = local_t2p_l5144_7e438ece30_557
                                        value_575 = _Cell(value_574)
                                        _stmt_stack[-1].append(value_575)
                                        value_576 = local_t2p_l5145_02db990865_564
                                        value_577 = _Cell(value_576)
                                        _stmt_stack[-1].append(value_577)
                                        def value_578():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_579 = "session"
                                                    value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_579,))
                                                    value_581 = _Cell(value_580)
                                                    value_582 = _Vector([value_581], 1)
                                                    local_t2p_l5147_8fb13c3b26_582 = _roots.bind(_Cell(value_582))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_584 = _roots.keep(local_t2p_l5147_8fb13c3b26_582)
                                                value_585 = value_584
                                            return value_585
                                        value_586 = _roots.keep(value_578())
                                        value_587 = _Cell(value_586)
                                        _stmt_stack[-1].append(value_587)
                                        value_588 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_573, value_575, value_577, value_587)
                                        _stmt_stack[-1].append(value_588)
                                        value_589 = value_588
                                    value_590 = _Cell(value_589)
                                    _stmt_stack[-1].append(value_590)
                                    value_591 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_556, value_590)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_592 = local_t2p_l5143_9370364352_553.get()
                                    _stmt_stack[-1].append(value_592)
                                    value_593 = _Cell(value_592)
                                    _stmt_stack[-1].append(value_593)
                                    value_594 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_593)
                                    _stmt_stack[-1].append(value_594)
                                    value_595 = _Cell(value_594)
                                    _stmt_stack[-1].append(value_595)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_596 = 0.0
                                            value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_596,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_598)
                                        value_599 = value_598
                                    value_600 = _Cell(value_599)
                                    _stmt_stack[-1].append(value_600)
                                    value_601 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_595, value_600)
                                    value_602 = value_601
                                    value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_602,))
                                    _stmt_stack[-1].append(value_603)
                                    value_604 = _Cell(value_603)
                                    _stmt_stack[-1].append(value_604)
                                    value_605 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_604)
                                    if value_605:
                                        def value_606():
                                            with _roots.heap.statement_context:
                                                value_607 = local_t2p_l5086_94a7490b89_0.get()
                                                _stmt_stack[-1].append(value_607)
                                                value_608 = _Cell(value_607)
                                                _stmt_stack[-1].append(value_608)
                                                value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_608)
                                                _stmt_stack[-1].append(value_609)
                                                value_610 = _Cell(value_609)
                                                _stmt_stack[-1].append(value_610)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_611 = "factory declares a session child without an installed 'session' scope adapter"
                                                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_611,))
                                                        value_613 = _Cell(value_612)
                                                        value_614 = _Vector([value_613], 1)
                                                        local_t2p_l5148_7c91b84146_614 = _roots.bind(_Cell(value_614))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_616 = _roots.keep(local_t2p_l5148_7c91b84146_614)
                                                    value_617 = value_616
                                                value_618 = _Cell(value_617)
                                                _stmt_stack[-1].append(value_618)
                                                value_619 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_610, value_618)
                                                _stmt_stack[-1].append(value_619)
                                                raise _Thrown("_exception_1aae260824799b", value_619, True)
                                        value_606()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_620 = local_t2p_l5103_e7d95fd790_23
                                            value_621 = _Cell(value_620)
                                            _stmt_stack[-1].append(value_621)
                                            value_622 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_621)
                                            _stmt_stack[-1].append(value_622)
                                            local_t2p_l5149_7b5cec22ac_622 = _roots.bind(_Cell(value_622))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_624 = "SessionProvider"
                                            value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_624,))
                                            local_t2p_l5150_35db4af39a_625 = _roots.bind(_Cell(value_625))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_627():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_628 = local_t2p_l5092_2f067398e0_6.get()
                                                    _stmt_stack[-1].append(value_628)
                                                    value_629 = _Cell(value_628)
                                                    _stmt_stack[-1].append(value_629)
                                                    value_630 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_629)
                                                    _stmt_stack[-1].append(value_630)
                                                    value_631 = _Cell(value_630)
                                                    _stmt_stack[-1].append(value_631)
                                                    value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_632)
                                                    value_633 = _Cell(value_632)
                                                    _stmt_stack[-1].append(value_633)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_634 = local_t2p_l5143_9370364352_553.get()
                                                            _stmt_stack[-1].append(value_634)
                                                            value_635 = _Cell(value_634)
                                                            _stmt_stack[-1].append(value_635)
                                                            value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                                                            _stmt_stack[-1].append(value_636)
                                                            value_637 = _Cell(value_636)
                                                            _stmt_stack[-1].append(value_637)
                                                            value_638 = _roots.keep(_Vector([value_637], 1))
                                                            local_t2p_l5151_d4eef860b4_638 = _roots.bind(_Cell(value_638))
                                                        value_640 = _roots.keep(local_t2p_l5151_d4eef860b4_638)
                                                        value_641 = value_640
                                                    value_642 = _Cell(value_641)
                                                    _stmt_stack[-1].append(value_642)
                                                    value_643 = _Cell("scopeAreaProvider")
                                                    _stmt_stack[-1].append(value_643)
                                                    value_644 = _Cell(True)
                                                    _stmt_stack[-1].append(value_644)
                                                    value_645 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_631, value_633, value_642, value_643, value_644)
                                                    _stmt_stack[-1].append(value_645)
                                                    local_t2p_l5152_3a4164cd4d_645 = value_645
                                                    _roots.scopes[-1].append(local_t2p_l5152_3a4164cd4d_645)
                                                _stmt_stack.append([])
                                                try:
                                                    value_647 = local_t2p_l5149_7b5cec22ac_622.get()
                                                    _stmt_stack[-1].append(value_647)
                                                    value_648 = _Cell(value_647)
                                                    _stmt_stack[-1].append(value_648)
                                                    value_649 = local_t2p_l5150_35db4af39a_625.get()
                                                    _stmt_stack[-1].append(value_649)
                                                    value_650 = _Cell(value_649)
                                                    _stmt_stack[-1].append(value_650)
                                                    value_651 = local_t2p_l5152_3a4164cd4d_645
                                                    value_652 = _Cell(value_651)
                                                    _stmt_stack[-1].append(value_652)
                                                    value_653 = _Cell(True)
                                                    _stmt_stack[-1].append(value_653)
                                                    value_654 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_648, value_650, value_652, value_653)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_655 = local_t2p_l5152_3a4164cd4d_645
                                                value_656 = value_655
                                            return value_656
                                        value_657 = _roots.keep(value_627())
                                        value_658 = value_657
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_659 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_659)
                        local_t2p_l5153_4d40a1cbeb_659 = value_659
                        _roots.scopes[-1].append(local_t2p_l5153_4d40a1cbeb_659)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_661 = local_t2p_l5153_4d40a1cbeb_659
                        value_662 = _Cell(value_661)
                        _stmt_stack[-1].append(value_662)
                        value_663 = _Cell("kit")
                        _stmt_stack[-1].append(value_663)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_664 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_664)
                                local_t2p_l5154_939114bef8_664 = value_664
                                _roots.scopes[-1].append(local_t2p_l5154_939114bef8_664)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_666 = local_t2p_l5154_939114bef8_664
                                value_667 = _Cell(value_666)
                                _stmt_stack[-1].append(value_667)
                                value_668 = local_t2p_l5102_9cdc7caa64_19
                                value_669 = _Cell(value_668)
                                _stmt_stack[-1].append(value_669)
                                value_670 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_669)
                                _stmt_stack[-1].append(value_670)
                                value_671 = _Cell(value_670)
                                _stmt_stack[-1].append(value_671)
                                value_672 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_667, value_671)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_673 = local_t2p_l5154_939114bef8_664
                                value_674 = _Cell(value_673)
                                _stmt_stack[-1].append(value_674)
                                value_675 = local_t2p_l5103_e7d95fd790_23
                                value_676 = _Cell(value_675)
                                _stmt_stack[-1].append(value_676)
                                value_677 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_676)
                                _stmt_stack[-1].append(value_677)
                                value_678 = _Cell(value_677)
                                _stmt_stack[-1].append(value_678)
                                value_679 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_674, value_678)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_680 = local_t2p_l5154_939114bef8_664
                            value_681 = value_680
                        value_682 = _Cell(value_681)
                        _stmt_stack[-1].append(value_682)
                        value_683 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_662, value_663, value_682)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_684 = local_t2p_l5153_4d40a1cbeb_659
                        value_685 = _Cell(value_684)
                        _stmt_stack[-1].append(value_685)
                        value_686 = _Cell("registrationKit")
                        _stmt_stack[-1].append(value_686)
                        value_687 = local_t2p_l5103_e7d95fd790_23
                        value_688 = _Cell(value_687)
                        _stmt_stack[-1].append(value_688)
                        value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_688)
                        _stmt_stack[-1].append(value_689)
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        value_691 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_685, value_686, value_690)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_692 = local_t2p_l5153_4d40a1cbeb_659
                        value_693 = _Cell(value_692)
                        _stmt_stack[-1].append(value_693)
                        value_694 = _Cell("actions")
                        _stmt_stack[-1].append(value_694)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_695 = local_t2p_l5105_12cbc62b74_31
                                value_696 = _Cell(value_695)
                                _stmt_stack[-1].append(value_696)
                                value_697 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_696)
                                _stmt_stack[-1].append(value_697)
                                local_t2p_l5155_3a92304da9_697 = value_697
                                _roots.scopes[-1].append(local_t2p_l5155_3a92304da9_697)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_699 = local_t2p_l5155_3a92304da9_697
                            value_700 = value_699.tag
                            value_701 = value_700 == 0
                            value_702 = value_701
                            if not value_701:
                                value_703 = local_t2p_l5155_3a92304da9_697
                                value_704 = value_703.tag
                                value_705 = value_704 == 1
                                value_702 = value_705
                            if value_702:
                                value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_707)
                                value_706 = value_707
                            else:
                                value_708 = local_t2p_l5155_3a92304da9_697
                                value_709 = _Cell(value_708)
                                _stmt_stack[-1].append(value_709)
                                value_710 = _Cell("actions")
                                _stmt_stack[-1].append(value_710)
                                value_711 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_709, value_710)
                                _stmt_stack[-1].append(value_711)
                                value_706 = value_711
                            value_712 = _roots.keep(value_706)
                        value_713 = _Cell(value_712)
                        _stmt_stack[-1].append(value_713)
                        value_714 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_693, value_694, value_713)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_715 = local_t2p_l5153_4d40a1cbeb_659
                    value_716 = value_715
                raise _Return(value_716)
            except (_Return, _Thrown) as _stmt_error:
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
                value_717 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_717)
                raise _Return(value_717)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_51174____d1b2e2f59d = False
def fn_resource_0_mjs_t2p_call_51174____d1b2e2f59d(state, local_t2p_l5244_dad36b22f8_0, local_t2p_l5245_c087a7c4eb_1, local_t2p_l5246_7ffda3fae8_2, local_t2p_l5247_8f04af9579_3, local_t2p_l5248_dcee3dd9b7_4, local_t2p_l5249_f5049440c1_5, local_t2p_l5250_09b57c4d18_6, local_t2p_l5251_20e5f88fc8_7):
    "Generated function: fn_resource_0_mjs_t2p_call_51174____d1b2e2f59d"
    global _linked_fn_resource_0_mjs_t2p_call_51174____d1b2e2f59d, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_51174____d1b2e2f59d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_51174____d1b2e2f59d = True
    with state._heap.frame(state, (local_t2p_l5244_dad36b22f8_0, local_t2p_l5245_c087a7c4eb_1, local_t2p_l5246_7ffda3fae8_2, local_t2p_l5247_8f04af9579_3, local_t2p_l5248_dcee3dd9b7_4, local_t2p_l5249_f5049440c1_5, local_t2p_l5250_09b57c4d18_6, local_t2p_l5251_20e5f88fc8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5244_dad36b22f8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5245_c087a7c4eb_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5246_7ffda3fae8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5247_8f04af9579_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5251_20e5f88fc8_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5248_dcee3dd9b7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5249_f5049440c1_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_51174____5a6f4b72b6(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_51516____808febb305 = False
def fn_resource_0_mjs_t2p_fn_51516____808febb305(state, local_t2p_l5252_eb44a7c8f4_0, local_t2p_l5253_2a8095265f_1, local_t2p_l5254_dcd5f838f8_2, local_t2p_l5255_fed9111541_3, local_t2p_l5256_05c8c2e724_4, local_t2p_l5257_554e03bf95_5, local_t2p_l5258_231899314f_6, local_t2p_l5259_b779fe3862_7, local_t2p_l5260_6550afb34c_8, local_t2p_l5261_6ed80328f8_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_51516____808febb305"
    global _linked_fn_resource_0_mjs_t2p_fn_51516____808febb305, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_fn_51516____808febb305:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_fn_51516____808febb305 = True
    with state._heap.frame(state, (local_t2p_l5252_eb44a7c8f4_0, local_t2p_l5253_2a8095265f_1, local_t2p_l5254_dcd5f838f8_2, local_t2p_l5255_fed9111541_3, local_t2p_l5256_05c8c2e724_4, local_t2p_l5257_554e03bf95_5, local_t2p_l5258_231899314f_6, local_t2p_l5259_b779fe3862_7, local_t2p_l5260_6550afb34c_8, local_t2p_l5261_6ed80328f8_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l5262_5ae61f3863_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l5262_5ae61f3863_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l5262_5ae61f3863_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("host")
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l5255_fed9111541_3.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_14, value_15, value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l5262_5ae61f3863_11
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("definition")
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5252_eb44a7c8f4_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_22, value_23, value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l5262_5ae61f3863_11
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("selected")
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l5253_2a8095265f_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_28, value_29, value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = local_t2p_l5262_5ae61f3863_11
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("registrationKit")
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l5263_af7f691a66_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l5263_af7f691a66_36)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_38 = local_t2p_l5263_af7f691a66_36
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l5257_554e03bf95_5.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_39, value_43)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_45 = local_t2p_l5263_af7f691a66_36
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l5258_231899314f_6.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_46, value_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = local_t2p_l5263_af7f691a66_36
                            value_53 = value_52
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_34, value_35, value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_56 = local_t2p_l5262_5ae61f3863_11
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("rootBinding")
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l5256_05c8c2e724_4.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_57, value_58, value_62)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = local_t2p_l5262_5ae61f3863_11
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("caller")
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l5254_dcd5f838f8_2.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_65, value_66, value_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l5262_5ae61f3863_11
                    value_71 = value_70
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_54625____b638c797c7 = False
def fn_resource_0_mjs_t2p_fn_54625____b638c797c7(state, local_t2p_l5572_7d2dcecd6c_0, local_t2p_l5573_9d048a32de_1, local_t2p_l5574_c45311055c_2, local_t2p_l5575_1173bd7444_3, local_t2p_l5576_be54368921_4, local_t2p_l5577_22c85c4af5_5, local_t2p_l5578_1de0706337_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_54625____b638c797c7"
    global _linked_fn_resource_0_mjs_t2p_fn_54625____b638c797c7, unit_51fda80c043a, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_54625____b638c797c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_54625____b638c797c7 = True
    with state._heap.frame(state, (local_t2p_l5572_7d2dcecd6c_0, local_t2p_l5573_9d048a32de_1, local_t2p_l5574_c45311055c_2, local_t2p_l5575_1173bd7444_3, local_t2p_l5576_be54368921_4, local_t2p_l5577_22c85c4af5_5, local_t2p_l5578_1de0706337_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l5572_7d2dcecd6c_0.get()
                        local_t2p_l5579_6d9e4dad30_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l5579_6d9e4dad30_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l5579_6d9e4dad30_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "reportEntryError"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l5580_8a3aef8676_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l5580_8a3aef8676_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l5579_6d9e4dad30_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l5580_8a3aef8676_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l5581_08868f9420_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l5581_08868f9420_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l5581_08868f9420_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l5579_6d9e4dad30_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5580_8a3aef8676_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l5573_9d048a32de_1.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l5574_c45311055c_2.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l5578_1de0706337_6.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l5582_5433091449_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l5582_5433091449_35)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_37 = local_t2p_l5582_5433091449_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("abdicate")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = False
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_40,))
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_38, value_39, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l5582_5433091449_35
                                value_45 = value_44
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_30, value_32, value_34, value_46], 4))
                            local_t2p_l5583_e07251b5fb_47 = _roots.bind(_Cell(value_47))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l5583_e07251b5fb_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_56678____3376d04006 = False
def fn_resource_0_mjs_t2p_call_56678____3376d04006(state, local_t2p_l5848_02400780fb_0, local_t2p_l5849_16a9840a0b_1, local_t2p_l5850_e281362635_2, local_t2p_l5851_0cbd94409f_3, local_t2p_l5852_90da4a19df_4, local_t2p_l5853_3fe70db058_5, local_t2p_l5854_27ab5dedd6_6, local_t2p_l5855_fb4901e170_7, local_t2p_l5856_0dba86c790_8, local_t2p_l5857_3fdb139e60_9, local_t2p_l5858_01300d9f9d_10):
    "Generated function: fn_resource_0_mjs_t2p_call_56678____3376d04006"
    global _linked_fn_resource_0_mjs_t2p_call_56678____3376d04006, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_56678____3376d04006:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_56678____3376d04006 = True
    with state._heap.frame(state, (local_t2p_l5848_02400780fb_0, local_t2p_l5849_16a9840a0b_1, local_t2p_l5850_e281362635_2, local_t2p_l5851_0cbd94409f_3, local_t2p_l5852_90da4a19df_4, local_t2p_l5853_3fe70db058_5, local_t2p_l5854_27ab5dedd6_6, local_t2p_l5855_fb4901e170_7, local_t2p_l5856_0dba86c790_8, local_t2p_l5857_3fdb139e60_9, local_t2p_l5858_01300d9f9d_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l5848_02400780fb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5849_16a9840a0b_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5850_e281362635_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5851_0cbd94409f_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5852_90da4a19df_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5853_3fe70db058_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5854_27ab5dedd6_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5858_01300d9f9d_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5855_fb4901e170_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5856_0dba86c790_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5858_01300d9f9d_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5858_01300d9f9d_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_56678____83e78c8a6c(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4 = False
def fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4(state, local_t2p_l5859_9939220a60_0, local_t2p_l5860_78dc0d1db3_1, local_t2p_l5861_d23180bb33_2, local_t2p_l5862_a82f60927a_3, local_t2p_l5863_e6e800d492_4, local_t2p_l5864_4a0ef52252_5, local_t2p_l5865_a0bd44729e_6, local_t2p_l5866_51993bf050_7, local_t2p_l5867_653b478ae5_8, local_t2p_l5868_fdfb5036ec_9, local_t2p_l5869_4ddde018ba_10, local_t2p_l5870_7b3fed382e_11, local_t2p_l5871_875ffe2e1f_12):
    "Generated function: fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4"
    global _linked_fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_56586____fa8e4611a4 = True
    with state._heap.frame(state, (local_t2p_l5859_9939220a60_0, local_t2p_l5860_78dc0d1db3_1, local_t2p_l5861_d23180bb33_2, local_t2p_l5862_a82f60927a_3, local_t2p_l5863_e6e800d492_4, local_t2p_l5864_4a0ef52252_5, local_t2p_l5865_a0bd44729e_6, local_t2p_l5866_51993bf050_7, local_t2p_l5867_653b478ae5_8, local_t2p_l5868_fdfb5036ec_9, local_t2p_l5869_4ddde018ba_10, local_t2p_l5870_7b3fed382e_11, local_t2p_l5871_875ffe2e1f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("Layer")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l5872_97d50bcbc2_16 = value_16
                _roots.scopes[-1].append(local_t2p_l5872_97d50bcbc2_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l5872_97d50bcbc2_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5860_78dc0d1db3_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = local_t2p_l5861_d23180bb33_2.get()
                        value_27 = _Cell(value_26)
                        value_28 = local_t2p_l5862_a82f60927a_3.get()
                        value_29 = _Cell(value_28)
                        value_30 = local_t2p_l5863_e6e800d492_4.get()
                        value_31 = _Cell(value_30)
                        value_32 = local_t2p_l5870_7b3fed382e_11.get()
                        value_33 = _Cell(value_32)
                        value_34 = local_t2p_l5869_4ddde018ba_10.get()
                        value_35 = _Cell(value_34)
                        value_36 = _Vector([value_27, value_29, value_31, value_33, value_35], 5)
                        local_t2p_l5873_8304b07c79_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l5873_8304b07c79_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("hocLayer")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_23, value_25, value_40, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = _Cell("")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(2.0)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("(owner,children)=>{const body=(0,react_jsx_runtime.jsx)(Layer,{owner,children});return index===0?body:(0,react_jsx_runtime.jsx)(Anchor,{\"data-plugin\":entry.module??``,\"data-slot-children\":slotKey,style:ANCHOR_STYLE,children:body})}")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l5859_9939220a60_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l5862_a82f60927a_3.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l5864_4a0ef52252_5.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l5870_7b3fed382e_11.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l5871_875ffe2e1f_12.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l5872_97d50bcbc2_16
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l5865_a0bd44729e_6.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7, argument8, argument9, argument10):
                        return fn_resource_0_mjs_t2p_call_56678____3376d04006(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture1.get()
                        value_69 = _storage._copy_1aae260824799b(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _storage._copy_1aae260824799b(value_73, True)
                        value_75 = _Cell(value_74)
                        value_76 = capture4.get()
                        value_77 = _storage._copy_1aae260824799b(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture5.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture6.get()
                        value_82 = _Cell(value_81)
                        return value_65(value_67, value_70, value_72, value_75, value_78, value_80, value_82)
                    return _Function(fn_resource_0_mjs_t2p_call_56678____3376d04006, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_56678____3376d04006), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_83 = _roots.keep(value_65(value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_46, value_47, value_48, value_49, value_50, value_84)
                _stmt_stack[-1].append(value_85)
                _roots.operands[0].append(value_85)
                return value_85
            except (_Return, _Thrown) as _stmt_error:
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
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_86)
                return value_86
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_61347____e5bed9dd53 = False
def fn_resource_0_mjs_t2p_fn_61347____e5bed9dd53(state, local_t2p_l6229_c54c80e097_0, local_t2p_l6230_fd67e717fd_1, local_t2p_l6231_b27167efae_2, local_t2p_l6232_634a09f3a9_3, local_t2p_l6233_7ba1ab34af_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_61347____e5bed9dd53"
    global _linked_fn_resource_0_mjs_t2p_fn_61347____e5bed9dd53, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_61347____e5bed9dd53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_61347____e5bed9dd53 = True
    with state._heap.frame(state, (local_t2p_l6229_c54c80e097_0, local_t2p_l6230_fd67e717fd_1, local_t2p_l6231_b27167efae_2, local_t2p_l6232_634a09f3a9_3, local_t2p_l6233_7ba1ab34af_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6232_634a09f3a9_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("order")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6233_7ba1ab34af_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("order")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_fn_62052____17b3b2a147 = False
def fn_resource_0_mjs_t2p_fn_62052____17b3b2a147(state, local_t2p_l6455_93e9340ccf_0, local_t2p_l6456_59e50b698b_1, local_t2p_l6457_efa1e420d1_2, local_t2p_l6458_a2a0fbec7e_3, local_t2p_l6459_8541a426dc_4, local_t2p_l6460_1f930e32f1_5, local_t2p_l6461_ba332a538a_6, local_t2p_l6462_783b6c91a8_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_62052____17b3b2a147"
    global _linked_fn_resource_0_mjs_t2p_fn_62052____17b3b2a147, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_62052____17b3b2a147:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_62052____17b3b2a147 = True
    with state._heap.frame(state, (local_t2p_l6455_93e9340ccf_0, local_t2p_l6456_59e50b698b_1, local_t2p_l6457_efa1e420d1_2, local_t2p_l6458_a2a0fbec7e_3, local_t2p_l6459_8541a426dc_4, local_t2p_l6460_1f930e32f1_5, local_t2p_l6461_ba332a538a_6, local_t2p_l6462_783b6c91a8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l6458_a2a0fbec7e_3.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l6463_8aa95d2f1b_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l6463_8aa95d2f1b_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l6463_8aa95d2f1b_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "reportEntryError"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l6464_eb8ce9e1f1_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l6464_eb8ce9e1f1_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l6463_8aa95d2f1b_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6464_eb8ce9e1f1_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l6465_b7aa5645fe_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l6465_b7aa5645fe_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l6465_b7aa5645fe_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6463_8aa95d2f1b_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l6464_eb8ce9e1f1_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l6455_93e9340ccf_0.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l6456_59e50b698b_1.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l6462_783b6c91a8_7.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l6466_abe44250e2_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l6466_abe44250e2_38)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_40 = local_t2p_l6466_abe44250e2_38
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("abdicate")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l6457_efa1e420d1_2.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_41, value_42, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l6466_abe44250e2_38
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_33, value_35, value_37, value_48], 4))
                            local_t2p_l6467_4ab6a02f82_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l6467_4ab6a02f82_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_77023____b0d354baf5 = False
def fn_resource_0_mjs_t2p_fn_77023____b0d354baf5(state, local_t2p_l6902_fc1e4aef99_0, local_t2p_l6903_a0eb429ec4_1, local_t2p_l6904_9253c1ead3_2, local_t2p_l6905_330868561d_3, local_t2p_l6906_e9f491a4d0_4, local_t2p_l6907_4279a7ff70_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_77023____b0d354baf5"
    global _linked_fn_resource_0_mjs_t2p_fn_77023____b0d354baf5, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_77023____b0d354baf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_77023____b0d354baf5 = True
    with state._heap.frame(state, (local_t2p_l6902_fc1e4aef99_0, local_t2p_l6903_a0eb429ec4_1, local_t2p_l6904_9253c1ead3_2, local_t2p_l6905_330868561d_3, local_t2p_l6906_e9f491a4d0_4, local_t2p_l6907_4279a7ff70_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("owner")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6908_2d2cec6172_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6908_2d2cec6172_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l6907_4279a7ff70_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_12, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_18)
                if value_19:
                    try:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_20)
                        return value_20
                    finally:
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
                value_21 = local_t2p_l6908_2d2cec6172_9
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_23 = local_t2p_l6907_4279a7ff70_5.get()
                                        local_t2p_l6909_2826a54cad_23 = value_23
                                        _roots.scopes[-1].append(local_t2p_l6909_2826a54cad_23)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_25 = local_t2p_l6909_2826a54cad_23
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = "closest"
                                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_26, value_29)
                                        _stmt_stack[-1].append(value_30)
                                        local_t2p_l6910_c67520a1b4_30 = value_30
                                        _roots.scopes[-1].append(local_t2p_l6910_c67520a1b4_30)
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l6909_2826a54cad_23
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l6910_c67520a1b4_30
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_33, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        local_t2p_l6911_34a31fb16b_36 = value_36
                                        _roots.scopes[-1].append(local_t2p_l6911_34a31fb16b_36)
                                    value_38 = local_t2p_l6911_34a31fb16b_36
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l6909_2826a54cad_23
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l6910_c67520a1b4_30
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = "[data-plugin]"
                                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_44,))
                                            value_46 = _Cell(value_45)
                                            value_47 = _Vector([value_46], 1)
                                            local_t2p_l6912_2f12276bd6_47 = _roots.bind(_Cell(value_47))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_49 = _roots.keep(local_t2p_l6912_2f12276bd6_47)
                                        value_50 = value_49
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_39, value_41, value_43, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = value_52
                                local_t2p_l6913_c6b5bac291_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l6913_c6b5bac291_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = local_t2p_l6913_c6b5bac291_53
                            value_56 = value_55.tag
                            value_57 = value_56 == 0
                            value_58 = value_57
                            if not value_57:
                                value_59 = local_t2p_l6913_c6b5bac291_53
                                value_60 = value_59.tag
                                value_61 = value_60 == 1
                                value_58 = value_61
                            if value_58:
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_63)
                                value_62 = value_63
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_64 = local_t2p_l6913_c6b5bac291_53
                                        local_t2p_l6914_eebb279e0e_64 = value_64
                                        _roots.scopes[-1].append(local_t2p_l6914_eebb279e0e_64)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l6914_eebb279e0e_64
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = "getAttribute"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_67, value_70)
                                        _stmt_stack[-1].append(value_71)
                                        local_t2p_l6915_ce7424d069_71 = value_71
                                        _roots.scopes[-1].append(local_t2p_l6915_ce7424d069_71)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_73 = local_t2p_l6914_eebb279e0e_64
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l6915_ce7424d069_71
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_74, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l6916_0cbfc424d4_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l6916_0cbfc424d4_77)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_79 = local_t2p_l6916_0cbfc424d4_77
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l6914_eebb279e0e_64
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l6915_ce7424d069_71
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_85 = "data-plugin"
                                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_85,))
                                            value_87 = _Cell(value_86)
                                            value_88 = _Vector([value_87], 1)
                                            local_t2p_l6917_35afb9b769_88 = _roots.bind(_Cell(value_88))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_90 = _roots.keep(local_t2p_l6917_35afb9b769_88)
                                        value_91 = value_90
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_80, value_82, value_84, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = value_93
                                value_62 = value_94
                            value_95 = _roots.keep(value_62)
                        local_t2p_l6918_6251e6737b_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l6918_6251e6737b_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l6918_6251e6737b_95
                    value_98 = value_97.tag
                    value_99 = value_98 == 0
                    value_100 = value_99
                    if not value_99:
                        value_101 = local_t2p_l6918_6251e6737b_95
                        value_102 = value_101.tag
                        value_103 = value_102 == 1
                        value_100 = value_103
                    if value_100:
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_105)
                        value_104 = value_105
                    else:
                        value_106 = local_t2p_l6918_6251e6737b_95
                        value_104 = value_106
                    value_107 = _roots.keep(value_104)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_108)
            except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l6908_2d2cec6172_9
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_113, value_115)
                value_117 = value_116
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_117,))
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_119)
                if value_120:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l6903_a0eb429ec4_1.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                _stmt_stack[-1].append(value_123)
                                local_t2p_l6919_064c98b6c6_123 = value_123
                                _roots.scopes[-1].append(local_t2p_l6919_064c98b6c6_123)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_125 = local_t2p_l6919_064c98b6c6_123
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = "removeAttribute"
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_127,))
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_126, value_129)
                                _stmt_stack[-1].append(value_130)
                                local_t2p_l6920_35c8da5f1c_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l6920_35c8da5f1c_130)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_132 = local_t2p_l6919_064c98b6c6_123
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = local_t2p_l6920_35c8da5f1c_130
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_133, value_135)
                                _stmt_stack[-1].append(value_136)
                                local_t2p_l6921_ff9dd064a7_136 = value_136
                                _roots.scopes[-1].append(local_t2p_l6921_ff9dd064a7_136)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = local_t2p_l6921_ff9dd064a7_136
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l6919_064c98b6c6_123
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l6920_35c8da5f1c_130
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            with _roots.heap.scope_context:
                                try:
                                    value_144 = "data-plugin"
                                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_144,))
                                    value_146 = _Cell(value_145)
                                    value_147 = _Vector([value_146], 1)
                                    local_t2p_l6922_eb9843ff16_147 = _roots.bind(_Cell(value_147))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_149 = _roots.keep(local_t2p_l6922_eb9843ff16_147)
                                value_150 = value_149
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_139, value_141, value_143, value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = value_152
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_154 = local_t2p_l6903_a0eb429ec4_1.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                _stmt_stack[-1].append(value_156)
                                local_t2p_l6923_7b93615e67_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l6923_7b93615e67_156)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_158 = local_t2p_l6923_7b93615e67_156
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = "setAttribute"
                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_160,))
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_159, value_162)
                                _stmt_stack[-1].append(value_163)
                                local_t2p_l6924_6c98e25b59_163 = value_163
                                _roots.scopes[-1].append(local_t2p_l6924_6c98e25b59_163)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_165 = local_t2p_l6923_7b93615e67_156
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l6924_6c98e25b59_163
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_166, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l6925_b9520478e4_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l6925_b9520478e4_169)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_171 = local_t2p_l6925_b9520478e4_169
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = local_t2p_l6923_7b93615e67_156
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l6924_6c98e25b59_163
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_177 = "data-plugin"
                                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_177,))
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = local_t2p_l6908_2d2cec6172_9
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _roots.keep(_Vector([value_179, value_183], 2))
                                    local_t2p_l6926_0bcec5f1d3_184 = _roots.bind(_Cell(value_184))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_186 = _roots.keep(local_t2p_l6926_0bcec5f1d3_184)
                                value_187 = value_186
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_172, value_174, value_176, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = value_189
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_191 = local_t2p_l6903_a0eb429ec4_1.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("isConnected")
                _stmt_stack[-1].append(value_195)
                value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_194, value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_197)
                value_199 = not (value_198)
                value_200 = value_199
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_200,))
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_202)
                if value_203:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_204 = local_t2p_l6902_fc1e4aef99_0.get()
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell("body")
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_205, value_206)
                                _stmt_stack[-1].append(value_207)
                                local_t2p_l6927_d55b06c766_207 = value_207
                                _roots.scopes[-1].append(local_t2p_l6927_d55b06c766_207)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_209 = local_t2p_l6927_d55b06c766_207
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = "append"
                                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_211,))
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_210, value_213)
                                _stmt_stack[-1].append(value_214)
                                local_t2p_l6928_002e5f64a5_214 = value_214
                                _roots.scopes[-1].append(local_t2p_l6928_002e5f64a5_214)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_216 = local_t2p_l6927_d55b06c766_207
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = local_t2p_l6928_002e5f64a5_214
                                value_219 = _Cell(value_218)
                                _stmt_stack[-1].append(value_219)
                                value_220 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_217, value_219)
                                _stmt_stack[-1].append(value_220)
                                local_t2p_l6929_916985469d_220 = value_220
                                _roots.scopes[-1].append(local_t2p_l6929_916985469d_220)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_222 = local_t2p_l6929_916985469d_220
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = local_t2p_l6927_d55b06c766_207
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l6928_002e5f64a5_214
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_228 = local_t2p_l6903_a0eb429ec4_1.get()
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _roots.keep(_Vector([value_231], 1))
                                    local_t2p_l6930_94eb40f00e_232 = _roots.bind(_Cell(value_232))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_234 = _roots.keep(local_t2p_l6930_94eb40f00e_232)
                                value_235 = value_234
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_223, value_225, value_227, value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = value_237
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_239)
                return value_239
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_84931____63dee3431a = False
def fn_resource_0_mjs_t2p_fn_84931____63dee3431a(state, local_t2p_l7275_498c97f144_0, local_t2p_l7276_a70cead3c5_1, local_t2p_l7277_4891757539_2, local_t2p_l7278_a65c4b6fc1_3, local_t2p_l7279_a8e9c40f01_4, local_t2p_l7280_0fc31aa055_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_84931____63dee3431a"
    global _linked_fn_resource_0_mjs_t2p_fn_84931____63dee3431a, unit_2a4ff9200202, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_84931____63dee3431a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_84931____63dee3431a = True
    with state._heap.frame(state, (local_t2p_l7275_498c97f144_0, local_t2p_l7276_a70cead3c5_1, local_t2p_l7277_4891757539_2, local_t2p_l7278_a65c4b6fc1_3, local_t2p_l7279_a8e9c40f01_4, local_t2p_l7280_0fc31aa055_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = 0.0
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_7,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l7275_498c97f144_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("flushSync")
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(0.0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("()=>{root.render(app())}")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l7276_a70cead3c5_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l7277_4891757539_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        def value_28(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_84960____d9675c9372(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_29 = capture0.get()
                                value_30 = _storage._copy_1aae260824799b(value_29, True)
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_28(value_31, value_33)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_84960____d9675c9372, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_84960____d9675c9372), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_28(value_25, value_27))
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_19, value_20, value_21, value_22, value_23, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _roots.keep(_Vector([value_37], 1))
                        local_t2p_l7281_afab7bdab2_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l7281_afab7bdab2_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(False)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_16, value_18, value_42, value_43, value_44)
                _stmt_stack[-1].append(value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_46)
                return value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_generator_86947_86965_876c448558 = False
def fn_resource_0_mjs_t2p_generator_86947_86965_876c448558(state, local_t2p_l7383_d83d43a913_0, local_t2p_l7384_61473ed9b0_1, local_t2p_l7385_7bab457644_2) -> None:
    "Generated function: fn_resource_0_mjs_t2p_generator_86947_86965_876c448558"
    global _linked_fn_resource_0_mjs_t2p_generator_86947_86965_876c448558, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f3e69b8f1871, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_generator_86947_86965_876c448558:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_generator_86947_86965_876c448558 = True
    with state._heap.frame(state, (local_t2p_l7383_d83d43a913_0, local_t2p_l7384_61473ed9b0_1, local_t2p_l7385_7bab457644_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7385_7bab457644_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l7383_d83d43a913_0.get()
                        local_t2p_l7386_2e3809a6c7_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l7386_2e3809a6c7_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l7386_2e3809a6c7_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "effect"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l7387_90c679ac0b_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l7387_90c679ac0b_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l7386_2e3809a6c7_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l7387_90c679ac0b_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l7388_07310058c6_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l7388_07310058c6_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l7388_07310058c6_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l7386_2e3809a6c7_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l7387_90c679ac0b_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = _Cell("")
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(0.0)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("()=>()=>{renderer.dispose()}")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(True)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l7384_61473ed9b0_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            def value_34(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_86976____d5d7d6cf6f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_35 = capture0.get()
                                    value_36 = _Cell(value_35)
                                    return value_34(value_36)
                                return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_86976____d5d7d6cf6f, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_86976____d5d7d6cf6f), (state, capture0,))
                            value_37 = _roots.keep(value_34(value_33))
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_27, value_28, value_29, value_30, value_31, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = "ui-renderer: application lifetime"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_40, value_43], 2))
                            local_t2p_l7389_750e2f8904_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l7389_750e2f8904_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_22, value_24, value_26, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l7385_7bab457644_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7383_d83d43a913_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7384_61473ed9b0_1.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1):
                    def invoke(argument2):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_generator_86947_86959_c66bf6cbd9(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _storage._copy_1aae260824799b(value_60, True)
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _Cell(value_63)
                        return value_59(value_62, value_64)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_generator_86947_86959_c66bf6cbd9, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_generator_86947_86959_c66bf6cbd9), (state, capture0, capture1,))
                value_65 = _roots.keep(value_59(value_56, value_58))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_66)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_22433____5cab63358c = False
def fn_resource_0_mjs_t2p_fn_22433____5cab63358c(state, local_t2p_l7565_c401849972_0, local_t2p_l7566_cf03e2240c_1, local_t2p_l7567_f3e4d37a60_2, local_t2p_l7568_cd3552703f_3, local_t2p_l7569_3d451d2de3_4, local_t2p_l7570_fa7080b290_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_22433____5cab63358c"
    global _linked_fn_resource_0_mjs_t2p_fn_22433____5cab63358c, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_22433____5cab63358c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_22433____5cab63358c = True
    with state._heap.frame(state, (local_t2p_l7565_c401849972_0, local_t2p_l7566_cf03e2240c_1, local_t2p_l7567_f3e4d37a60_2, local_t2p_l7568_cd3552703f_3, local_t2p_l7569_3d451d2de3_4, local_t2p_l7570_fa7080b290_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("latestGetSnapshot")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7571_e17f4a0b1d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7571_e17f4a0b1d_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l7571_e17f4a0b1d_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("nextValue")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l7572_8dc8dcf6a1_18 = value_18
                _roots.scopes[-1].append(local_t2p_l7572_8dc8dcf6a1_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l7572_8dc8dcf6a1_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l7571_e17f4a0b1d_9
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7570_fa7080b290_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("getSnapshot")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                            value_33 = local_t2p_l7570_fa7080b290_5.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("value")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            local_t2p_l7573_d62cbf3836_36 = value_36
                            _roots.scopes[-1].append(local_t2p_l7573_d62cbf3836_36)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_38 = local_t2p_l7573_d62cbf3836_36
                            local_t2p_l7570_fa7080b290_5.value = value_38
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = local_t2p_l7573_d62cbf3836_36
                        value_40 = value_39
                    value_41 = _roots.keep(value_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l7572_8dc8dcf6a1_18
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l7571_e17f4a0b1d_9
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            with _roots.heap.scope_context:
                                try:
                                    value_52 = _Vector([], 0)
                                    local_t2p_l7574_f5e69e5a94_52 = _roots.bind(_Cell(value_52))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l7574_f5e69e5a94_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("latestGetSnapshot")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(True)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_49, value_51, value_56, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_45, value_60)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_62 = local_t2p_l7565_c401849972_0.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l7570_fa7080b290_5.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l7572_8dc8dcf6a1_18
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _roots.keep(_Vector([value_69, value_73], 2))
                                    local_t2p_l7575_deea6f83b4_74 = _roots.bind(_Cell(value_74))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_76 = _roots.keep(local_t2p_l7575_deea6f83b4_74)
                                value_77 = value_76
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell("objectIs")
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_65, value_67, value_78, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_82)
                            value_84 = not (value_83)
                            value_85 = value_84
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_85,))
                            _stmt_stack[-1].append(value_86)
                            raise _Return(value_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_43:
                        if value_43.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l7576_40471147c5_86 = _roots.bind(_Cell(value_43.value))
                                _stmt_stack.append([])
                                try:
                                    value_88 = 0.0
                                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_90)
                                    value_92 = not (value_91)
                                    value_93 = value_92
                                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_93,))
                                    _stmt_stack[-1].append(value_94)
                                    raise _Return(value_94)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_43:
                    value_42 = value_43
                if not isinstance(value_42, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_42):
                            pass
                    except BaseException as value_43:
                        value_42 = value_43
                if value_42 is not None:
                    raise value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_95)
                raise _Return(value_95)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_21616____319b3ab6f1 = False
def fn_resource_0_mjs_t2p_call_21616____319b3ab6f1(state, local_t2p_l7614_85a8fbf879_0, local_t2p_l7615_b9bbc6f955_1, local_t2p_l7616_503672450b_2, local_t2p_l7617_ff64fe8ec5_3, local_t2p_l7618_8c1d7139c7_4):
    "Generated function: fn_resource_0_mjs_t2p_call_21616____319b3ab6f1"
    global _linked_fn_resource_0_mjs_t2p_call_21616____319b3ab6f1, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_21616____319b3ab6f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_21616____319b3ab6f1 = True
    with state._heap.frame(state, (local_t2p_l7614_85a8fbf879_0, local_t2p_l7615_b9bbc6f955_1, local_t2p_l7616_503672450b_2, local_t2p_l7617_ff64fe8ec5_3, local_t2p_l7618_8c1d7139c7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7614_85a8fbf879_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7618_8c1d7139c7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7615_b9bbc6f955_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7616_503672450b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7618_8c1d7139c7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_21616____a51c797d76(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_23465____9c37552c05 = False
def fn_resource_0_mjs_t2p_fn_23465____9c37552c05(state, local_t2p_l7634_49af10e8e6_0, local_t2p_l7635_71f616bdaa_1, local_t2p_l7636_28338a1012_2, local_t2p_l7637_f7ce9b2c3c_3, local_t2p_l7638_06b614c371_4, local_t2p_l7639_cd93b5be1f_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_23465____9c37552c05"
    global _linked_fn_resource_0_mjs_t2p_fn_23465____9c37552c05, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_23465____9c37552c05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_23465____9c37552c05 = True
    with state._heap.frame(state, (local_t2p_l7634_49af10e8e6_0, local_t2p_l7635_71f616bdaa_1, local_t2p_l7636_28338a1012_2, local_t2p_l7637_f7ce9b2c3c_3, local_t2p_l7638_06b614c371_4, local_t2p_l7639_cd93b5be1f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l7638_06b614c371_4.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l7639_cd93b5be1f_5.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_8, value_10)
                                value_12 = value_11
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l7640_00496e7182_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l7640_00496e7182_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l7640_00496e7182_13
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_16)
                            if value_17:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_19 = 0.0
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = local_t2p_l7638_06b614c371_4.get()
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_21, value_23)
                                        value_25 = not (value_24)
                                        value_26 = value_25
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_26,))
                                        _stmt_stack[-1].append(value_27)
                                        local_t2p_l7641_8fcffd7bf7_27 = value_27
                                        _roots.scopes[-1].append(local_t2p_l7641_8fcffd7bf7_27)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_29 = local_t2p_l7641_8fcffd7bf7_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_30)
                                    if value_31:
                                        value_33 = local_t2p_l7641_8fcffd7bf7_27
                                        value_32 = value_33
                                    else:
                                        value_34 = 1.0
                                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_34,))
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = local_t2p_l7638_06b614c371_4.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDivide_356788____212ad4ebae(state, value_36, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = 1.0
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l7639_cd93b5be1f_5.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDivide_356788____212ad4ebae(state, value_43, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_40, value_47)
                                        value_49 = value_48
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        value_32 = value_50
                                    value_51 = _roots.keep(value_32)
                                value_18 = value_51
                            else:
                                value_52 = local_t2p_l7640_00496e7182_13
                                value_18 = value_52
                            value_53 = _roots.keep(value_18)
                        local_t2p_l7642_66a3019bdf_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l7642_66a3019bdf_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l7642_66a3019bdf_53
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_56)
                    if value_57:
                        value_59 = local_t2p_l7642_66a3019bdf_53
                        value_58 = value_59
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l7638_06b614c371_4.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l7638_06b614c371_4.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_61, value_63)
                                value_65 = not (value_64)
                                value_66 = value_65
                                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_66,))
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l7643_64d97006eb_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l7643_64d97006eb_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l7643_64d97006eb_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_70)
                            if value_71:
                                value_73 = local_t2p_l7639_cd93b5be1f_5.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l7639_cd93b5be1f_5.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_74, value_76)
                                value_78 = not (value_77)
                                value_79 = value_78
                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_79,))
                                _stmt_stack[-1].append(value_80)
                                value_72 = value_80
                            else:
                                value_81 = local_t2p_l7643_64d97006eb_67
                                value_72 = value_81
                            value_82 = _roots.keep(value_72)
                        value_58 = value_82
                    value_83 = _roots.keep(value_58)
                _roots.operands[0].append(value_83)
                return value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_23465____5ffc5d8921 = False
def fn_resource_0_mjs_t2p_call_23465____5ffc5d8921(state, local_t2p_l7644_38db42d70d_0, local_t2p_l7645_2a440978a9_1, local_t2p_l7646_56ef597d7d_2, local_t2p_l7647_0fa9b49518_3):
    "Generated function: fn_resource_0_mjs_t2p_call_23465____5ffc5d8921"
    global _linked_fn_resource_0_mjs_t2p_call_23465____5ffc5d8921, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_23465____5ffc5d8921:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_23465____5ffc5d8921 = True
    with state._heap.frame(state, (local_t2p_l7644_38db42d70d_0, local_t2p_l7645_2a440978a9_1, local_t2p_l7646_56ef597d7d_2, local_t2p_l7647_0fa9b49518_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7647_0fa9b49518_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7644_38db42d70d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7645_2a440978a9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7646_56ef597d7d_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7647_0fa9b49518_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7647_0fa9b49518_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_resource_0_mjs_t2p_fn_23465____9c37552c05(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_24867____a308efc7e8 = False
def fn_resource_0_mjs_t2p_call_24867____a308efc7e8(state, local_t2p_l7711_3eceba7a5d_0, local_t2p_l7712_3aae2518b3_1, local_t2p_l7713_d05b820db2_2, local_t2p_l7714_b828162b5b_3, local_t2p_l7715_ed1cb15100_4, local_t2p_l7716_327f12c450_5):
    "Generated function: fn_resource_0_mjs_t2p_call_24867____a308efc7e8"
    global _linked_fn_resource_0_mjs_t2p_call_24867____a308efc7e8, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_24867____a308efc7e8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_24867____a308efc7e8 = True
    with state._heap.frame(state, (local_t2p_l7711_3eceba7a5d_0, local_t2p_l7712_3aae2518b3_1, local_t2p_l7713_d05b820db2_2, local_t2p_l7714_b828162b5b_3, local_t2p_l7715_ed1cb15100_4, local_t2p_l7716_327f12c450_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7711_3eceba7a5d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7712_3aae2518b3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7716_327f12c450_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7713_d05b820db2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7714_b828162b5b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7715_ed1cb15100_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_24867____246f8e4bf9(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_66204____ff0bbf631c = False
def fn_resource_0_mjs_t2p_call_66204____ff0bbf631c(state, local_t2p_l8422_0a09041123_0, local_t2p_l8423_258c425b0c_1, local_t2p_l8424_b862cc8b52_2, local_t2p_l8425_f87ba29855_3, local_t2p_l8426_c828370043_4, local_t2p_l8427_f4168eb73a_5, local_t2p_l8428_363705b4bf_6):
    "Generated function: fn_resource_0_mjs_t2p_call_66204____ff0bbf631c"
    global _linked_fn_resource_0_mjs_t2p_call_66204____ff0bbf631c, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs_t2p_call_66204____ff0bbf631c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs_t2p_call_66204____ff0bbf631c = True
    with state._heap.frame(state, (local_t2p_l8422_0a09041123_0, local_t2p_l8423_258c425b0c_1, local_t2p_l8424_b862cc8b52_2, local_t2p_l8425_f87ba29855_3, local_t2p_l8426_c828370043_4, local_t2p_l8427_f4168eb73a_5, local_t2p_l8428_363705b4bf_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8422_0a09041123_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8423_258c425b0c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8424_b862cc8b52_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8428_363705b4bf_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8425_f87ba29855_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8426_c828370043_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_fn_66763____aae3a9a0c5 = False
def fn_resource_0_mjs_t2p_fn_66763____aae3a9a0c5(state, local_t2p_l8506_c640f37467_0, local_t2p_l8507_8dad477b2d_1, local_t2p_l8508_e874088eb5_2, local_t2p_l8509_63115b81af_3, local_t2p_l8510_85b798d5ea_4, local_t2p_l8511_8ad6b59d84_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_66763____aae3a9a0c5"
    global _linked_fn_resource_0_mjs_t2p_fn_66763____aae3a9a0c5, unit_3d0c4d3b503e, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_66763____aae3a9a0c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_66763____aae3a9a0c5 = True
    with state._heap.frame(state, (local_t2p_l8506_c640f37467_0, local_t2p_l8507_8dad477b2d_1, local_t2p_l8508_e874088eb5_2, local_t2p_l8509_63115b81af_3, local_t2p_l8510_85b798d5ea_4, local_t2p_l8511_8ad6b59d84_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8507_8dad477b2d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_renderer")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8508_e874088eb5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l8507_8dad477b2d_1.get()
                                local_t2p_l8512_57186ca334_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l8512_57186ca334_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "_renderer"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_21,))
                                local_t2p_l8513_26d811b98c_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l8513_26d811b98c_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_24 = 0.0
                                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_24,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = value_26
                                    local_t2p_l8514_e98cad5c3a_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l8514_e98cad5c3a_27)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_29 = local_t2p_l8512_57186ca334_19
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l8513_26d811b98c_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l8514_e98cad5c3a_27
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_30, value_32, value_34, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l8514_e98cad5c3a_27
                                value_38 = value_37
                            value_39 = _roots.keep(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_67280____4754a21417 = False
def fn_resource_0_mjs_t2p_call_67280____4754a21417(state, local_t2p_l8643_983826829c_0, local_t2p_l8644_59ef5e9af8_1, local_t2p_l8645_f47afd44ce_2, local_t2p_l8646_4dee4d9c8a_3, local_t2p_l8647_b030f772c8_4, local_t2p_l8648_d5bf7e70ef_5, local_t2p_l8649_123ceeed6f_6):
    "Generated function: fn_resource_0_mjs_t2p_call_67280____4754a21417"
    global _linked_fn_resource_0_mjs_t2p_call_67280____4754a21417, unit_508c2b477129
    if not _linked_fn_resource_0_mjs_t2p_call_67280____4754a21417:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        _linked_fn_resource_0_mjs_t2p_call_67280____4754a21417 = True
    with state._heap.frame(state, (local_t2p_l8643_983826829c_0, local_t2p_l8644_59ef5e9af8_1, local_t2p_l8645_f47afd44ce_2, local_t2p_l8646_4dee4d9c8a_3, local_t2p_l8647_b030f772c8_4, local_t2p_l8648_d5bf7e70ef_5, local_t2p_l8649_123ceeed6f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8643_983826829c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8644_59ef5e9af8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8645_f47afd44ce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8649_123ceeed6f_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8646_4dee4d9c8a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8647_b030f772c8_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_67280____97b8abcdb3(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_fn_67461____63b15cd75c = False
def fn_resource_0_mjs_t2p_fn_67461____63b15cd75c(state, local_t2p_l8676_13e8aa8a75_0, local_t2p_l8677_acdda145b6_1, local_t2p_l8678_537769290c_2, local_t2p_l8679_bbbb75c358_3, local_t2p_l8680_76a8385da9_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_67461____63b15cd75c"
    global _linked_fn_resource_0_mjs_t2p_fn_67461____63b15cd75c, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_67461____63b15cd75c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_67461____63b15cd75c = True
    with state._heap.frame(state, (local_t2p_l8676_13e8aa8a75_0, local_t2p_l8677_acdda145b6_1, local_t2p_l8678_537769290c_2, local_t2p_l8679_bbbb75c358_3, local_t2p_l8680_76a8385da9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8677_acdda145b6_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l8681_e4548cf0e8_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l8681_e4548cf0e8_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("dispose")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_67683____01c0f3d6fd = False
def fn_resource_0_mjs_t2p_call_67683____01c0f3d6fd(state, local_t2p_l8734_e1801fa09b_0, local_t2p_l8735_a060289ae4_1, local_t2p_l8736_df3ac8bea4_2, local_t2p_l8737_6cfdc998f5_3, local_t2p_l8738_e747ce99f1_4, local_t2p_l8739_fe1b6ceafc_5, local_t2p_l8740_a9349cbb85_6, local_t2p_l8741_c682f6fd0a_7):
    "Generated function: fn_resource_0_mjs_t2p_call_67683____01c0f3d6fd"
    global _linked_fn_resource_0_mjs_t2p_call_67683____01c0f3d6fd, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_67683____01c0f3d6fd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_67683____01c0f3d6fd = True
    with state._heap.frame(state, (local_t2p_l8734_e1801fa09b_0, local_t2p_l8735_a060289ae4_1, local_t2p_l8736_df3ac8bea4_2, local_t2p_l8737_6cfdc998f5_3, local_t2p_l8738_e747ce99f1_4, local_t2p_l8739_fe1b6ceafc_5, local_t2p_l8740_a9349cbb85_6, local_t2p_l8741_c682f6fd0a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8734_e1801fa09b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8735_a060289ae4_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8736_df3ac8bea4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8737_6cfdc998f5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l8741_c682f6fd0a_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l8738_e747ce99f1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8739_fe1b6ceafc_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_67683____d518af1a75(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_67477____501934f275 = False
def fn_resource_0_mjs_t2p_call_67477____501934f275(state, local_t2p_l8790_8ef772d8cb_0, local_t2p_l8791_2196f49703_1, local_t2p_l8792_48eb5777bc_2, local_t2p_l8793_13330f59bd_3, local_t2p_l8794_106ddfb033_4, local_t2p_l8795_39e161c750_5, local_t2p_l8796_8f6fa4dd23_6, local_t2p_l8797_5fec94af68_7, local_t2p_l8798_9186709a1b_8, local_t2p_l8799_bcd6668580_9, local_t2p_l8800_7d9328ca8a_10):
    "Generated function: fn_resource_0_mjs_t2p_call_67477____501934f275"
    global _linked_fn_resource_0_mjs_t2p_call_67477____501934f275, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_67477____501934f275:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_67477____501934f275 = True
    with state._heap.frame(state, (local_t2p_l8790_8ef772d8cb_0, local_t2p_l8791_2196f49703_1, local_t2p_l8792_48eb5777bc_2, local_t2p_l8793_13330f59bd_3, local_t2p_l8794_106ddfb033_4, local_t2p_l8795_39e161c750_5, local_t2p_l8796_8f6fa4dd23_6, local_t2p_l8797_5fec94af68_7, local_t2p_l8798_9186709a1b_8, local_t2p_l8799_bcd6668580_9, local_t2p_l8800_7d9328ca8a_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8790_8ef772d8cb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8791_2196f49703_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8792_48eb5777bc_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8793_13330f59bd_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8794_106ddfb033_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8795_39e161c750_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8796_8f6fa4dd23_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8797_5fec94af68_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8799_bcd6668580_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l8798_9186709a1b_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8800_7d9328ca8a_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8800_7d9328ca8a_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_method_67477____5ee621039b(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_68073____6037cb9085 = False
def fn_resource_0_mjs_t2p_fn_68073____6037cb9085(state, local_t2p_l8801_229c13ec08_0, local_t2p_l8802_e8e7fe7646_1, local_t2p_l8803_67797f4d96_2, local_t2p_l8804_53f21061d2_3, local_t2p_l8805_851105a60a_4, local_t2p_l8806_4100db5c43_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_68073____6037cb9085"
    global _linked_fn_resource_0_mjs_t2p_fn_68073____6037cb9085, unit_3d0c4d3b503e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_68073____6037cb9085:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_68073____6037cb9085 = True
    with state._heap.frame(state, (local_t2p_l8801_229c13ec08_0, local_t2p_l8802_e8e7fe7646_1, local_t2p_l8803_67797f4d96_2, local_t2p_l8804_53f21061d2_3, local_t2p_l8805_851105a60a_4, local_t2p_l8806_4100db5c43_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l8802_e8e7fe7646_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_storeScopeOwners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l8807_ed7bde560c_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l8807_ed7bde560c_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l8807_ed7bde560c_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "get"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8808_ae61562688_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8808_ae61562688_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l8807_ed7bde560c_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8808_ae61562688_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l8809_78daeacd9c_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l8809_78daeacd9c_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l8809_78daeacd9c_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l8807_ed7bde560c_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8808_ae61562688_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l8803_67797f4d96_2.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("key")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l8810_51ad1517bd_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l8810_51ad1517bd_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l8803_67797f4d96_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("ctx")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_43, value_48)
                value_50 = not (value_49)
                value_51 = value_50
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_51,))
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_53)
                if value_54:
                    try:
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_55)
                        return value_55
                    finally:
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
                        value_56 = local_t2p_l8802_e8e7fe7646_1.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("_storeScopeOwners")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l8811_d32ccb03a7_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l8811_d32ccb03a7_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_61 = local_t2p_l8811_d32ccb03a7_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "delete"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l8812_a373608bb4_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l8812_a373608bb4_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l8811_d32ccb03a7_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l8812_a373608bb4_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l8813_f7f146b334_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l8813_f7f146b334_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l8813_f7f146b334_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l8811_d32ccb03a7_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l8812_a373608bb4_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l8803_67797f4d96_2.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell("key")
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _roots.keep(_Vector([value_84], 1))
                            local_t2p_l8814_53fe1313c1_85 = _roots.bind(_Cell(value_85))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_87 = _roots.keep(local_t2p_l8814_53fe1313c1_85)
                        value_88 = value_87
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_75, value_77, value_79, value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = value_90
            except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = local_t2p_l8802_e8e7fe7646_1.get()
                        local_t2p_l8815_ebfdd867ef_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l8815_ebfdd867ef_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l8815_ebfdd867ef_92
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = "releaseStoreScope"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l8816_195b384d57_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l8816_195b384d57_99)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = local_t2p_l8815_ebfdd867ef_92
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l8816_195b384d57_99
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_102, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l8817_883b093bbc_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l8817_883b093bbc_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l8817_883b093bbc_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l8815_ebfdd867ef_92
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = local_t2p_l8816_195b384d57_99
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l8803_67797f4d96_2.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell("key")
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_114, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _roots.keep(_Vector([value_117], 1))
                            local_t2p_l8818_4569c5a5f5_118 = _roots.bind(_Cell(value_118))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_120 = _roots.keep(local_t2p_l8818_4569c5a5f5_118)
                        value_121 = value_120
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_108, value_110, value_112, value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = value_123
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_68069____f844061935 = False
def fn_resource_0_mjs_t2p_call_68069____f844061935(state, local_t2p_l8832_c61c6b0688_0, local_t2p_l8833_49ac3da458_1, local_t2p_l8834_9296554949_2, local_t2p_l8835_9a805c0415_3, local_t2p_l8836_6ceb0b16cc_4, local_t2p_l8837_84132b8ce2_5, local_t2p_l8838_bf5b528187_6):
    "Generated function: fn_resource_0_mjs_t2p_call_68069____f844061935"
    global _linked_fn_resource_0_mjs_t2p_call_68069____f844061935, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_68069____f844061935:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_68069____f844061935 = True
    with state._heap.frame(state, (local_t2p_l8832_c61c6b0688_0, local_t2p_l8833_49ac3da458_1, local_t2p_l8834_9296554949_2, local_t2p_l8835_9a805c0415_3, local_t2p_l8836_6ceb0b16cc_4, local_t2p_l8837_84132b8ce2_5, local_t2p_l8838_bf5b528187_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8832_c61c6b0688_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8833_49ac3da458_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8834_9296554949_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8838_bf5b528187_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8835_9a805c0415_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8836_6ceb0b16cc_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_68069____dfa030eb19(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_68798____fee80b699c = False
def fn_resource_0_mjs_t2p_call_68798____fee80b699c(state, local_t2p_l8931_f6523da090_0, local_t2p_l8932_f812c07552_1, local_t2p_l8933_bb3eca512f_2, local_t2p_l8934_91b5444b68_3, local_t2p_l8935_9d5276783a_4, local_t2p_l8936_8f807380cb_5, local_t2p_l8937_130860f6b1_6, local_t2p_l8938_67d3990bc4_7, local_t2p_l8939_c84f4e3231_8, local_t2p_l8940_29e0e75bcc_9, local_t2p_l8941_417f528acf_10):
    "Generated function: fn_resource_0_mjs_t2p_call_68798____fee80b699c"
    global _linked_fn_resource_0_mjs_t2p_call_68798____fee80b699c, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_68798____fee80b699c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_68798____fee80b699c = True
    with state._heap.frame(state, (local_t2p_l8931_f6523da090_0, local_t2p_l8932_f812c07552_1, local_t2p_l8933_bb3eca512f_2, local_t2p_l8934_91b5444b68_3, local_t2p_l8935_9d5276783a_4, local_t2p_l8936_8f807380cb_5, local_t2p_l8937_130860f6b1_6, local_t2p_l8938_67d3990bc4_7, local_t2p_l8939_c84f4e3231_8, local_t2p_l8940_29e0e75bcc_9, local_t2p_l8941_417f528acf_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8931_f6523da090_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8932_f812c07552_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8933_bb3eca512f_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8934_91b5444b68_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8935_9d5276783a_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8936_8f807380cb_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8937_130860f6b1_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8938_67d3990bc4_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8940_29e0e75bcc_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l8939_c84f4e3231_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8941_417f528acf_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_method_68798____043bcb2533(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_70334____df5c135600 = False
def fn_resource_0_mjs_t2p_call_70334____df5c135600(state, local_t2p_l9194_a1d8237233_0, local_t2p_l9195_6eee73c39e_1, local_t2p_l9196_823b990e43_2, local_t2p_l9197_3b2d3811ec_3, local_t2p_l9198_8b44da5866_4, local_t2p_l9199_758a1a35df_5, local_t2p_l9200_b5b741cffa_6, local_t2p_l9201_9191cd3c51_7, local_t2p_l9202_e4241bcdf9_8):
    "Generated function: fn_resource_0_mjs_t2p_call_70334____df5c135600"
    global _linked_fn_resource_0_mjs_t2p_call_70334____df5c135600, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_70334____df5c135600:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_70334____df5c135600 = True
    with state._heap.frame(state, (local_t2p_l9194_a1d8237233_0, local_t2p_l9195_6eee73c39e_1, local_t2p_l9196_823b990e43_2, local_t2p_l9197_3b2d3811ec_3, local_t2p_l9198_8b44da5866_4, local_t2p_l9199_758a1a35df_5, local_t2p_l9200_b5b741cffa_6, local_t2p_l9201_9191cd3c51_7, local_t2p_l9202_e4241bcdf9_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9194_a1d8237233_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9195_6eee73c39e_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9196_823b990e43_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9197_3b2d3811ec_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9198_8b44da5866_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9202_e4241bcdf9_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9199_758a1a35df_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9200_b5b741cffa_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_70334____1a3268431c(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_70801____5503382eb0 = False
def fn_resource_0_mjs_t2p_call_70801____5503382eb0(state, local_t2p_l9335_a36d7aefd6_0, local_t2p_l9336_1afba73ba2_1, local_t2p_l9337_10177eb7ce_2, local_t2p_l9338_ba94e39e4e_3, local_t2p_l9339_f9f72921d9_4, local_t2p_l9340_0cb725e9bf_5):
    "Generated function: fn_resource_0_mjs_t2p_call_70801____5503382eb0"
    global _linked_fn_resource_0_mjs_t2p_call_70801____5503382eb0, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_70801____5503382eb0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_70801____5503382eb0 = True
    with state._heap.frame(state, (local_t2p_l9335_a36d7aefd6_0, local_t2p_l9336_1afba73ba2_1, local_t2p_l9337_10177eb7ce_2, local_t2p_l9338_ba94e39e4e_3, local_t2p_l9339_f9f72921d9_4, local_t2p_l9340_0cb725e9bf_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9335_a36d7aefd6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9336_1afba73ba2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9340_0cb725e9bf_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9337_10177eb7ce_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9338_ba94e39e4e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9340_0cb725e9bf_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9340_0cb725e9bf_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9340_0cb725e9bf_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9340_0cb725e9bf_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(3.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_70801____15118765a2(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_70896____36ca786297 = False
def fn_resource_0_mjs_t2p_call_70896____36ca786297(state, local_t2p_l9353_e00b0c981a_0, local_t2p_l9354_c2138e0eed_1, local_t2p_l9355_116729bf56_2, local_t2p_l9356_5bd1d9da74_3, local_t2p_l9357_4a8383c31b_4, local_t2p_l9358_0f865eaa63_5):
    "Generated function: fn_resource_0_mjs_t2p_call_70896____36ca786297"
    global _linked_fn_resource_0_mjs_t2p_call_70896____36ca786297, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_70896____36ca786297:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_70896____36ca786297 = True
    with state._heap.frame(state, (local_t2p_l9353_e00b0c981a_0, local_t2p_l9354_c2138e0eed_1, local_t2p_l9355_116729bf56_2, local_t2p_l9356_5bd1d9da74_3, local_t2p_l9357_4a8383c31b_4, local_t2p_l9358_0f865eaa63_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9353_e00b0c981a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9354_c2138e0eed_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9358_0f865eaa63_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9355_116729bf56_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9356_5bd1d9da74_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9358_0f865eaa63_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9358_0f865eaa63_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9358_0f865eaa63_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_70896____330792da38(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0 = False
def fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0(state, local_t2p_l9651_ba6df1aa07_0, local_t2p_l9652_7792daa1cf_1, local_t2p_l9653_4d2264b6b5_2, local_t2p_l9654_1aebe3c742_3, local_t2p_l9655_622f52aea5_4, local_t2p_l9656_e915c8ff15_5, local_t2p_l9657_35ef3e114e_6, local_t2p_l9658_8aa9122ae8_7, local_t2p_l9659_5f854d3999_8, local_t2p_l9660_582abd1e8a_9, local_t2p_l9661_84948dc3ea_10):
    "Generated function: fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0"
    global _linked_fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_72446____5ff0ee22b0 = True
    with state._heap.frame(state, (local_t2p_l9651_ba6df1aa07_0, local_t2p_l9652_7792daa1cf_1, local_t2p_l9653_4d2264b6b5_2, local_t2p_l9654_1aebe3c742_3, local_t2p_l9655_622f52aea5_4, local_t2p_l9656_e915c8ff15_5, local_t2p_l9657_35ef3e114e_6, local_t2p_l9658_8aa9122ae8_7, local_t2p_l9659_5f854d3999_8, local_t2p_l9660_582abd1e8a_9, local_t2p_l9661_84948dc3ea_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9651_ba6df1aa07_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9652_7792daa1cf_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9653_4d2264b6b5_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9654_1aebe3c742_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9655_622f52aea5_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9656_e915c8ff15_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9657_35ef3e114e_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9658_8aa9122ae8_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9660_582abd1e8a_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9659_5f854d3999_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_method_72446____ae28fa8784(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_80045____a223823e78 = False
def fn_resource_0_mjs_t2p_call_80045____a223823e78(state, local_t2p_l10221_3765e36376_0, local_t2p_l10222_1f6a0a867a_1, local_t2p_l10223_c26ed9ee39_2, local_t2p_l10224_29ae9f9d5e_3):
    "Generated function: fn_resource_0_mjs_t2p_call_80045____a223823e78"
    global _linked_fn_resource_0_mjs_t2p_call_80045____a223823e78, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_80045____a223823e78:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_80045____a223823e78 = True
    with state._heap.frame(state, (local_t2p_l10221_3765e36376_0, local_t2p_l10222_1f6a0a867a_1, local_t2p_l10223_c26ed9ee39_2, local_t2p_l10224_29ae9f9d5e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10224_29ae9f9d5e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10221_3765e36376_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10222_1f6a0a867a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10224_29ae9f9d5e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10224_29ae9f9d5e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_80045____0e0c312809(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_resource_0_mjs_t2p_call_80822____8752453c59 = False
def fn_resource_0_mjs_t2p_call_80822____8752453c59(state, local_t2p_l10400_f74c212705_0, local_t2p_l10401_cc43266b27_1, local_t2p_l10402_b8098d392a_2, local_t2p_l10403_dd2f040a5b_3, local_t2p_l10404_c0483294ba_4, local_t2p_l10405_c358231cd5_5):
    "Generated function: fn_resource_0_mjs_t2p_call_80822____8752453c59"
    global _linked_fn_resource_0_mjs_t2p_call_80822____8752453c59, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_80822____8752453c59:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_80822____8752453c59 = True
    with state._heap.frame(state, (local_t2p_l10400_f74c212705_0, local_t2p_l10401_cc43266b27_1, local_t2p_l10402_b8098d392a_2, local_t2p_l10403_dd2f040a5b_3, local_t2p_l10404_c0483294ba_4, local_t2p_l10405_c358231cd5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10400_f74c212705_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10401_cc43266b27_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10402_b8098d392a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10403_dd2f040a5b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10404_c0483294ba_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10405_c358231cd5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_508c2b477129.fn_resource_0_mjs_t2p_method_80822____51b2d9fa90(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_86211____559960f522 = False
def fn_resource_0_mjs_t2p_fn_86211____559960f522(state, local_t2p_l10888_49c9cb3f54_0, local_t2p_l10889_de1c4b58c0_1, local_t2p_l10890_74ae902fd9_2, local_t2p_l10891_b38cd4f3c5_3, local_t2p_l10892_dee292d8d0_4, local_t2p_l10893_c686dd6126_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_86211____559960f522"
    global _linked_fn_resource_0_mjs_t2p_fn_86211____559960f522, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_86211____559960f522:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_86211____559960f522 = True
    with state._heap.frame(state, (local_t2p_l10888_49c9cb3f54_0, local_t2p_l10889_de1c4b58c0_1, local_t2p_l10890_74ae902fd9_2, local_t2p_l10891_b38cd4f3c5_3, local_t2p_l10892_dee292d8d0_4, local_t2p_l10893_c686dd6126_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l10889_de1c4b58c0_1.get()
                        local_t2p_l10894_94321ca88a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l10894_94321ca88a_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l10894_94321ca88a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "unmount"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l10895_21ae8980c0_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l10895_21ae8980c0_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l10894_94321ca88a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l10895_21ae8980c0_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l10896_a85ff7c7e3_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l10896_a85ff7c7e3_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l10896_a85ff7c7e3_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l10894_94321ca88a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l10895_21ae8980c0_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l10890_74ae902fd9_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l10897_46b22aabb6_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l10897_46b22aabb6_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
