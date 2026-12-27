# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a = False
def fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a(state, local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a, unit_a28d0c353178, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a = True
    with state._heap.frame(state, (local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l324_b4cf9a5979_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l321_fbd27d887b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l322_de35ee4485_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l323_ed570822ba_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2941_3126__8dd0c0f1b4(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3) -> None:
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
    with state._heap.frame(state, (local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l535_ce7ac7303c_1.get()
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
                                local_t2p_l538_5b7157ca52_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l538_5b7157ca52_14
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
                                value_23 = local_t2p_l538_5b7157ca52_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("realmId")
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l537_b6bbef3564_3.get()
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
                                value_34 = local_t2p_l538_5b7157ca52_14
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
                                        local_t2p_l539_8d81df9e6d_39 = value_39
                                        _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_39)
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l539_8d81df9e6d_39
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = "stringify"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_42, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        local_t2p_l540_bee0969299_46 = value_46
                                        _roots.scopes[-1].append(local_t2p_l540_bee0969299_46)
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l539_8d81df9e6d_39
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = local_t2p_l540_bee0969299_46
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_49, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        local_t2p_l541_21c83f85b0_52 = value_52
                                        _roots.scopes[-1].append(local_t2p_l541_21c83f85b0_52)
                                    value_54 = local_t2p_l541_21c83f85b0_52
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l539_8d81df9e6d_39
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l540_bee0969299_46
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_60 = local_t2p_l537_b6bbef3564_3.get()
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
                                            local_t2p_l542_38d677de85_67 = _roots.bind(_Cell(value_67))
                                        value_69 = _roots.keep(local_t2p_l542_38d677de85_67)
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
                                value_82 = local_t2p_l538_5b7157ca52_14
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell("cause")
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l537_b6bbef3564_3.get()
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
                            value_91 = local_t2p_l538_5b7157ca52_14
                            value_92 = value_91
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _roots.keep(_Vector([value_93], 1))
                        local_t2p_l543_2f6cc98940_94 = _roots.bind(_Cell(value_94))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l543_2f6cc98940_94)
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
                value_102 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l534_4bfc2a95c8_0.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l535_ce7ac7303c_1.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l536_9efe786c56_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322(state, local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322, unit_a28d0c353178, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322 = True
    with state._heap.frame(state, (local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l551_4aa9d21e64_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_2928")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l551_4aa9d21e64_3.get()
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
                value_13 = local_t2p_l551_4aa9d21e64_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l548_ea772ff224_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l549_ee579b0f4e_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l550_f2642d36b1_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2759_2872__39e88dcccd(state, local_t2p_l591_f4ccb114d8_0, local_t2p_l592_8741627745_1, local_t2p_l593_49880a0aff_2, local_t2p_l594_2eb9e74e20_3) -> None:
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
    with state._heap.frame(state, (local_t2p_l591_f4ccb114d8_0, local_t2p_l592_8741627745_1, local_t2p_l593_49880a0aff_2, local_t2p_l594_2eb9e74e20_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l594_2eb9e74e20_3.get()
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
                        local_t2p_l595_702cd2a90c_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l595_702cd2a90c_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l595_702cd2a90c_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "fromEntries"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l596_a29b823e1a_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l596_a29b823e1a_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l595_702cd2a90c_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l596_a29b823e1a_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l597_1c17ea01e4_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l597_1c17ea01e4_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l597_1c17ea01e4_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l595_702cd2a90c_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l596_a29b823e1a_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l594_2eb9e74e20_3.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("entries_2454")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l598_9c43c683aa_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l598_9c43c683aa_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l598_9c43c683aa_33
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = "map"
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_37,))
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_36, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l599_5709d435a3_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l599_5709d435a3_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l598_9c43c683aa_33
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l599_5709d435a3_40
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_43, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l600_fe6a3b0fe8_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = local_t2p_l600_fe6a3b0fe8_46
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l598_9c43c683aa_33
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l599_5709d435a3_40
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
                                        value_59 = local_t2p_l591_f4ccb114d8_0.get()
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
                                        local_t2p_l601_17bd24895f_68 = _roots.bind(_Cell(value_68))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_70 = _roots.keep(local_t2p_l601_17bd24895f_68)
                                    value_71 = value_70
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_49, value_51, value_53, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = value_73
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _roots.keep(_Vector([value_75], 1))
                            local_t2p_l602_35ad8f350d_76 = _roots.bind(_Cell(value_76))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l602_35ad8f350d_76)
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
                value_85 = local_t2p_l594_2eb9e74e20_3.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l591_f4ccb114d8_0.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l592_8741627745_1.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l593_49880a0aff_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270 = True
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
                value_7 = _Cell("name_2497")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l653_07b27e793e_3.get()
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
                value_13 = local_t2p_l653_07b27e793e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l650_18d74559bc_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l651_34cfb1359f_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l652_5894f26a25_2.get()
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
def fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4):
    "Generated function: fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91"
    global _linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91, unit_8bbb157562b1, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_method_2401____53c27ffd91 = True
    with state._heap.frame(state, (local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l733_6213e045f8_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l734_5594816b35_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l735_f2e3b34d93_10 = value_10
                _roots.scopes[-1].append(local_t2p_l735_f2e3b34d93_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_14 = local_t2p_l735_f2e3b34d93_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:2408:2416:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l734_5594816b35_4.get()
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
                            value_23 = local_t2p_l735_f2e3b34d93_10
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
                            value_29 = local_t2p_l735_f2e3b34d93_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l730_a369769739_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l731_e461b371ea_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l732_e28acc78b3_2.get()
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
                                local_t2p_l736_ceda6febf0_46 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l735_f2e3b34d93_10
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l736_ceda6febf0_46.get()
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
                                    value_53 = local_t2p_l735_f2e3b34d93_10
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
def fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1(state, local_t2p_l938_4acf75f896_0, local_t2p_l939_cbe7f05893_1, local_t2p_l940_d44095e315_2, local_t2p_l941_c4eb588b19_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1, unit_a28d0c353178, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_async_3134_3196_3312__ee76b42ec1 = True
    with state._heap.frame(state, (local_t2p_l938_4acf75f896_0, local_t2p_l939_cbe7f05893_1, local_t2p_l940_d44095e315_2, local_t2p_l941_c4eb588b19_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l941_c4eb588b19_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l938_4acf75f896_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l939_cbe7f05893_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l940_d44095e315_2.get()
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
def fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b(state, local_t2p_l966_8e3c83d514_0, local_t2p_l967_d5ebaad8cd_1, local_t2p_l968_65a52202e9_2, local_t2p_l969_1e297a988f_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b = True
    with state._heap.frame(state, (local_t2p_l966_8e3c83d514_0, local_t2p_l967_d5ebaad8cd_1, local_t2p_l968_65a52202e9_2, local_t2p_l969_1e297a988f_3,)) as _roots:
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
                                    value_9 = local_t2p_l969_1e297a988f_3.get()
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
                                    value_17 = local_t2p_l969_1e297a988f_3.get()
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
                                    local_t2p_l970_28eefd140d_27 = _roots.bind(_Cell(value_27))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l970_28eefd140d_27)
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
                            local_t2p_l971_7d5ffef7e2_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l971_7d5ffef7e2_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l969_1e297a988f_3.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("url_3192")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l971_7d5ffef7e2_35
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
                        value_45 = local_t2p_l971_7d5ffef7e2_35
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
                value_48 = local_t2p_l969_1e297a988f_3.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l966_8e3c83d514_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l967_d5ebaad8cd_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l968_65a52202e9_2.get()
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

_linked_fn_resource_0_mjs_t2p_method_10168____9e0dc61eba = False
def fn_resource_0_mjs_t2p_method_10168____9e0dc61eba(state, local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1569_796877d639_3, local_t2p_l1570_7c3e50e5c3_4):
    "Generated function: fn_resource_0_mjs_t2p_method_10168____9e0dc61eba"
    global _linked_fn_resource_0_mjs_t2p_method_10168____9e0dc61eba, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_10168____9e0dc61eba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_10168____9e0dc61eba = True
    with state._heap.frame(state, (local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, local_t2p_l1569_796877d639_3, local_t2p_l1570_7c3e50e5c3_4,)) as _roots:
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
                                value_6 = local_t2p_l1569_796877d639_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("factories")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l1571_b53a56d587_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l1571_b53a56d587_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l1571_b53a56d587_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1572_4daf635c62_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1572_4daf635c62_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1571_b53a56d587_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1572_4daf635c62_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l1573_d074ebd4a5_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1573_d074ebd4a5_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l1573_d074ebd4a5_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1571_b53a56d587_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1572_4daf635c62_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l1570_7c3e50e5c3_4.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("name")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _roots.keep(_Vector([value_34], 1))
                                    local_t2p_l1574_538c9becae_35 = _roots.bind(_Cell(value_35))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = _roots.keep(local_t2p_l1574_538c9becae_35)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40
                        local_t2p_l1575_20a0f2bf0e_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l1575_20a0f2bf0e_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l1575_20a0f2bf0e_41
                    value_44 = value_43.tag
                    value_45 = value_44 == 0
                    value_46 = value_45
                    if not value_45:
                        value_47 = local_t2p_l1575_20a0f2bf0e_41
                        value_48 = value_47.tag
                        value_49 = value_48 == 1
                        value_46 = value_49
                    if value_46:
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_51)
                        value_50 = value_51
                    else:
                        value_52 = local_t2p_l1575_20a0f2bf0e_41
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("definition")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_50 = value_55
                    value_56 = _roots.keep(value_50)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l1570_7c3e50e5c3_4.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_57, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_61,))
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_14456____01a15fdebc = False
def fn_resource_0_mjs_t2p_method_14456____01a15fdebc(state, local_t2p_l1941_e81d1b1fb1_0, local_t2p_l1942_30afcc0432_1, local_t2p_l1943_6e28042bce_2, local_t2p_l1944_e286f8afbd_3, local_t2p_l1945_c177fcdab3_4):
    "Generated function: fn_resource_0_mjs_t2p_method_14456____01a15fdebc"
    global _linked_fn_resource_0_mjs_t2p_method_14456____01a15fdebc, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_14456____01a15fdebc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_14456____01a15fdebc = True
    with state._heap.frame(state, (local_t2p_l1941_e81d1b1fb1_0, local_t2p_l1942_30afcc0432_1, local_t2p_l1943_6e28042bce_2, local_t2p_l1944_e286f8afbd_3, local_t2p_l1945_c177fcdab3_4,)) as _roots:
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
                                value_6 = local_t2p_l1944_e286f8afbd_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("records")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l1946_3867da3718_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l1946_3867da3718_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l1946_3867da3718_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "values"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1947_7d23d56ec0_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1947_7d23d56ec0_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1946_3867da3718_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1947_7d23d56ec0_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l1948_3a6e1f72a0_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1948_3a6e1f72a0_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l1948_3a6e1f72a0_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1946_3867da3718_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1947_7d23d56ec0_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = _Vector([], 0)
                                    local_t2p_l1949_63bca7a4ee_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l1949_63bca7a4ee_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l1950_d33c759ad1_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l1950_d33c759ad1_38.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(0.0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_41, value_42)
                        local_t2p_l1951_7cd0ef6037_43 = value_43
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_47 = local_t2p_l1951_7cd0ef6037_43
                                            value_48 = value_47 >= 0.0
                                            value_49 = value_48
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_49:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l1951_7cd0ef6037_43
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l1950_d33c759ad1_38.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = local_t2p_l1951_7cd0ef6037_43
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_52, value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        local_t2p_l1952_f207d3ada9_55 = value_55
                                                        _roots.scopes[-1].append(local_t2p_l1952_f207d3ada9_55)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_57 = local_t2p_l1952_f207d3ada9_55
                                                                value_58 = _Cell(value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = _Cell("entries")
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_58, value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                local_t2p_l1953_75368baa4c_60 = value_60
                                                                _roots.scopes[-1].append(local_t2p_l1953_75368baa4c_60)
                                                            with _roots.heap.statement_context:
                                                                value_62 = local_t2p_l1953_75368baa4c_60
                                                                value_63 = _Cell(value_62)
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = "includes"
                                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_64,))
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = _Cell(value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_63, value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                local_t2p_l1954_9e156839e7_67 = value_67
                                                                _roots.scopes[-1].append(local_t2p_l1954_9e156839e7_67)
                                                            with _roots.heap.statement_context:
                                                                value_69 = local_t2p_l1953_75368baa4c_60
                                                                value_70 = _Cell(value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = local_t2p_l1954_9e156839e7_67
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_70, value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                local_t2p_l1955_a305959a88_73 = value_73
                                                                _roots.scopes[-1].append(local_t2p_l1955_a305959a88_73)
                                                            value_75 = local_t2p_l1955_a305959a88_73
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = local_t2p_l1953_75368baa4c_60
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = local_t2p_l1954_9e156839e7_67
                                                            value_80 = _Cell(value_79)
                                                            _stmt_stack[-1].append(value_80)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_81 = local_t2p_l1945_c177fcdab3_4.get()
                                                                    value_82 = _Cell(value_81)
                                                                    value_83 = _Vector([value_82], 1)
                                                                    local_t2p_l1956_42b7cc1990_83 = _roots.bind(_Cell(value_83))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_85 = _roots.keep(local_t2p_l1956_42b7cc1990_83)
                                                                value_86 = value_85
                                                            value_87 = _Cell(value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_76, value_78, value_80, value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = value_88
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_90)
                                                        if value_91:
                                                            with _roots.heap.statement_context:
                                                                value_92 = True
                                                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_92,))
                                                                _stmt_stack[-1].append(value_93)
                                                                raise _Return(value_93)
                                                        else:
                                                            pass
                                            value_50()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l1951_7cd0ef6037_43
                                                _stmt_stack.append([])
                                                try:
                                                    value_95 = local_t2p_l1950_d33c759ad1_38.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = local_t2p_l1951_7cd0ef6037_43
                                                    value_98 = value_97 + 1.0
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_96, value_99)
                                                    local_t2p_l1951_7cd0ef6037_43 = value_100
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_94()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1957_1d4b5b89c9_100 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_102 = None
                                            try:
                                                try:
                                                    def value_104():
                                                        nonlocal local_t2p_l1951_7cd0ef6037_43
                                                        with _roots.heap.statement_context:
                                                            value_105 = local_t2p_l1950_d33c759ad1_38.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_106)
                                                    value_104()
                                                except _Thrown as value_103:
                                                    if value_103.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1958_64a041347a_107 = _roots.bind(_Cell(value_103.value))
                                                    else:
                                                        raise
                                            except BaseException as value_103:
                                                value_102 = value_103
                                            if not isinstance(value_102, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_102):
                                                        pass
                                                except BaseException as value_103:
                                                    value_102 = value_103
                                            if value_102 is not None:
                                                raise value_102
                                        _stmt_stack.append([])
                                        try:
                                            value_109 = local_t2p_l1957_1d4b5b89c9_100.get()
                                            _stmt_stack[-1].append(value_109)
                                            raise _Thrown("_exception_1aae260824799b", value_109, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    _stmt_stack.append([])
                                    try:
                                        value_110 = local_t2p_l1950_d33c759ad1_38.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_111)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
            _stmt_stack.append([])
            try:
                value_113 = False
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_113,))
                _stmt_stack[-1].append(value_114)
                raise _Return(value_114)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_115)
                raise _Return(value_115)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_14456____2c9efc29ca = False
def fn_resource_0_mjs_t2p_call_14456____2c9efc29ca(state, local_t2p_l1959_956617fd9c_0, local_t2p_l1960_1baf76544d_1, local_t2p_l1961_2b72974e14_2, local_t2p_l1962_a090753d35_3, local_t2p_l1963_76f0b6ca26_4):
    "Generated function: fn_resource_0_mjs_t2p_call_14456____2c9efc29ca"
    global _linked_fn_resource_0_mjs_t2p_call_14456____2c9efc29ca, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_14456____2c9efc29ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_14456____2c9efc29ca = True
    with state._heap.frame(state, (local_t2p_l1959_956617fd9c_0, local_t2p_l1960_1baf76544d_1, local_t2p_l1961_2b72974e14_2, local_t2p_l1962_a090753d35_3, local_t2p_l1963_76f0b6ca26_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1959_956617fd9c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1960_1baf76544d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1961_2b72974e14_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1962_a090753d35_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1963_76f0b6ca26_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_resource_0_mjs_t2p_method_14456____01a15fdebc(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_14628____e471987e4c = False
def fn_resource_0_mjs_t2p_method_14628____e471987e4c(state, local_t2p_l1980_83959ea4b5_0, local_t2p_l1981_c0379a5fc1_1, local_t2p_l1982_6cf48d280e_2, local_t2p_l1983_bde9d906fe_3, local_t2p_l1984_2b51bcf4b0_4):
    "Generated function: fn_resource_0_mjs_t2p_method_14628____e471987e4c"
    global _linked_fn_resource_0_mjs_t2p_method_14628____e471987e4c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_14628____e471987e4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_14628____e471987e4c = True
    with state._heap.frame(state, (local_t2p_l1980_83959ea4b5_0, local_t2p_l1981_c0379a5fc1_1, local_t2p_l1982_6cf48d280e_2, local_t2p_l1983_bde9d906fe_3, local_t2p_l1984_2b51bcf4b0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("rec")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1985_5cf8a280ac_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1985_5cf8a280ac_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("kind")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1986_f10bbc911d_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("heads")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1987_b6d538e9cc_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("seenCells")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1988_484bf9175f_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1985_5cf8a280ac_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1983_bde9d906fe_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("records")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1989_b097d7e915_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1989_b097d7e915_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1989_b097d7e915_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "get"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1990_3d7817d003_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1990_3d7817d003_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l1989_b097d7e915_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l1990_3d7817d003_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l1991_c8a5228dd7_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l1991_c8a5228dd7_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l1991_c8a5228dd7_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l1989_b097d7e915_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l1990_3d7817d003_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        try:
                            value_48 = local_t2p_l1984_2b51bcf4b0_4.get()
                            value_49 = _Cell(value_48)
                            value_50 = _Vector([value_49], 1)
                            local_t2p_l1992_067d0656f1_50 = _roots.bind(_Cell(value_50))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l1992_067d0656f1_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_43, value_45, value_47, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = local_t2p_l1985_5cf8a280ac_8
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l1993_5c4acc44af_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l1993_5c4acc44af_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l1993_5c4acc44af_61
                    value_64 = value_63.tag
                    value_65 = value_64 == 0
                    value_66 = value_65
                    if not value_65:
                        value_67 = local_t2p_l1993_5c4acc44af_61
                        value_68 = value_67.tag
                        value_69 = value_68 == 1
                        value_66 = value_69
                    if value_66:
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_71)
                        value_70 = value_71
                    else:
                        value_72 = local_t2p_l1993_5c4acc44af_61
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("spec")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_70 = value_75
                    value_76 = _roots.keep(value_70)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_77)
                value_79 = not (value_78)
                value_80 = value_79
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_80,))
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_82)
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l1981_c0379a5fc1_1.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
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
                value_87 = local_t2p_l1986_f10bbc911d_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l1985_5cf8a280ac_8
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("spec")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("kind")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = local_t2p_l1986_f10bbc911d_12.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = "chain"
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_104,))
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_103, value_106)
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_110)
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l1985_5cf8a280ac_8
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("entries")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_115, value_116)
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
                value_118 = local_t2p_l1987_b6d538e9cc_16.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    try:
                        value_120 = _Vector([], 0)
                        local_t2p_l1994_71b75ba5a0_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l1994_71b75ba5a0_120)
                    value_123 = value_122
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l1988_484bf9175f_20.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("Set")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    try:
                        value_134 = _Vector([], 0)
                        local_t2p_l1995_68253e7ea1_134 = _roots.bind(_Cell(value_134))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_136 = _roots.keep(local_t2p_l1995_68253e7ea1_134)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_133, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_140)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_142 = local_t2p_l1985_5cf8a280ac_8
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("entries")
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_145, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l1996_356c446084_149 = _roots.bind(_Cell(value_149))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l1996_356c446084_149.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(0.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_152, value_153)
                        local_t2p_l1997_acde40acd6_154 = value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_158 = local_t2p_l1997_acde40acd6_154
                                            value_159 = value_158 >= 0.0
                                            value_160 = value_159
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_160:
                                            break
                                        try:
                                            def value_161():
                                                nonlocal local_t2p_l1997_acde40acd6_154
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l1996_356c446084_149.get()
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = local_t2p_l1997_acde40acd6_154
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_163, value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        local_t2p_l1998_b44d98d499_166 = value_166
                                                        _roots.scopes[-1].append(local_t2p_l1998_b44d98d499_166)
                                                    with _roots.heap.statement_context:
                                                        value_168 = _Cell("cell")
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = _Cell(False)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_168, value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        local_t2p_l1999_8519d420e3_170 = value_170
                                                        _roots.scopes[-1].append(local_t2p_l1999_8519d420e3_170)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_172 = local_t2p_l1983_bde9d906fe_3.get()
                                                                _stmt_stack[-1].append(value_172)
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = _Cell("abdicated")
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_173, value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                local_t2p_l2000_20f210833c_175 = value_175
                                                                _roots.scopes[-1].append(local_t2p_l2000_20f210833c_175)
                                                            with _roots.heap.statement_context:
                                                                value_177 = local_t2p_l2000_20f210833c_175
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = "has"
                                                                value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_179,))
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_178, value_181)
                                                                _stmt_stack[-1].append(value_182)
                                                                local_t2p_l2001_7ef093e21e_182 = value_182
                                                                _roots.scopes[-1].append(local_t2p_l2001_7ef093e21e_182)
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l2000_20f210833c_175
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = local_t2p_l2001_7ef093e21e_182
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_185, value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                local_t2p_l2002_46b133a14b_188 = value_188
                                                                _roots.scopes[-1].append(local_t2p_l2002_46b133a14b_188)
                                                            value_190 = local_t2p_l2002_46b133a14b_188
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = local_t2p_l2000_20f210833c_175
                                                            value_193 = _Cell(value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = local_t2p_l2001_7ef093e21e_182
                                                            value_195 = _Cell(value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_196 = local_t2p_l1998_b44d98d499_166
                                                                    value_197 = _Cell(value_196)
                                                                    value_198 = _Vector([value_197], 1)
                                                                    local_t2p_l2003_7af383778a_198 = _roots.bind(_Cell(value_198))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_200 = _roots.keep(local_t2p_l2003_7af383778a_198)
                                                                value_201 = value_200
                                                            value_202 = _Cell(value_201)
                                                            _stmt_stack[-1].append(value_202)
                                                            value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_191, value_193, value_195, value_202)
                                                            _stmt_stack[-1].append(value_203)
                                                            value_204 = value_203
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_205)
                                                        if value_206:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_207 = local_t2p_l1999_8519d420e3_170
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = local_t2p_l1986_f10bbc911d_12.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = _Cell(value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = "keyed"
                                                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_213,))
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_212, value_215)
                                                        value_217 = value_216
                                                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_217,))
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_219)
                                                        if value_220:
                                                            value_222 = local_t2p_l1998_b44d98d499_166
                                                            value_223 = _Cell(value_222)
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = _Cell("options")
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_223, value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = _Cell("key")
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_226, value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_221 = value_228
                                                        else:
                                                            value_229 = local_t2p_l1986_f10bbc911d_12.get()
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = "list"
                                                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_233,))
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_232, value_235)
                                                            value_237 = value_236
                                                            value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_237,))
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell(value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_239)
                                                            if value_240:
                                                                value_242 = local_t2p_l1998_b44d98d499_166
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell("options")
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_243, value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = _Cell(value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell("id")
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_246, value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_241 = value_248
                                                            else:
                                                                value_249 = local_t2p_l1986_f10bbc911d_12.get()
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = "hoc"
                                                                value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_253,))
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_252, value_255)
                                                                value_257 = value_256
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_259)
                                                                if value_260:
                                                                    value_262 = local_t2p_l1982_6cf48d280e_2.get()
                                                                    _stmt_stack[-1].append(value_262)
                                                                    value_263 = _Cell(value_262)
                                                                    _stmt_stack[-1].append(value_263)
                                                                    value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                                                                    _stmt_stack[-1].append(value_264)
                                                                    value_265 = _Cell(value_264)
                                                                    _stmt_stack[-1].append(value_265)
                                                                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = _Cell(value_266)
                                                                    _stmt_stack[-1].append(value_267)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_268 = local_t2p_l1998_b44d98d499_166
                                                                            value_269 = _Cell(value_268)
                                                                            value_270 = _Vector([value_269], 1)
                                                                            local_t2p_l2004_c38ca3cb0f_270 = _roots.bind(_Cell(value_270))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_272 = _roots.keep(local_t2p_l2004_c38ca3cb0f_270)
                                                                        value_273 = value_272
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = _Cell("hocCell")
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_265, value_267, value_274, value_275, value_276)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_261 = value_277
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_278 = 0.0
                                                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_278,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_280)
                                                                        value_281 = value_280
                                                                    value_261 = value_281
                                                                value_241 = value_261
                                                            value_221 = value_241
                                                        value_282 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_208, value_282)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_284 = local_t2p_l1988_484bf9175f_20.get()
                                                                _stmt_stack[-1].append(value_284)
                                                                value_285 = _Cell(value_284)
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                local_t2p_l2005_5e6587bdf0_286 = value_286
                                                                _roots.scopes[-1].append(local_t2p_l2005_5e6587bdf0_286)
                                                            with _roots.heap.statement_context:
                                                                value_288 = local_t2p_l2005_5e6587bdf0_286
                                                                value_289 = _Cell(value_288)
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = "has"
                                                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_290,))
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = _Cell(value_291)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_289, value_292)
                                                                _stmt_stack[-1].append(value_293)
                                                                local_t2p_l2006_4eeafad773_293 = value_293
                                                                _roots.scopes[-1].append(local_t2p_l2006_4eeafad773_293)
                                                            with _roots.heap.statement_context:
                                                                value_295 = local_t2p_l2005_5e6587bdf0_286
                                                                value_296 = _Cell(value_295)
                                                                _stmt_stack[-1].append(value_296)
                                                                value_297 = local_t2p_l2006_4eeafad773_293
                                                                value_298 = _Cell(value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_296, value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                local_t2p_l2007_8fcd3faea7_299 = value_299
                                                                _roots.scopes[-1].append(local_t2p_l2007_8fcd3faea7_299)
                                                            value_301 = local_t2p_l2007_8fcd3faea7_299
                                                            value_302 = _Cell(value_301)
                                                            _stmt_stack[-1].append(value_302)
                                                            value_303 = local_t2p_l2005_5e6587bdf0_286
                                                            value_304 = _Cell(value_303)
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = local_t2p_l2006_4eeafad773_293
                                                            value_306 = _Cell(value_305)
                                                            _stmt_stack[-1].append(value_306)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_307 = local_t2p_l1999_8519d420e3_170
                                                                    value_308 = _Cell(value_307)
                                                                    _stmt_stack[-1].append(value_308)
                                                                    value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                                                                    _stmt_stack[-1].append(value_309)
                                                                    value_310 = _Cell(value_309)
                                                                    _stmt_stack[-1].append(value_310)
                                                                    value_311 = _roots.keep(_Vector([value_310], 1))
                                                                    local_t2p_l2008_5f870fe065_311 = _roots.bind(_Cell(value_311))
                                                                value_313 = _roots.keep(local_t2p_l2008_5f870fe065_311)
                                                                value_314 = value_313
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_302, value_304, value_306, value_315)
                                                            _stmt_stack[-1].append(value_316)
                                                            value_317 = value_316
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_318)
                                                        if value_319:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_320 = local_t2p_l1988_484bf9175f_20.get()
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell(value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                local_t2p_l2009_f670b30780_322 = value_322
                                                                _roots.scopes[-1].append(local_t2p_l2009_f670b30780_322)
                                                            with _roots.heap.statement_context:
                                                                value_324 = local_t2p_l2009_f670b30780_322
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = "add"
                                                                value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_326,))
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _Cell(value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_325, value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                local_t2p_l2010_212b194a15_329 = value_329
                                                                _roots.scopes[-1].append(local_t2p_l2010_212b194a15_329)
                                                            with _roots.heap.statement_context:
                                                                value_331 = local_t2p_l2009_f670b30780_322
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = local_t2p_l2010_212b194a15_329
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_332, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                local_t2p_l2011_a12269e2a2_335 = value_335
                                                                _roots.scopes[-1].append(local_t2p_l2011_a12269e2a2_335)
                                                            value_337 = local_t2p_l2011_a12269e2a2_335
                                                            value_338 = _Cell(value_337)
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = local_t2p_l2009_f670b30780_322
                                                            value_340 = _Cell(value_339)
                                                            _stmt_stack[-1].append(value_340)
                                                            value_341 = local_t2p_l2010_212b194a15_329
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_343 = local_t2p_l1999_8519d420e3_170
                                                                    value_344 = _Cell(value_343)
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                                                    _stmt_stack[-1].append(value_345)
                                                                    value_346 = _Cell(value_345)
                                                                    _stmt_stack[-1].append(value_346)
                                                                    value_347 = _roots.keep(_Vector([value_346], 1))
                                                                    local_t2p_l2012_bae27620fb_347 = _roots.bind(_Cell(value_347))
                                                                value_349 = _roots.keep(local_t2p_l2012_bae27620fb_347)
                                                                value_350 = value_349
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_338, value_340, value_342, value_351)
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = value_352
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_354 = local_t2p_l1987_b6d538e9cc_16.get()
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = _Cell(value_354)
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                local_t2p_l2013_55024c2d40_356 = value_356
                                                                _roots.scopes[-1].append(local_t2p_l2013_55024c2d40_356)
                                                            with _roots.heap.statement_context:
                                                                value_358 = local_t2p_l2013_55024c2d40_356
                                                                value_359 = _Cell(value_358)
                                                                _stmt_stack[-1].append(value_359)
                                                                value_360 = "push"
                                                                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_360,))
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = _Cell(value_361)
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_359, value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                local_t2p_l2014_0259681da8_363 = value_363
                                                                _roots.scopes[-1].append(local_t2p_l2014_0259681da8_363)
                                                            with _roots.heap.statement_context:
                                                                value_365 = local_t2p_l2013_55024c2d40_356
                                                                value_366 = _Cell(value_365)
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = local_t2p_l2014_0259681da8_363
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_366, value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                local_t2p_l2015_5f0ad967f0_369 = value_369
                                                                _roots.scopes[-1].append(local_t2p_l2015_5f0ad967f0_369)
                                                            value_371 = local_t2p_l2015_5f0ad967f0_369
                                                            value_372 = _Cell(value_371)
                                                            _stmt_stack[-1].append(value_372)
                                                            value_373 = local_t2p_l2013_55024c2d40_356
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = local_t2p_l2014_0259681da8_363
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_377 = local_t2p_l1998_b44d98d499_166
                                                                    value_378 = _Cell(value_377)
                                                                    value_379 = _Vector([value_378], 1)
                                                                    local_t2p_l2016_ca709060e8_379 = _roots.bind(_Cell(value_379))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_381 = _roots.keep(local_t2p_l2016_ca709060e8_379)
                                                                value_382 = value_381
                                                            value_383 = _Cell(value_382)
                                                            _stmt_stack[-1].append(value_383)
                                                            value_384 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_372, value_374, value_376, value_383)
                                                            _stmt_stack[-1].append(value_384)
                                                            value_385 = value_384
                                            value_161()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_386():
                                                nonlocal local_t2p_l1997_acde40acd6_154
                                                _stmt_stack.append([])
                                                try:
                                                    value_387 = local_t2p_l1996_356c446084_149.get()
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = _Cell(value_387)
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = local_t2p_l1997_acde40acd6_154
                                                    value_390 = value_389 + 1.0
                                                    value_391 = _Cell(value_390)
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_388, value_391)
                                                    local_t2p_l1997_acde40acd6_154 = value_392
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_386()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_157:
                                if value_157.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2017_f3861869a8_392 = _roots.bind(_Cell(value_157.value))
                                        with _roots.heap.statement_context:
                                            value_394 = None
                                            try:
                                                try:
                                                    def value_396():
                                                        nonlocal local_t2p_l1997_acde40acd6_154
                                                        with _roots.heap.statement_context:
                                                            value_397 = local_t2p_l1996_356c446084_149.get()
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = _Cell(value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_398)
                                                    value_396()
                                                except _Thrown as value_395:
                                                    if value_395.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2018_b7ee36701f_399 = _roots.bind(_Cell(value_395.value))
                                                    else:
                                                        raise
                                            except BaseException as value_395:
                                                value_394 = value_395
                                            if not isinstance(value_394, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_394):
                                                        pass
                                                except BaseException as value_395:
                                                    value_394 = value_395
                                            if value_394 is not None:
                                                raise value_394
                                        _stmt_stack.append([])
                                        try:
                                            value_401 = local_t2p_l2017_f3861869a8_392.get()
                                            _stmt_stack[-1].append(value_401)
                                            raise _Thrown("_exception_1aae260824799b", value_401, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_157:
                            value_156 = value_157
                        if not isinstance(value_156, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_156):
                                    _stmt_stack.append([])
                                    try:
                                        value_402 = local_t2p_l1996_356c446084_149.get()
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = _Cell(value_402)
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_403)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_157:
                                value_156 = value_157
                        if value_156 is not None:
                            raise value_156
            _stmt_stack.append([])
            try:
                value_405 = local_t2p_l1987_b6d538e9cc_16.get()
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_406)
                _stmt_stack[-1].append(value_407)
                raise _Return(value_407)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_408)
                raise _Return(value_408)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_16285____a596a70601 = False
def fn_resource_0_mjs_t2p_call_16285____a596a70601(state, local_t2p_l2195_c3c4fc91dd_0, local_t2p_l2196_3c6419624f_1, local_t2p_l2197_874d0bf6f4_2, local_t2p_l2198_0cc618c779_3, local_t2p_l2199_cf8cf7ed6a_4, local_t2p_l2200_6ccf5f0f22_5):
    "Generated function: fn_resource_0_mjs_t2p_call_16285____a596a70601"
    global _linked_fn_resource_0_mjs_t2p_call_16285____a596a70601, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_16285____a596a70601:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_16285____a596a70601 = True
    with state._heap.frame(state, (local_t2p_l2195_c3c4fc91dd_0, local_t2p_l2196_3c6419624f_1, local_t2p_l2197_874d0bf6f4_2, local_t2p_l2198_0cc618c779_3, local_t2p_l2199_cf8cf7ed6a_4, local_t2p_l2200_6ccf5f0f22_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2195_c3c4fc91dd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2196_3c6419624f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2200_6ccf5f0f22_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2197_874d0bf6f4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2198_0cc618c779_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2200_6ccf5f0f22_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_16285____92b36fe75e(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_16104____686d393b90 = False
def fn_resource_0_mjs_t2p_call_16104____686d393b90(state, local_t2p_l2258_4d645b49bd_0, local_t2p_l2259_01420724b8_1, local_t2p_l2260_0b6b92a911_2, local_t2p_l2261_060daab1a6_3, local_t2p_l2262_1bffba8a5f_4, local_t2p_l2263_2b24e2487d_5, local_t2p_l2264_adfcef743e_6):
    "Generated function: fn_resource_0_mjs_t2p_call_16104____686d393b90"
    global _linked_fn_resource_0_mjs_t2p_call_16104____686d393b90, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_16104____686d393b90:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_16104____686d393b90 = True
    with state._heap.frame(state, (local_t2p_l2258_4d645b49bd_0, local_t2p_l2259_01420724b8_1, local_t2p_l2260_0b6b92a911_2, local_t2p_l2261_060daab1a6_3, local_t2p_l2262_1bffba8a5f_4, local_t2p_l2263_2b24e2487d_5, local_t2p_l2264_adfcef743e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2258_4d645b49bd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2259_01420724b8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2260_0b6b92a911_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2264_adfcef743e_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2261_060daab1a6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2262_1bffba8a5f_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2264_adfcef743e_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_16104____356a6f92f3(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_resource_0_mjs_t2p_method_17443____1eeaf771c6 = False
def fn_resource_0_mjs_t2p_method_17443____1eeaf771c6(state, local_t2p_l2495_13b9f85965_0, local_t2p_l2496_cc2474c345_1, local_t2p_l2497_7055b39e26_2, local_t2p_l2498_a9388efdb3_3, local_t2p_l2499_5ceae92f47_4):
    "Generated function: fn_resource_0_mjs_t2p_method_17443____1eeaf771c6"
    global _linked_fn_resource_0_mjs_t2p_method_17443____1eeaf771c6, unit_73e301235121, unit_891d62c5f64a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_17443____1eeaf771c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_17443____1eeaf771c6 = True
    with state._heap.frame(state, (local_t2p_l2495_13b9f85965_0, local_t2p_l2496_cc2474c345_1, local_t2p_l2497_7055b39e26_2, local_t2p_l2498_a9388efdb3_3, local_t2p_l2499_5ceae92f47_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2498_a9388efdb3_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("mutateListeners")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2500_fc8fcd43c5_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2500_fc8fcd43c5_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2500_fc8fcd43c5_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "add"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2501_fd99b11bf2_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2501_fd99b11bf2_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2500_fc8fcd43c5_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2501_fd99b11bf2_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2502_fdcfea9e7c_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2502_fdcfea9e7c_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2502_fdcfea9e7c_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2500_fc8fcd43c5_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2501_fd99b11bf2_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2499_5ceae92f47_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l2503_c261f21df5_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l2503_c261f21df5_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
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
            _stmt_stack.append([])
            try:
                value_39 = _Cell("")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("()=>{this.mutateListeners.delete(fn)}")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2495_13b9f85965_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2498_a9388efdb3_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l2499_5ceae92f47_4.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_17491____9bb303e655(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _storage._copy_1aae260824799b(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _storage._copy_1aae260824799b(value_56, True)
                        value_58 = _Cell(value_57)
                        return value_50(value_52, value_55, value_58)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_17491____9bb303e655, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_17491____9bb303e655), (state, capture0, capture1, capture2,))
                value_59 = _roots.keep(value_50(value_45, value_47, value_49))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_39, value_40, value_41, value_42, value_43, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b = False
def fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b(state, local_t2p_l2593_ab8eb839e7_0, local_t2p_l2594_ea5c1a321f_1, local_t2p_l2595_59b0245e7d_2, local_t2p_l2596_227c040324_3, local_t2p_l2597_9d3a32059e_4):
    "Generated function: fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b"
    global _linked_fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b = True
    with state._heap.frame(state, (local_t2p_l2593_ab8eb839e7_0, local_t2p_l2594_ea5c1a321f_1, local_t2p_l2595_59b0245e7d_2, local_t2p_l2596_227c040324_3, local_t2p_l2597_9d3a32059e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2593_ab8eb839e7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2594_ea5c1a321f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2595_59b0245e7d_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2596_227c040324_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2597_9d3a32059e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_17959____ad6517492f(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6 = False
def fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6(state, local_t2p_l2855_6f52219a3d_0, local_t2p_l2856_5d0ed34e59_1, local_t2p_l2857_f78e45654b_2, local_t2p_l2858_a5ea0523f1_3, local_t2p_l2859_3c82ec4b61_4):
    "Generated function: fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6"
    global _linked_fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6 = True
    with state._heap.frame(state, (local_t2p_l2855_6f52219a3d_0, local_t2p_l2856_5d0ed34e59_1, local_t2p_l2857_f78e45654b_2, local_t2p_l2858_a5ea0523f1_3, local_t2p_l2859_3c82ec4b61_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("records")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Map")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l2860_cccc1bde53_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2860_cccc1bde53_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_7, value_8, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("factories")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("Map")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l2861_b70f6fbd49_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l2861_b70f6fbd49_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_22, value_23, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("mutateListeners")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("Set")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l2862_12b3516db0_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l2862_12b3516db0_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_42, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_37, value_38, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("handleScopes")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("Map")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = _Vector([], 0)
                        local_t2p_l2863_f6417a77c1_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l2863_f6417a77c1_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_57, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_52, value_53, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("dirty")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("Set")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = _Vector([], 0)
                        local_t2p_l2864_eb82e885b4_73 = _roots.bind(_Cell(value_73))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l2864_eb82e885b4_73)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_72, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_67, value_68, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("flushScheduled")
                _stmt_stack[-1].append(value_83)
                value_84 = False
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_84,))
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_82, value_83, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("abdicated")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("WeakSet")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                with _roots.heap.scope_context:
                    try:
                        value_95 = _Vector([], 0)
                        local_t2p_l2865_2f44a2d4a9_95 = _roots.bind(_Cell(value_95))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = _roots.keep(local_t2p_l2865_2f44a2d4a9_95)
                    value_98 = value_97
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_94, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_89, value_90, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("entryErrorListeners")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("Set")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    try:
                        value_110 = _Vector([], 0)
                        local_t2p_l2866_fc3f3a72d8_110 = _roots.bind(_Cell(value_110))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l2866_fc3f3a72d8_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_109, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_104, value_105, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("registerFactory")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(2.0)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("(rawOptions,component)=>{const options=rawOptions;const record=this.factoryRecord(options.name);if(record.definition!==void 0)throw new Error(`slot factory \"${options.name}\" already has a definition`);for(const childKey of Object.keys(options.children??{})){const childRecord=this.records.get(childKey);if(childRecord?.spec!==void 0)throw new Error(`slot \"${childKey}\" is already declared (by ${childRecord.declaredBy??`an unknown entry`})`)}if(options.store!==void 0&&typeof options.store!==`function`){const pinned=this.handleScopes.get(options.store);if(pinned!==void 0&&pinned.scope!==options.scope)throw new Error(`store handle mounted under factory \"${options.name}\" (scope \"${options.scope}\") is already mounted under scope \"${pinned.scope}\" — one handle, one scope`);if(pinned!==void 0)pinned.count+=1;else this.handleScopes.set(options.store,{scope:options.scope,count:1})}const definition={name:options.name,component,scope:options.scope,...options.inline===void 0?{}:{inline:options.inline},...options.children===void 0?{}:{children:options.children},...options.store===void 0?{}:{store:options.store},...options.inject===void 0?{}:{inject:options.inject},...options.locale===void 0?{}:{locale:options.locale},...options.slots===void 0?{}:{slots:options.slots},...options.registrant===void 0?{}:{registrant:options.registrant},...options.module===void 0?{}:{module:options.module}};record.definition=definition;this.markFactoryDirty(record);const declarations=[];for(const[childKey,childSpec]of Object.entries(options.children??{})){const childRecord=this.record(childKey);childRecord.spec=childSpec;childRecord.declaredBy=`factory \"${options.name}\"${options.registrant?` (${options.registrant})`:``}`;childRecord.parent=`factory:${options.name}`;childRecord.declarationEpoch+=1;declarations.push([childKey,childRecord])}for(const[childKey,childRecord]of declarations)this.markDirty(childKey,childRecord);for(const[,childRecord]of declarations)this.notifyDeclaration(childRecord);return()=>{if(record.definition!==definition)return;record.definition=void 0;this.markFactoryDirty(record);if(definition.store!==void 0&&typeof definition.store!==`function`){const pinned=this.handleScopes.get(definition.store);if(pinned!==void 0&&--pinned.count===0)this.handleScopes.delete(definition.store)}this.releaseChildren(definition.children)}}")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l2855_6f52219a3d_0.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l2858_a5ea0523f1_3.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                def value_130(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7550____d338c6a2c8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_131 = capture0.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture1.get()
                        value_134 = _storage._copy_1aae260824799b(value_133, True)
                        value_135 = _Cell(value_134)
                        return value_130(value_132, value_135)
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7550____d338c6a2c8, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7550____d338c6a2c8), (state, capture0, capture1,))
                value_136 = _roots.keep(value_130(value_127, value_129))
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_121, value_122, value_123, value_124, value_125, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_119, value_120, value_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = _Cell("root")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(False)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_141, value_142)
                _stmt_stack[-1].append(value_143)
                local_t2p_l2867_8f9bdcf0d5_143 = value_143
                _roots.scopes[-1].append(local_t2p_l2867_8f9bdcf0d5_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l2867_8f9bdcf0d5_143
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                with _roots.heap.scope_context:
                    try:
                        value_147 = local_t2p_l2858_a5ea0523f1_3.get()
                        local_t2p_l2868_b317765c19_147 = value_147
                        _roots.scopes[-1].append(local_t2p_l2868_b317765c19_147)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l2868_b317765c19_147
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = "record"
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_151,))
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_150, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l2869_ddd0305f97_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l2869_ddd0305f97_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l2868_b317765c19_147
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l2869_ddd0305f97_154
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_157, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l2870_2aee5315ee_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l2870_2aee5315ee_160)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_162 = local_t2p_l2870_2aee5315ee_160
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = local_t2p_l2868_b317765c19_147
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l2869_ddd0305f97_154
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    with _roots.heap.scope_context:
                        try:
                            value_168 = "root"
                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_168,))
                            value_170 = _Cell(value_169)
                            value_171 = _Vector([value_170], 1)
                            local_t2p_l2871_691a6d4acb_171 = _roots.bind(_Cell(value_171))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_173 = _roots.keep(local_t2p_l2871_691a6d4acb_171)
                        value_174 = value_173
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_163, value_165, value_167, value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = value_176
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_146, value_178)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_180 = local_t2p_l2867_8f9bdcf0d5_143
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l2872_70ca752c9f_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l2872_70ca752c9f_182)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_184 = "spec"
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_184,))
                        local_t2p_l2873_c16f6eaadb_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l2873_c16f6eaadb_185)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_187 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_187)
                                    local_t2p_l2874_8fdb0a19c9_187 = value_187
                                    _roots.scopes[-1].append(local_t2p_l2874_8fdb0a19c9_187)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l2874_8fdb0a19c9_187
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell("kind")
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = "single"
                                    value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_192,))
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_190, value_191, value_194)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_196 = local_t2p_l2874_8fdb0a19c9_187
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell("scope")
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = "root"
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_199,))
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_197, value_198, value_201)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_203 = local_t2p_l2874_8fdb0a19c9_187
                                value_204 = value_203
                            local_t2p_l2875_fa6bfcd261_204 = value_204
                            _roots.scopes[-1].append(local_t2p_l2875_fa6bfcd261_204)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l2872_70ca752c9f_182
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l2873_c16f6eaadb_185
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = local_t2p_l2875_fa6bfcd261_204
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(True)
                            _stmt_stack[-1].append(value_212)
                            value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_207, value_209, value_211, value_212)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_214 = local_t2p_l2875_fa6bfcd261_204
                        value_215 = value_214
                    value_216 = _roots.keep(value_215)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_217 = local_t2p_l2867_8f9bdcf0d5_143
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                        _stmt_stack[-1].append(value_219)
                        local_t2p_l2876_52add3e195_219 = value_219
                        _roots.scopes[-1].append(local_t2p_l2876_52add3e195_219)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_221 = "declaredBy"
                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_221,))
                        local_t2p_l2877_b1b7ff14a7_222 = value_222
                        _roots.scopes[-1].append(local_t2p_l2877_b1b7ff14a7_222)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_224 = "(built-in)"
                            value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_224,))
                            local_t2p_l2878_02cfe5e390_225 = value_225
                            _roots.scopes[-1].append(local_t2p_l2878_02cfe5e390_225)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_227 = local_t2p_l2876_52add3e195_219
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = local_t2p_l2877_b1b7ff14a7_222
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l2878_02cfe5e390_225
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(True)
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_228, value_230, value_232, value_233)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_235 = local_t2p_l2878_02cfe5e390_225
                        value_236 = value_235
                    value_237 = _roots.keep(value_236)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_238 = local_t2p_l2867_8f9bdcf0d5_143
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                        _stmt_stack[-1].append(value_240)
                        local_t2p_l2879_a3a324f11c_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l2879_a3a324f11c_240)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_242 = "declarationEpoch"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_242,))
                        local_t2p_l2880_e3fd7a56c0_243 = value_243
                        _roots.scopes[-1].append(local_t2p_l2880_e3fd7a56c0_243)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_245 = 1.0
                            value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_245,))
                            local_t2p_l2881_34a726802b_246 = value_246
                            _roots.scopes[-1].append(local_t2p_l2881_34a726802b_246)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_248 = local_t2p_l2879_a3a324f11c_240
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = local_t2p_l2880_e3fd7a56c0_243
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = local_t2p_l2881_34a726802b_246
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(True)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_249, value_251, value_253, value_254)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_256 = local_t2p_l2881_34a726802b_246
                        value_257 = value_256
                    value_258 = _roots.keep(value_257)
            except (_Return, _Thrown) as _stmt_error:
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
                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_259)
                return value_259
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_class_expression_7226_88ea16f423 = False
def fn_resource_0_mjs_t2p_class_expression_7226_88ea16f423(state, local_t2p_l2888_dbea72fed7_0, local_t2p_l2889_9fbe72d862_1):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_7226_88ea16f423"
    global _linked_fn_resource_0_mjs_t2p_class_expression_7226_88ea16f423, unit_05b0e11c6767, unit_0f7ae018257e, unit_232313f05355, unit_2a4ff9200202, unit_2d3b924127bd, unit_36522bb3f655, unit_3d0c4d3b503e, unit_4c2ce7d21b60, unit_508c2b477129, unit_6f581fc356f0, unit_891d62c5f64a, unit_a75de213592d, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_e8a5ae1c6959, unit_ea6b3ecffbf5, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_7226_88ea16f423:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_7226_88ea16f423 = True
    with state._heap.frame(state, (local_t2p_l2888_dbea72fed7_0, local_t2p_l2889_9fbe72d862_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("SlotCore")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l2890_a92042bd63_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l2890_a92042bd63_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l2891_dcab88f2e5_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2891_dcab88f2e5_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("SlotCore")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l2890_a92042bd63_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_construct_7226____1c16fc417e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_construct_7226____1c16fc417e, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_construct_7226____1c16fc417e), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l2891_dcab88f2e5_7
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_9, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l2892_29ce2b5977_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l2892_29ce2b5977_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2892_29ce2b5977_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("prototype")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l2893_68e7608564_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l2893_68e7608564_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2893_68e7608564_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("factory")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("factory")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(1.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2890_a92042bd63_5
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_9898____305d18fb58(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                return value_45(value_47, value_49, value_51)
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_9898____305d18fb58, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_9898____305d18fb58), (state, capture0, capture1, capture2,))
                        value_52 = _roots.keep(value_45(value_40, value_42, value_44))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_37, value_38, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_35, value_36, value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2893_68e7608564_32
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("factoryVersion")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("factoryVersion")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(1.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l2890_a92042bd63_5
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        def value_68(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_9956____5c4a529771(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_69 = capture0.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                return value_68(value_70, value_72, value_74)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_9956____5c4a529771, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_9956____5c4a529771), (state, capture0, capture1, capture2,))
                        value_75 = _roots.keep(value_68(value_63, value_65, value_67))
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_60, value_61, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_58, value_59, value_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l2893_68e7608564_32
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("subscribeFactory")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("subscribeFactory")
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(2.0)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l2890_a92042bd63_5
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        def value_91(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_508c2b477129.fn_resource_0_mjs_t2p_call_10021____0799a347aa(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_92 = capture0.get()
                                value_93 = _Cell(value_92)
                                value_94 = capture1.get()
                                value_95 = _Cell(value_94)
                                value_96 = capture2.get()
                                value_97 = _Cell(value_96)
                                return value_91(value_93, value_95, value_97)
                            return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_call_10021____0799a347aa, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_call_10021____0799a347aa), (state, capture0, capture1, capture2,))
                        value_98 = _roots.keep(value_91(value_86, value_88, value_90))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_83, value_84, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_81, value_82, value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l2893_68e7608564_32
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("isFactoryLive")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("isFactoryLive")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(1.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l2890_a92042bd63_5
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10168____4c5e687878(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture1.get()
                                value_118 = _Cell(value_117)
                                value_119 = capture2.get()
                                value_120 = _Cell(value_119)
                                return value_114(value_116, value_118, value_120)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10168____4c5e687878, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10168____4c5e687878), (state, capture0, capture1, capture2,))
                        value_121 = _roots.keep(value_114(value_109, value_111, value_113))
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_106, value_107, value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_104, value_105, value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_126 = local_t2p_l2893_68e7608564_32
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("register")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("register")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(2.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l2890_a92042bd63_5
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        def value_137(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10262____7062b09c88(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_138 = capture0.get()
                                value_139 = _Cell(value_138)
                                value_140 = capture1.get()
                                value_141 = _Cell(value_140)
                                value_142 = capture2.get()
                                value_143 = _Cell(value_142)
                                return value_137(value_139, value_141, value_143)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10262____7062b09c88, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10262____7062b09c88), (state, capture0, capture1, capture2,))
                        value_144 = _roots.keep(value_137(value_132, value_134, value_136))
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_129, value_130, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_127, value_128, value_147)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l2893_68e7608564_32
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("isLive")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("isLive")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(1.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l2890_a92042bd63_5
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        def value_160(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_resource_0_mjs_t2p_call_14456____2c9efc29ca(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture1.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture2.get()
                                value_166 = _Cell(value_165)
                                return value_160(value_162, value_164, value_166)
                            return _Function(fn_resource_0_mjs_t2p_call_14456____2c9efc29ca, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_14456____2c9efc29ca), (state, capture0, capture1, capture2,))
                        value_167 = _roots.keep(value_160(value_155, value_157, value_159))
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_152, value_153, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_150, value_151, value_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l2893_68e7608564_32
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell("entries")
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell("entries")
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(1.0)
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l2890_a92042bd63_5
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        def value_183(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_14565____597b3b5e01(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_184 = capture0.get()
                                value_185 = _Cell(value_184)
                                value_186 = capture1.get()
                                value_187 = _Cell(value_186)
                                value_188 = capture2.get()
                                value_189 = _Cell(value_188)
                                return value_183(value_185, value_187, value_189)
                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_14565____597b3b5e01, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_14565____597b3b5e01), (state, capture0, capture1, capture2,))
                        value_190 = _roots.keep(value_183(value_178, value_180, value_182))
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_175, value_176, value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_173, value_174, value_193)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_195 = local_t2p_l2893_68e7608564_32
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("entriesOfSlot")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("entriesOfSlot")
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(1.0)
                        _stmt_stack[-1].append(value_199)
                        value_200 = local_t2p_l2890_a92042bd63_5
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        def value_206(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_207 = capture0.get()
                                value_208 = _Cell(value_207)
                                value_209 = capture1.get()
                                value_210 = _Cell(value_209)
                                value_211 = capture2.get()
                                value_212 = _Cell(value_211)
                                return value_206(value_208, value_210, value_212)
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4), (state, capture0, capture1, capture2,))
                        value_213 = _roots.keep(value_206(value_201, value_203, value_205))
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_198, value_199, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_196, value_197, value_216)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_218 = local_t2p_l2893_68e7608564_32
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell("spec")
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("spec")
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(1.0)
                        _stmt_stack[-1].append(value_222)
                        value_223 = local_t2p_l2890_a92042bd63_5
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        def value_229(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_15075____294c8ad2cc(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_230 = capture0.get()
                                value_231 = _Cell(value_230)
                                value_232 = capture1.get()
                                value_233 = _Cell(value_232)
                                value_234 = capture2.get()
                                value_235 = _Cell(value_234)
                                return value_229(value_231, value_233, value_235)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_15075____294c8ad2cc, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_15075____294c8ad2cc), (state, capture0, capture1, capture2,))
                        value_236 = _roots.keep(value_229(value_224, value_226, value_228))
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_221, value_222, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_219, value_220, value_239)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l2893_68e7608564_32
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("specDynamic")
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("specDynamic")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(1.0)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l2890_a92042bd63_5
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        def value_252(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_15120____bd24c15629(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_253 = capture0.get()
                                value_254 = _Cell(value_253)
                                value_255 = capture1.get()
                                value_256 = _Cell(value_255)
                                value_257 = capture2.get()
                                value_258 = _Cell(value_257)
                                return value_252(value_254, value_256, value_258)
                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_15120____bd24c15629, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_15120____bd24c15629), (state, capture0, capture1, capture2,))
                        value_259 = _roots.keep(value_252(value_247, value_249, value_251))
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_244, value_245, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_242, value_243, value_262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_264 = local_t2p_l2893_68e7608564_32
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(1.0)
                        _stmt_stack[-1].append(value_268)
                        value_269 = local_t2p_l2890_a92042bd63_5
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        def value_275(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_15172____86836020f1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_276 = capture0.get()
                                value_277 = _Cell(value_276)
                                value_278 = capture1.get()
                                value_279 = _Cell(value_278)
                                value_280 = capture2.get()
                                value_281 = _Cell(value_280)
                                return value_275(value_277, value_279, value_281)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_15172____86836020f1, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_15172____86836020f1), (state, capture0, capture1, capture2,))
                        value_282 = _roots.keep(value_275(value_270, value_272, value_274))
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_267, value_268, value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_265, value_266, value_285)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_287 = local_t2p_l2893_68e7608564_32
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("declarationEpoch")
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("declarationEpoch")
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(1.0)
                        _stmt_stack[-1].append(value_291)
                        value_292 = local_t2p_l2890_a92042bd63_5
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        def value_298(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_17073____0dcd105336(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_299 = capture0.get()
                                value_300 = _Cell(value_299)
                                value_301 = capture1.get()
                                value_302 = _Cell(value_301)
                                value_303 = capture2.get()
                                value_304 = _Cell(value_303)
                                return value_298(value_300, value_302, value_304)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_17073____0dcd105336, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_17073____0dcd105336), (state, capture0, capture1, capture2,))
                        value_305 = _roots.keep(value_298(value_293, value_295, value_297))
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_290, value_291, value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_288, value_289, value_308)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_310 = local_t2p_l2893_68e7608564_32
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(2.0)
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l2890_a92042bd63_5
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        def value_321(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_17145____281e089906(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_322 = capture0.get()
                                value_323 = _Cell(value_322)
                                value_324 = capture1.get()
                                value_325 = _Cell(value_324)
                                value_326 = capture2.get()
                                value_327 = _Cell(value_326)
                                return value_321(value_323, value_325, value_327)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_17145____281e089906, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_17145____281e089906), (state, capture0, capture1, capture2,))
                        value_328 = _roots.keep(value_321(value_316, value_318, value_320))
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_313, value_314, value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_311, value_312, value_331)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_333 = local_t2p_l2893_68e7608564_32
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("subscribeDeclaration")
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell("subscribeDeclaration")
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell(2.0)
                        _stmt_stack[-1].append(value_337)
                        value_338 = local_t2p_l2890_a92042bd63_5
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        def value_344(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_17249____feb8b8f794(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_345 = capture0.get()
                                value_346 = _Cell(value_345)
                                value_347 = capture1.get()
                                value_348 = _Cell(value_347)
                                value_349 = capture2.get()
                                value_350 = _Cell(value_349)
                                return value_344(value_346, value_348, value_350)
                            return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_17249____feb8b8f794, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_17249____feb8b8f794), (state, capture0, capture1, capture2,))
                        value_351 = _roots.keep(value_344(value_339, value_341, value_343))
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_336, value_337, value_352)
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_334, value_335, value_354)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_356 = local_t2p_l2893_68e7608564_32
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell("getVersion")
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("getVersion")
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(1.0)
                        _stmt_stack[-1].append(value_360)
                        value_361 = local_t2p_l2890_a92042bd63_5
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        def value_367(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_368 = capture0.get()
                                value_369 = _Cell(value_368)
                                value_370 = capture1.get()
                                value_371 = _Cell(value_370)
                                value_372 = capture2.get()
                                value_373 = _Cell(value_372)
                                return value_367(value_369, value_371, value_373)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8), (state, capture0, capture1, capture2,))
                        value_374 = _roots.keep(value_367(value_362, value_364, value_366))
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_359, value_360, value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_357, value_358, value_377)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_379 = local_t2p_l2893_68e7608564_32
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("onMutate")
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell("onMutate")
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(1.0)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l2890_a92042bd63_5
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        def value_390(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_391 = capture0.get()
                                value_392 = _Cell(value_391)
                                value_393 = capture1.get()
                                value_394 = _Cell(value_393)
                                value_395 = capture2.get()
                                value_396 = _Cell(value_395)
                                return value_390(value_392, value_394, value_396)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_17443____6c6ad8b5c7), (state, capture0, capture1, capture2,))
                        value_397 = _roots.keep(value_390(value_385, value_387, value_389))
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_382, value_383, value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_380, value_381, value_400)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_402 = local_t2p_l2893_68e7608564_32
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell("reportEntryError")
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("reportEntryError")
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell(4.0)
                        _stmt_stack[-1].append(value_406)
                        value_407 = local_t2p_l2890_a92042bd63_5
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        value_411 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell(value_411)
                        _stmt_stack[-1].append(value_412)
                        def value_413(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_17529____0fa4b30476(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_414 = capture0.get()
                                value_415 = _Cell(value_414)
                                value_416 = capture1.get()
                                value_417 = _Cell(value_416)
                                value_418 = capture2.get()
                                value_419 = _Cell(value_418)
                                return value_413(value_415, value_417, value_419)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_17529____0fa4b30476, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_17529____0fa4b30476), (state, capture0, capture1, capture2,))
                        value_420 = _roots.keep(value_413(value_408, value_410, value_412))
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_405, value_406, value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_403, value_404, value_423)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_425 = local_t2p_l2893_68e7608564_32
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell("reportFactoryError")
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell("reportFactoryError")
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(3.0)
                        _stmt_stack[-1].append(value_429)
                        value_430 = local_t2p_l2890_a92042bd63_5
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        def value_436(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_17811____3456d7ba22(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_437 = capture0.get()
                                value_438 = _Cell(value_437)
                                value_439 = capture1.get()
                                value_440 = _Cell(value_439)
                                value_441 = capture2.get()
                                value_442 = _Cell(value_441)
                                return value_436(value_438, value_440, value_442)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_17811____3456d7ba22, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_17811____3456d7ba22), (state, capture0, capture1, capture2,))
                        value_443 = _roots.keep(value_436(value_431, value_433, value_435))
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_428, value_429, value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_426, value_427, value_446)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_448 = local_t2p_l2893_68e7608564_32
                        value_449 = _Cell(value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell("onEntryError")
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell("onEntryError")
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell(1.0)
                        _stmt_stack[-1].append(value_452)
                        value_453 = local_t2p_l2890_a92042bd63_5
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        def value_459(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_460 = capture0.get()
                                value_461 = _Cell(value_460)
                                value_462 = capture1.get()
                                value_463 = _Cell(value_462)
                                value_464 = capture2.get()
                                value_465 = _Cell(value_464)
                                return value_459(value_461, value_463, value_465)
                            return _Function(fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_17959____f57e1e6d1b), (state, capture0, capture1, capture2,))
                        value_466 = _roots.keep(value_459(value_454, value_456, value_458))
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_451, value_452, value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_449, value_450, value_469)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_471 = local_t2p_l2893_68e7608564_32
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell("releaseEntry")
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell("releaseEntry")
                        _stmt_stack[-1].append(value_474)
                        value_475 = _Cell(1.0)
                        _stmt_stack[-1].append(value_475)
                        value_476 = local_t2p_l2890_a92042bd63_5
                        value_477 = _Cell(value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_478)
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        def value_482(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_18057____89a91943a8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_483 = capture0.get()
                                value_484 = _Cell(value_483)
                                value_485 = capture1.get()
                                value_486 = _Cell(value_485)
                                value_487 = capture2.get()
                                value_488 = _Cell(value_487)
                                return value_482(value_484, value_486, value_488)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_18057____89a91943a8, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_18057____89a91943a8), (state, capture0, capture1, capture2,))
                        value_489 = _roots.keep(value_482(value_477, value_479, value_481))
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        value_491 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_474, value_475, value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_472, value_473, value_492)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_494 = local_t2p_l2893_68e7608564_32
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell("releaseChildren")
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("releaseChildren")
                        _stmt_stack[-1].append(value_497)
                        value_498 = _Cell(1.0)
                        _stmt_stack[-1].append(value_498)
                        value_499 = local_t2p_l2890_a92042bd63_5
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        value_501 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_501)
                        value_502 = _Cell(value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        def value_505(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_18288____1296a99dca(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_506 = capture0.get()
                                value_507 = _Cell(value_506)
                                value_508 = capture1.get()
                                value_509 = _Cell(value_508)
                                value_510 = capture2.get()
                                value_511 = _Cell(value_510)
                                return value_505(value_507, value_509, value_511)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_18288____1296a99dca, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_18288____1296a99dca), (state, capture0, capture1, capture2,))
                        value_512 = _roots.keep(value_505(value_500, value_502, value_504))
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_497, value_498, value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        value_516 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_495, value_496, value_515)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_517 = local_t2p_l2893_68e7608564_32
                        value_518 = _Cell(value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = _Cell("record")
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell("record")
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(1.0)
                        _stmt_stack[-1].append(value_521)
                        value_522 = local_t2p_l2890_a92042bd63_5
                        value_523 = _Cell(value_522)
                        _stmt_stack[-1].append(value_523)
                        value_524 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_524)
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_526)
                        value_527 = _Cell(value_526)
                        _stmt_stack[-1].append(value_527)
                        def value_528(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_18726____900f33e99a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_529 = capture0.get()
                                value_530 = _Cell(value_529)
                                value_531 = capture1.get()
                                value_532 = _Cell(value_531)
                                value_533 = capture2.get()
                                value_534 = _Cell(value_533)
                                return value_528(value_530, value_532, value_534)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_18726____900f33e99a, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_18726____900f33e99a), (state, capture0, capture1, capture2,))
                        value_535 = _roots.keep(value_528(value_523, value_525, value_527))
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        value_537 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_520, value_521, value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = _Cell(value_537)
                        _stmt_stack[-1].append(value_538)
                        value_539 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_518, value_519, value_538)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_540 = local_t2p_l2893_68e7608564_32
                        value_541 = _Cell(value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = _Cell("factoryRecord")
                        _stmt_stack[-1].append(value_542)
                        value_543 = _Cell("factoryRecord")
                        _stmt_stack[-1].append(value_543)
                        value_544 = _Cell(1.0)
                        _stmt_stack[-1].append(value_544)
                        value_545 = local_t2p_l2890_a92042bd63_5
                        value_546 = _Cell(value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_547)
                        value_548 = _Cell(value_547)
                        _stmt_stack[-1].append(value_548)
                        value_549 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_549)
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        def value_551(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_18959____8487f03b81(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_552 = capture0.get()
                                value_553 = _Cell(value_552)
                                value_554 = capture1.get()
                                value_555 = _Cell(value_554)
                                value_556 = capture2.get()
                                value_557 = _Cell(value_556)
                                return value_551(value_553, value_555, value_557)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_18959____8487f03b81, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_18959____8487f03b81), (state, capture0, capture1, capture2,))
                        value_558 = _roots.keep(value_551(value_546, value_548, value_550))
                        value_559 = _Cell(value_558)
                        _stmt_stack[-1].append(value_559)
                        value_560 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_543, value_544, value_559)
                        _stmt_stack[-1].append(value_560)
                        value_561 = _Cell(value_560)
                        _stmt_stack[-1].append(value_561)
                        value_562 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_541, value_542, value_561)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_563 = local_t2p_l2893_68e7608564_32
                        value_564 = _Cell(value_563)
                        _stmt_stack[-1].append(value_564)
                        value_565 = _Cell("markFactoryDirty")
                        _stmt_stack[-1].append(value_565)
                        value_566 = _Cell("markFactoryDirty")
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(1.0)
                        _stmt_stack[-1].append(value_567)
                        value_568 = local_t2p_l2890_a92042bd63_5
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_570)
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_572)
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        def value_574(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_19136____f39a34485a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_575 = capture0.get()
                                value_576 = _Cell(value_575)
                                value_577 = capture1.get()
                                value_578 = _Cell(value_577)
                                value_579 = capture2.get()
                                value_580 = _Cell(value_579)
                                return value_574(value_576, value_578, value_580)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_19136____f39a34485a, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_19136____f39a34485a), (state, capture0, capture1, capture2,))
                        value_581 = _roots.keep(value_574(value_569, value_571, value_573))
                        value_582 = _Cell(value_581)
                        _stmt_stack[-1].append(value_582)
                        value_583 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_566, value_567, value_582)
                        _stmt_stack[-1].append(value_583)
                        value_584 = _Cell(value_583)
                        _stmt_stack[-1].append(value_584)
                        value_585 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_564, value_565, value_584)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_586 = local_t2p_l2893_68e7608564_32
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = _Cell("markDirty")
                        _stmt_stack[-1].append(value_588)
                        value_589 = _Cell("markDirty")
                        _stmt_stack[-1].append(value_589)
                        value_590 = _Cell(2.0)
                        _stmt_stack[-1].append(value_590)
                        value_591 = local_t2p_l2890_a92042bd63_5
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_593)
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_595)
                        value_596 = _Cell(value_595)
                        _stmt_stack[-1].append(value_596)
                        def value_597(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_19255____003fe70526(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_598 = capture0.get()
                                value_599 = _Cell(value_598)
                                value_600 = capture1.get()
                                value_601 = _Cell(value_600)
                                value_602 = capture2.get()
                                value_603 = _Cell(value_602)
                                return value_597(value_599, value_601, value_603)
                            return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_19255____003fe70526, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_19255____003fe70526), (state, capture0, capture1, capture2,))
                        value_604 = _roots.keep(value_597(value_592, value_594, value_596))
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_589, value_590, value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = _Cell(value_606)
                        _stmt_stack[-1].append(value_607)
                        value_608 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_587, value_588, value_607)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_609 = local_t2p_l2893_68e7608564_32
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell("notifyDeclaration")
                        _stmt_stack[-1].append(value_611)
                        value_612 = _Cell("notifyDeclaration")
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell(1.0)
                        _stmt_stack[-1].append(value_613)
                        value_614 = local_t2p_l2890_a92042bd63_5
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        value_616 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_616)
                        value_617 = _Cell(value_616)
                        _stmt_stack[-1].append(value_617)
                        value_618 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_618)
                        value_619 = _Cell(value_618)
                        _stmt_stack[-1].append(value_619)
                        def value_620(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_19444____5323757a91(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_621 = capture0.get()
                                value_622 = _Cell(value_621)
                                value_623 = capture1.get()
                                value_624 = _Cell(value_623)
                                value_625 = capture2.get()
                                value_626 = _Cell(value_625)
                                return value_620(value_622, value_624, value_626)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_19444____5323757a91, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_19444____5323757a91), (state, capture0, capture1, capture2,))
                        value_627 = _roots.keep(value_620(value_615, value_617, value_619))
                        value_628 = _Cell(value_627)
                        _stmt_stack[-1].append(value_628)
                        value_629 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_612, value_613, value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_610, value_611, value_630)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_632 = local_t2p_l2893_68e7608564_32
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = _Cell("flush")
                        _stmt_stack[-1].append(value_634)
                        value_635 = _Cell("flush")
                        _stmt_stack[-1].append(value_635)
                        value_636 = _Cell(0.0)
                        _stmt_stack[-1].append(value_636)
                        value_637 = local_t2p_l2890_a92042bd63_5
                        value_638 = _Cell(value_637)
                        _stmt_stack[-1].append(value_638)
                        value_639 = local_t2p_l2888_dbea72fed7_0.get()
                        _stmt_stack[-1].append(value_639)
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        value_641 = local_t2p_l2889_9fbe72d862_1.get()
                        _stmt_stack[-1].append(value_641)
                        value_642 = _Cell(value_641)
                        _stmt_stack[-1].append(value_642)
                        def value_643(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_19517____9002791049(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_644 = capture0.get()
                                value_645 = _Cell(value_644)
                                value_646 = capture1.get()
                                value_647 = _Cell(value_646)
                                value_648 = capture2.get()
                                value_649 = _Cell(value_648)
                                return value_643(value_645, value_647, value_649)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_19517____9002791049, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_19517____9002791049), (state, capture0, capture1, capture2,))
                        value_650 = _roots.keep(value_643(value_638, value_640, value_642))
                        value_651 = _Cell(value_650)
                        _stmt_stack[-1].append(value_651)
                        value_652 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_635, value_636, value_651)
                        _stmt_stack[-1].append(value_652)
                        value_653 = _Cell(value_652)
                        _stmt_stack[-1].append(value_653)
                        value_654 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_633, value_634, value_653)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_655 = local_t2p_l2890_a92042bd63_5
                        value_656 = _Cell(value_655)
                        _stmt_stack[-1].append(value_656)
                        value_657 = local_t2p_l2892_29ce2b5977_27
                        value_658 = _Cell(value_657)
                        _stmt_stack[-1].append(value_658)
                        value_659 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_656, value_658)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_660 = local_t2p_l2892_29ce2b5977_27
                    value_661 = value_660
                _roots.operands[0].append(value_661)
                return value_661
            except (_Return, _Thrown) as _stmt_error:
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
