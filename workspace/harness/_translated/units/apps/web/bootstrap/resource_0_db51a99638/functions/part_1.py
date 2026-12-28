# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d = False
def fn_resource_0_mjs_t2p_method_802____ca0a2c561d(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3, local_t2p_l118_0f6ac37989_4, local_t2p_l119_ee62bc8e3f_5, local_t2p_l120_83e9545801_6):
    "Generated function: fn_resource_0_mjs_t2p_method_802____ca0a2c561d"
    global _linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d = True
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3, local_t2p_l118_0f6ac37989_4, local_t2p_l119_ee62bc8e3f_5, local_t2p_l120_83e9545801_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l117_eddef7ff3e_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("ctx")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l121_e79894b9e9_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l121_e79894b9e9_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "effect"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l122_6062ad4e09_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l121_e79894b9e9_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l122_6062ad4e09_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l123_b768544202_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l123_b768544202_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l123_b768544202_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l121_e79894b9e9_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l122_6062ad4e09_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("()=>{if(this.factories.has(name))throw new Error(`script-realms: provider ${JSON.stringify(name)} is already registered`);this.factories.set(name,factory);return()=>{this.factories.delete(name)}}")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l114_c1b047f1d0_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l117_eddef7ff3e_3.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l119_ee62bc8e3f_5.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l120_83e9545801_6.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            def value_45(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_848____732a58c8ed(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_46 = capture0.get()
                                    value_47 = _Cell(value_46)
                                    value_48 = capture1.get()
                                    value_49 = _storage._copy_1aae260824799b(value_48, True)
                                    value_50 = _Cell(value_49)
                                    value_51 = capture2.get()
                                    value_52 = _storage._copy_1aae260824799b(value_51, True)
                                    value_53 = _Cell(value_52)
                                    value_54 = capture3.get()
                                    value_55 = _storage._copy_1aae260824799b(value_54, True)
                                    value_56 = _Cell(value_55)
                                    return value_45(value_47, value_50, value_53, value_56)
                                return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_848____732a58c8ed, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_848____732a58c8ed), (state, capture0, capture1, capture2, capture3,))
                            value_57 = _roots.keep(value_45(value_38, value_40, value_42, value_44))
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_32, value_33, value_34, value_35, value_36, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(True)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    local_t2p_l124_90f030d837_63 = value_63
                                    _roots.scopes[-1].append(local_t2p_l124_90f030d837_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l124_90f030d837_63
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = "stringify"
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_67,))
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_66, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l125_dfc203f750_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l125_dfc203f750_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l124_90f030d837_63
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l125_dfc203f750_70
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_73, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l126_a538c967b7_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l126_a538c967b7_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l126_a538c967b7_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l124_90f030d837_63
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l125_dfc203f750_70
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                with _roots.heap.scope_context:
                                    try:
                                        value_84 = local_t2p_l119_ee62bc8e3f_5.get()
                                        value_85 = _Cell(value_84)
                                        value_86 = _Vector([value_85], 1)
                                        local_t2p_l127_ca7e0756c7_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = _roots.keep(local_t2p_l127_ca7e0756c7_86)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_79, value_81, value_83, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_93)
                            value_95 = value_94 + ")"
                            value_96 = "scriptRealms.register(" + value_95
                            value_97 = value_96
                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _roots.keep(_Vector([value_60, value_99], 2))
                            local_t2p_l128_3a025aedb1_100 = _roots.bind(_Cell(value_100))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l128_3a025aedb1_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
                _roots.operands[0].append(value_106)
                return value_106
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_107)
                return value_107
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87 = False
def fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87(state, local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87 = True
    with state._heap.frame(state, (local_t2p_l135_096085a258_0, local_t2p_l136_ae846fa7aa_1, local_t2p_l137_81d478ef98_2, local_t2p_l138_ca7e7b6362_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l138_ca7e7b6362_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e = False
def fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, local_t2p_l192_b4c235048b_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e, unit_508c2b477129, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e = True
    with state._heap.frame(state, (local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, local_t2p_l192_b4c235048b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l192_b4c235048b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l192_b4c235048b_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("factories")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l193_447a231ebb_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l193_447a231ebb_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l193_447a231ebb_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "get"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l194_cfeac37c04_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l193_447a231ebb_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l194_cfeac37c04_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l195_c327a541d6_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l195_c327a541d6_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l195_c327a541d6_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l193_447a231ebb_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l194_cfeac37c04_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l192_b4c235048b_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("name_1107")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l196_c7afb23433_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l196_c7afb23433_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_28, value_30, value_32, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l192_b4c235048b_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l189_8a5c294126_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l190_f685e4f0ec_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l191_cb775d94fb_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_508c2b477129.fn_resource_0_mjs_t2p_async_1100_1127_1134__8fcc95fe1a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        return value_55(value_57, value_59, value_61)
                    return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_async_1100_1127_1134__8fcc95fe1a, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_async_1100_1127_1134__8fcc95fe1a), (state, capture0, capture1, capture2,))
                value_62 = _roots.keep(value_55(value_50, value_52, value_54))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4 = False
def fn_resource_0_mjs_t2p_call_762____4af1b7afc4(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, local_t2p_l239_4a1fc9c484_5, local_t2p_l240_b2de68daa3_6):
    "Generated function: fn_resource_0_mjs_t2p_call_762____4af1b7afc4"
    global _linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4 = True
    with state._heap.frame(state, (local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, local_t2p_l239_4a1fc9c484_5, local_t2p_l240_b2de68daa3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l234_99f8724dff_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l236_fe30b3e5b5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l240_b2de68daa3_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l237_c486ecb3d7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l238_82cc8a8f4f_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_762____5a234e4048(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9 = False
def fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9, unit_48257737a064, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9 = True
    with state._heap.frame(state, (local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l344_14dfc5db96_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_6140")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l344_14dfc5db96_3.get()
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
                value_13 = local_t2p_l344_14dfc5db96_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l341_e05c5baa67_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l342_b343c6b969_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l343_a5205c3b57_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_async_5497_6146_6368__c8aaac277a), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a = False
def fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a(state, local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1, local_t2p_l360_0fb3d2e78f_2, local_t2p_l361_5f6d7b4964_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a = True
    with state._heap.frame(state, (local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1, local_t2p_l360_0fb3d2e78f_2, local_t2p_l361_5f6d7b4964_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l361_5f6d7b4964_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("createOptions_5504")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("signal")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l362_879b73cb89_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l362_879b73cb89_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "throwIfAborted"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l363_609a962c3d_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l363_609a962c3d_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l362_879b73cb89_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l363_609a962c3d_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l364_986e6144f4_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l364_986e6144f4_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l364_986e6144f4_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l362_879b73cb89_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l363_609a962c3d_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l365_dc11485d25_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l365_dc11485d25_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_36)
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
                value_39 = local_t2p_l361_5f6d7b4964_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l358_0a0b7adb78_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l359_4d42653e51_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l360_0fb3d2e78f_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_6062_6133__6b1996ac8e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        return value_47(value_49, value_51, value_53)
                    return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_6062_6133__6b1996ac8e, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_6062_6133__6b1996ac8e), (state, capture0, capture1, capture2,))
                value_54 = _roots.keep(value_47(value_42, value_44, value_46))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8 = False
def fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8, unit_51fda80c043a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8 = True
    with state._heap.frame(state, (local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l369_94f30f14f9_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("document_5868")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l370_2b87c65c33_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l370_2b87c65c33_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = "title"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        local_t2p_l371_6ecd3c440e_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l371_6ecd3c440e_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l369_94f30f14f9_3.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("frame_5523")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell("name")
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            local_t2p_l372_e9c71ca793_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l372_e9c71ca793_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l370_2b87c65c33_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l371_6ecd3c440e_11
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l372_e9c71ca793_19
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_22, value_24, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = local_t2p_l372_e9c71ca793_19
                        value_30 = value_29
                    value_31 = _roots.keep(value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l369_94f30f14f9_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l366_a68c10f84e_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l367_14d9630820_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l368_362cc58a57_2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        return value_40(value_42, value_44, value_46)
                    return _Function(fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a), (state, capture0, capture1, capture2,))
                value_47 = _roots.keep(value_40(value_35, value_37, value_39))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_48)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a = False
def fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a(state, local_t2p_l572_9c6a68fa26_0, local_t2p_l573_faea95a5e7_1, local_t2p_l574_0796ad2be3_2, local_t2p_l575_47f4bb310b_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a = True
    with state._heap.frame(state, (local_t2p_l572_9c6a68fa26_0, local_t2p_l573_faea95a5e7_1, local_t2p_l574_0796ad2be3_2, local_t2p_l575_47f4bb310b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l576_40d0b7954d_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l576_40d0b7954d_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "defineProperties"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l577_ad277bd12b_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l576_40d0b7954d_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l577_ad277bd12b_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l578_3cf192e1e4_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l578_3cf192e1e4_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l578_3cf192e1e4_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l576_40d0b7954d_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l577_ad277bd12b_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l575_47f4bb310b_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("window")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l575_47f4bb310b_3.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("descriptors_2747")
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_34, value_39], 2))
                            local_t2p_l579_5663c96628_40 = _roots.bind(_Cell(value_40))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l579_5663c96628_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l575_47f4bb310b_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l572_9c6a68fa26_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l573_faea95a5e7_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l574_0796ad2be3_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2444_3127__d75824453e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        return value_55(value_57, value_59, value_61)
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2444_3127__d75824453e, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2444_3127__d75824453e), (state, capture0, capture1, capture2,))
                value_62 = _roots.keep(value_55(value_50, value_52, value_54))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_2790____93dccea848 = False
def fn_resource_0_mjs_t2p_call_2790____93dccea848(state, local_t2p_l602_35ad8f350d_0, local_t2p_l603_659002e41b_1, local_t2p_l604_5c73495b6a_2, local_t2p_l605_f3210bc4db_3, local_t2p_l606_548bfca67e_4):
    "Generated function: fn_resource_0_mjs_t2p_call_2790____93dccea848"
    global _linked_fn_resource_0_mjs_t2p_call_2790____93dccea848, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_2790____93dccea848:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_2790____93dccea848 = True
    with state._heap.frame(state, (local_t2p_l602_35ad8f350d_0, local_t2p_l603_659002e41b_1, local_t2p_l604_5c73495b6a_2, local_t2p_l605_f3210bc4db_3, local_t2p_l606_548bfca67e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l602_35ad8f350d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l606_548bfca67e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l603_659002e41b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l604_5c73495b6a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l606_548bfca67e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_2790____dcbe3f22b5(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237 = False
def fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237(state, local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2, local_t2p_l635_82f0ee5a18_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237, unit_3d0c4d3b503e, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237 = True
    with state._heap.frame(state, (local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2, local_t2p_l635_82f0ee5a18_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l635_82f0ee5a18_3.get()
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
                        local_t2p_l636_6650c94c34_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l636_6650c94c34_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l636_6650c94c34_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "isExtensible"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l637_47b830c661_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l637_47b830c661_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l636_6650c94c34_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l637_47b830c661_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l638_6444e06f1d_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l638_6444e06f1d_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l638_6444e06f1d_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l636_6650c94c34_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l637_47b830c661_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l635_82f0ee5a18_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("window")
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l639_d53044111a_37 = _roots.bind(_Cell(value_37))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l639_d53044111a_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_44)
                value_46 = not (value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l635_82f0ee5a18_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l632_8be0073996_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l633_e0a42c7c9f_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l634_a026369f9e_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2646_2741__8afb5b0a66(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        return value_59(value_61, value_63, value_65)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2646_2741__8afb5b0a66, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2646_2741__8afb5b0a66), (state, capture0, capture1, capture2,))
                value_66 = _roots.keep(value_59(value_54, value_56, value_58))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9 = False
def fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9(state, local_t2p_l837_b176fe1916_0, local_t2p_l838_d87e7a1018_1, local_t2p_l839_a396722b54_2, local_t2p_l840_306f836722_3, local_t2p_l841_64d3f155f0_4, local_t2p_l842_6642327029_5, local_t2p_l843_fa5e63dcb0_6, local_t2p_l844_629c53ca5e_7):
    "Generated function: fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9"
    global _linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9 = True
    with state._heap.frame(state, (local_t2p_l837_b176fe1916_0, local_t2p_l838_d87e7a1018_1, local_t2p_l839_a396722b54_2, local_t2p_l840_306f836722_3, local_t2p_l841_64d3f155f0_4, local_t2p_l842_6642327029_5, local_t2p_l843_fa5e63dcb0_6, local_t2p_l844_629c53ca5e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l837_b176fe1916_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l838_d87e7a1018_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l839_a396722b54_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l840_306f836722_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l844_629c53ca5e_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l841_64d3f155f0_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l842_6642327029_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l844_629c53ca5e_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_3788____8b0a18f2ed(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3 = False
def fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3(state, local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1, local_t2p_l990_71e5d6f3a1_2, local_t2p_l991_c63456b38a_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3, unit_48257737a064, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3 = True
    with state._heap.frame(state, (local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1, local_t2p_l990_71e5d6f3a1_2, local_t2p_l991_c63456b38a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l991_c63456b38a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l988_22dce53925_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l989_7163d6439f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l990_71e5d6f3a1_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_async_3134_3200_3254__529849e46b), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123 = False
def fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123(state, local_t2p_l1016_c31e294762_0, local_t2p_l1017_9476119c8e_1, local_t2p_l1018_14cb2ba68c_2, local_t2p_l1019_ac9ed1027f_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123, unit_891d62c5f64a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123 = True
    with state._heap.frame(state, (local_t2p_l1016_c31e294762_0, local_t2p_l1017_9476119c8e_1, local_t2p_l1018_14cb2ba68c_2, local_t2p_l1019_ac9ed1027f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1019_ac9ed1027f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1019_ac9ed1027f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:3142:3148:parameterInput")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1019_ac9ed1027f_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1016_c31e294762_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1017_9476119c8e_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1018_14cb2ba68c_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_call_7863____8174a5ddde = False
def fn_resource_0_mjs_t2p_call_7863____8174a5ddde(state, local_t2p_l1347_9a48aa4f2f_0, local_t2p_l1348_742556e8e3_1, local_t2p_l1349_ff749b0420_2, local_t2p_l1350_ddfdc68450_3):
    "Generated function: fn_resource_0_mjs_t2p_call_7863____8174a5ddde"
    global _linked_fn_resource_0_mjs_t2p_call_7863____8174a5ddde, unit_05b0e11c6767, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7863____8174a5ddde:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7863____8174a5ddde = True
    with state._heap.frame(state, (local_t2p_l1347_9a48aa4f2f_0, local_t2p_l1348_742556e8e3_1, local_t2p_l1349_ff749b0420_2, local_t2p_l1350_ddfdc68450_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1350_ddfdc68450_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1347_9a48aa4f2f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1348_742556e8e3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1349_ff749b0420_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1350_ddfdc68450_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_7863____7fd07f1564(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_resource_0_mjs_t2p_fn_17019____1379c08c2c = False
def fn_resource_0_mjs_t2p_fn_17019____1379c08c2c(state, local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_17019____1379c08c2c"
    global _linked_fn_resource_0_mjs_t2p_fn_17019____1379c08c2c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_17019____1379c08c2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_17019____1379c08c2c = True
    with state._heap.frame(state, (local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2277_ea4ee45495_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2278_1ac2de322d_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2279_cf686790b4_10 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_12 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l2278_1ac2de322d_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l2279_cf686790b4_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l2280_3e4f9a1b51_17 = _roots.bind(_Cell(value_13.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l2278_1ac2de322d_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2281_1e151c0f9a_26 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2282_669bd9c4bd_27 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_29 = local_t2p_l2280_3e4f9a1b51_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_1aae260824799b", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                    value_30 = local_t2p_l2279_cf686790b4_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l2283_2dbf54724d_31 = value_31
                _roots.scopes[-1].append(local_t2p_l2283_2dbf54724d_31)
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2278_1ac2de322d_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = local_t2p_l2283_2dbf54724d_31
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("spec")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = 0.0
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_42,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_41, value_46)
                        value_48 = not (value_47)
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l2284_7efd6eda57_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l2284_7efd6eda57_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l2284_7efd6eda57_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_53)
                    if value_54:
                        value_56 = local_t2p_l2283_2dbf54724d_31
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("parent")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l2273_27c24d3fb4_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_60, value_64)
                        value_66 = value_65
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_55 = value_67
                    else:
                        value_68 = local_t2p_l2284_7efd6eda57_50
                        value_55 = value_68
                    value_69 = _roots.keep(value_55)
                raise _Return(value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_18120____8761026c47 = False
def fn_resource_0_mjs_t2p_call_18120____8761026c47(state, local_t2p_l2563_945700f8cb_0, local_t2p_l2564_b16b5e73f4_1, local_t2p_l2565_90f0dea003_2, local_t2p_l2566_a0bd36453a_3, local_t2p_l2567_2b1d7feea3_4):
    "Generated function: fn_resource_0_mjs_t2p_call_18120____8761026c47"
    global _linked_fn_resource_0_mjs_t2p_call_18120____8761026c47, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_18120____8761026c47:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_18120____8761026c47 = True
    with state._heap.frame(state, (local_t2p_l2563_945700f8cb_0, local_t2p_l2564_b16b5e73f4_1, local_t2p_l2565_90f0dea003_2, local_t2p_l2566_a0bd36453a_3, local_t2p_l2567_2b1d7feea3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2563_945700f8cb_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2564_b16b5e73f4_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2565_90f0dea003_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2566_a0bd36453a_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2567_2b1d7feea3_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_508c2b477129.fn_resource_0_mjs_t2p_method_18120____2faec12b1d(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_19022____c2ca3725e0 = False
def fn_resource_0_mjs_t2p_call_19022____c2ca3725e0(state, local_t2p_l2770_a2500dc49a_0, local_t2p_l2771_750fd8f00f_1, local_t2p_l2772_2f3dbbb2c9_2, local_t2p_l2773_6a20345c5f_3, local_t2p_l2774_9c6f0d3278_4):
    "Generated function: fn_resource_0_mjs_t2p_call_19022____c2ca3725e0"
    global _linked_fn_resource_0_mjs_t2p_call_19022____c2ca3725e0, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_19022____c2ca3725e0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_19022____c2ca3725e0 = True
    with state._heap.frame(state, (local_t2p_l2770_a2500dc49a_0, local_t2p_l2771_750fd8f00f_1, local_t2p_l2772_2f3dbbb2c9_2, local_t2p_l2773_6a20345c5f_3, local_t2p_l2774_9c6f0d3278_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2770_a2500dc49a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2771_750fd8f00f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2772_2f3dbbb2c9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2773_6a20345c5f_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2774_9c6f0d3278_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_508c2b477129.fn_resource_0_mjs_t2p_method_19022____c3c7e0b717(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4 = False
def fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4(state, local_t2p_l2853_07ca7b0b3b_0, local_t2p_l2854_057b14c808_1, local_t2p_l2855_6f52219a3d_2, local_t2p_l2856_5d0ed34e59_3, local_t2p_l2857_f78e45654b_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4"
    global _linked_fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4 = True
    with state._heap.frame(state, (local_t2p_l2853_07ca7b0b3b_0, local_t2p_l2854_057b14c808_1, local_t2p_l2855_6f52219a3d_2, local_t2p_l2856_5d0ed34e59_3, local_t2p_l2857_f78e45654b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2854_057b14c808_1.get()
                        local_t2p_l2858_a5ea0523f1_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2858_a5ea0523f1_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2858_a5ea0523f1_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "flush"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2859_3c82ec4b61_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2859_3c82ec4b61_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2858_a5ea0523f1_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2859_3c82ec4b61_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2860_cccc1bde53_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2860_cccc1bde53_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2860_cccc1bde53_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2858_a5ea0523f1_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2859_3c82ec4b61_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l2861_b70f6fbd49_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l2861_b70f6fbd49_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_25424____826c5ccedf = False
def fn_resource_0_mjs_t2p_call_25424____826c5ccedf(state, local_t2p_l3072_0e774b8190_0, local_t2p_l3073_c6859974d5_1, local_t2p_l3074_088d5522ce_2, local_t2p_l3075_6087d86eba_3, local_t2p_l3076_2d7ffab9e3_4, local_t2p_l3077_38f4d7bd52_5, local_t2p_l3078_560962236a_6):
    "Generated function: fn_resource_0_mjs_t2p_call_25424____826c5ccedf"
    global _linked_fn_resource_0_mjs_t2p_call_25424____826c5ccedf, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_25424____826c5ccedf:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_25424____826c5ccedf = True
    with state._heap.frame(state, (local_t2p_l3072_0e774b8190_0, local_t2p_l3073_c6859974d5_1, local_t2p_l3074_088d5522ce_2, local_t2p_l3075_6087d86eba_3, local_t2p_l3076_2d7ffab9e3_4, local_t2p_l3077_38f4d7bd52_5, local_t2p_l3078_560962236a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3072_0e774b8190_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3073_c6859974d5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3074_088d5522ce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3078_560962236a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3075_6087d86eba_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3076_2d7ffab9e3_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3077_38f4d7bd52_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3078_560962236a_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3078_560962236a_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_25424____91e3423898(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31)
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

_linked_fn_resource_0_mjs_t2p_call_26141____d26e44607b = False
def fn_resource_0_mjs_t2p_call_26141____d26e44607b(state, local_t2p_l3136_f0667162d2_0, local_t2p_l3137_373920fb86_1, local_t2p_l3138_40c572acc3_2, local_t2p_l3139_1c128a7f5b_3, local_t2p_l3140_e1b1d42ad3_4, local_t2p_l3141_d6bdd36336_5, local_t2p_l3142_26e6b42e41_6):
    "Generated function: fn_resource_0_mjs_t2p_call_26141____d26e44607b"
    global _linked_fn_resource_0_mjs_t2p_call_26141____d26e44607b, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_26141____d26e44607b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_26141____d26e44607b = True
    with state._heap.frame(state, (local_t2p_l3136_f0667162d2_0, local_t2p_l3137_373920fb86_1, local_t2p_l3138_40c572acc3_2, local_t2p_l3139_1c128a7f5b_3, local_t2p_l3140_e1b1d42ad3_4, local_t2p_l3141_d6bdd36336_5, local_t2p_l3142_26e6b42e41_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3136_f0667162d2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3137_373920fb86_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3138_40c572acc3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3142_26e6b42e41_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3139_1c128a7f5b_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3140_e1b1d42ad3_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3141_d6bdd36336_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_26141____0445067e44(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_26473____6cb1128899 = False
def fn_resource_0_mjs_t2p_call_26473____6cb1128899(state, local_t2p_l3179_b8e978b532_0, local_t2p_l3180_387094f3e4_1, local_t2p_l3181_7b1289f2a0_2, local_t2p_l3182_aa5aa39658_3, local_t2p_l3183_acf21de5dd_4, local_t2p_l3184_c8889b45c8_5):
    "Generated function: fn_resource_0_mjs_t2p_call_26473____6cb1128899"
    global _linked_fn_resource_0_mjs_t2p_call_26473____6cb1128899, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_26473____6cb1128899:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_26473____6cb1128899 = True
    with state._heap.frame(state, (local_t2p_l3179_b8e978b532_0, local_t2p_l3180_387094f3e4_1, local_t2p_l3181_7b1289f2a0_2, local_t2p_l3182_aa5aa39658_3, local_t2p_l3183_acf21de5dd_4, local_t2p_l3184_c8889b45c8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3179_b8e978b532_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3180_387094f3e4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3184_c8889b45c8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3181_7b1289f2a0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3182_aa5aa39658_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3183_acf21de5dd_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3184_c8889b45c8_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_26473____7794b978b3(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_fn_26905____b16a3e2df8 = False
def fn_resource_0_mjs_t2p_fn_26905____b16a3e2df8(state, local_t2p_l3199_0194c6e4d2_0, local_t2p_l3200_6ee2bbf2f7_1, local_t2p_l3201_5907389f62_2):
    "Generated function: fn_resource_0_mjs_t2p_fn_26905____b16a3e2df8"
    global _linked_fn_resource_0_mjs_t2p_fn_26905____b16a3e2df8, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_26905____b16a3e2df8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_26905____b16a3e2df8 = True
    with state._heap.frame(state, (local_t2p_l3199_0194c6e4d2_0, local_t2p_l3200_6ee2bbf2f7_1, local_t2p_l3201_5907389f62_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = 0.0
                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_4,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

def fn_resource_0_mjs_t2p_fn_28213____302b825360(state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1, local_t2p_l3316_a145409be9_2, local_t2p_l3317_e2ce9b9b63_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_28213____302b825360"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l3317_e2ce9b9b63_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1, local_t2p_l3316_a145409be9_2, local_t2p_l3317_e2ce9b9b63_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_fn_28313____0e60c70701 = False
def fn_resource_0_mjs_t2p_fn_28313____0e60c70701(state, local_t2p_l3363_e13e180e3d_0, local_t2p_l3364_5f23bf9acb_1, local_t2p_l3365_7063b1b2c3_2, local_t2p_l3366_581440afe5_3, local_t2p_l3367_be212fd8c5_4, local_t2p_l3368_dc984f49db_5, local_t2p_l3369_acfb73e2cc_6, local_t2p_l3370_96cb4c03b2_7, local_t2p_l3371_166bbca1dc_8, local_t2p_l3372_531656af22_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_28313____0e60c70701"
    global _linked_fn_resource_0_mjs_t2p_fn_28313____0e60c70701, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_891d62c5f64a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_28313____0e60c70701:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_28313____0e60c70701 = True
    with state._heap.frame(state, (local_t2p_l3363_e13e180e3d_0, local_t2p_l3364_5f23bf9acb_1, local_t2p_l3365_7063b1b2c3_2, local_t2p_l3366_581440afe5_3, local_t2p_l3367_be212fd8c5_4, local_t2p_l3368_dc984f49db_5, local_t2p_l3369_acfb73e2cc_6, local_t2p_l3370_96cb4c03b2_7, local_t2p_l3371_166bbca1dc_8, local_t2p_l3372_531656af22_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3372_531656af22_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3373_b24b03fb94_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3373_b24b03fb94_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3373_b24b03fb94_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("scope")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3374_81d8bdd079_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3374_81d8bdd079_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3373_b24b03fb94_13
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("children")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l3375_6890180c13_23 = value_23
                _roots.scopes[-1].append(local_t2p_l3375_6890180c13_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("host")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l3376_4739abbcce_27 = value_27
                _roots.scopes[-1].append(local_t2p_l3376_4739abbcce_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("adapter")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l3377_341d354dee_31 = value_31
                _roots.scopes[-1].append(local_t2p_l3377_341d354dee_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = _Cell("binding")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l3378_58aed99cc7_35 = value_35
                _roots.scopes[-1].append(local_t2p_l3378_58aed99cc7_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l3376_4739abbcce_27
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3365_7063b1b2c3_2.get()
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
                    try:
                        value_45 = _Vector([], 0)
                        local_t2p_l3379_48cb190f7e_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l3379_48cb190f7e_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("useHost")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_42, value_44, value_49, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l3367_be212fd8c5_4.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l3376_4739abbcce_27
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell("scopeRevision")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_64, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _roots.keep(_Vector([value_67], 1))
                        local_t2p_l3380_1cb33f4ac3_68 = _roots.bind(_Cell(value_68))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l3380_1cb33f4ac3_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("observableHook")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_58, value_60, value_72, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_79 = _Cell("")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(1.0)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("value=>value")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(True)
                        _stmt_stack[-1].append(value_83)
                        def value_84():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_28410____0fb7af5087(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_84()
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_28410____0fb7af5087, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_28410____0fb7af5087), (state, ))
                        value_85 = _roots.keep(value_84())
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_79, value_80, value_81, value_82, value_83, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _roots.keep(_Vector([value_88], 1))
                        local_t2p_l3381_f96a8287c5_89 = _roots.bind(_Cell(value_89))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = _roots.keep(local_t2p_l3381_f96a8287c5_89)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("observableHook(...)")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(True)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_76, value_78, value_93, value_94, value_95)
                _stmt_stack[-1].append(value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l3377_341d354dee_31
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l3376_4739abbcce_27
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                        _stmt_stack[-1].append(value_101)
                        local_t2p_l3382_7dea389c6c_101 = value_101
                        _roots.scopes[-1].append(local_t2p_l3382_7dea389c6c_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l3382_7dea389c6c_101
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = "scope"
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_104, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l3383_f5da89935e_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l3383_f5da89935e_108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l3382_7dea389c6c_101
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l3383_f5da89935e_108
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_111, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l3384_6e52bfec22_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l3384_6e52bfec22_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_116 = local_t2p_l3384_6e52bfec22_114
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = local_t2p_l3382_7dea389c6c_101
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = local_t2p_l3383_f5da89935e_108
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    with _roots.heap.scope_context:
                        try:
                            value_122 = local_t2p_l3374_81d8bdd079_18
                            value_123 = _Cell(value_122)
                            value_124 = _Vector([value_123], 1)
                            local_t2p_l3385_0b80a254b6_124 = _roots.bind(_Cell(value_124))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = _roots.keep(local_t2p_l3385_0b80a254b6_124)
                        value_127 = value_126
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_117, value_119, value_121, value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = value_129
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l3377_341d354dee_31
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                with _roots.heap.scope_context:
                    try:
                        value_137 = 0.0
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_137,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_136, value_141)
                value_143 = value_142
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_143,))
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_145)
                if value_146:
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l3364_5f23bf9acb_1.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_151 = local_t2p_l3374_81d8bdd079_18
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_152)
                                value_154 = value_153 + "' rendered without an installed adapter"
                                value_155 = "scope '" + value_154
                                value_156 = value_155
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_156,))
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _roots.keep(_Vector([value_158], 1))
                                local_t2p_l3386_3f66ed46ab_159 = _roots.bind(_Cell(value_159))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l3386_3f66ed46ab_159)
                            value_162 = value_161
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_150, value_163)
                        _stmt_stack[-1].append(value_164)
                        raise _Thrown("_exception_1aae260824799b", value_164, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_165 = local_t2p_l3378_58aed99cc7_35
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l3367_be212fd8c5_4.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168)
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
                        value_173 = local_t2p_l3377_341d354dee_31
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("current")
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_176, value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _roots.keep(_Vector([value_179], 1))
                        local_t2p_l3387_ae16cd964f_180 = _roots.bind(_Cell(value_180))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_182 = _roots.keep(local_t2p_l3387_ae16cd964f_180)
                    value_183 = value_182
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("observableHook")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(True)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_170, value_172, value_184, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_191 = _Cell("")
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(1.0)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell("value=>value")
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(False)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(True)
                        _stmt_stack[-1].append(value_195)
                        def value_196():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_28608____51c693cf33(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_196()
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_28608____51c693cf33, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_28608____51c693cf33), (state, ))
                        value_197 = _roots.keep(value_196())
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_191, value_192, value_193, value_194, value_195, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _roots.keep(_Vector([value_200], 1))
                        local_t2p_l3388_65cb7297a8_201 = _roots.bind(_Cell(value_201))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_203 = _roots.keep(local_t2p_l3388_65cb7297a8_201)
                    value_204 = value_203
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell("observableHook(...)")
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(True)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_188, value_190, value_205, value_206, value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_166, value_209)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_211 = 0.0
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_211,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_213 = local_t2p_l3363_e13e180e3d_0.get()
                    _stmt_stack[-1].append(value_213)
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = _Cell(value_215)
                    _stmt_stack[-1].append(value_216)
                    value_217 = _Cell("jsx")
                    _stmt_stack[-1].append(value_217)
                    value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_216, value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = value_218
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_223 = local_t2p_l3366_581440afe5_3.get()
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell("Provider")
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_226, value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_230 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_230)
                                local_t2p_l3389_fb5bc52b41_230 = value_230
                                _roots.scopes[-1].append(local_t2p_l3389_fb5bc52b41_230)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_232 = local_t2p_l3389_fb5bc52b41_230
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell("value")
                                _stmt_stack[-1].append(value_234)
                                value_235 = local_t2p_l3378_58aed99cc7_35
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_233, value_234, value_238)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_240 = local_t2p_l3389_fb5bc52b41_230
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell("children")
                                _stmt_stack[-1].append(value_242)
                                value_243 = local_t2p_l3375_6890180c13_23
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_241, value_242, value_244)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_246 = local_t2p_l3389_fb5bc52b41_230
                            value_247 = value_246
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _roots.keep(_Vector([value_229, value_248], 2))
                        local_t2p_l3390_22cc3b2b6c_249 = _roots.bind(_Cell(value_249))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_251 = _roots.keep(local_t2p_l3390_22cc3b2b6c_249)
                    value_252 = value_251
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell("")
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(False)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_220, value_222, value_253, value_254, value_255)
                _stmt_stack[-1].append(value_256)
                raise _Return(value_256)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_257)
                raise _Return(value_257)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_30821____656e924cc5 = False
def fn_resource_0_mjs_t2p_call_30821____656e924cc5(state, local_t2p_l3689_84e1075ce4_0, local_t2p_l3690_f85fe5c0f9_1, local_t2p_l3691_9acec7227e_2, local_t2p_l3692_0d13699563_3, local_t2p_l3693_7a49d0b60d_4, local_t2p_l3694_e27f55dbb3_5, local_t2p_l3695_f68f722cfb_6, local_t2p_l3696_7c69511e53_7):
    "Generated function: fn_resource_0_mjs_t2p_call_30821____656e924cc5"
    global _linked_fn_resource_0_mjs_t2p_call_30821____656e924cc5, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_30821____656e924cc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_30821____656e924cc5 = True
    with state._heap.frame(state, (local_t2p_l3689_84e1075ce4_0, local_t2p_l3690_f85fe5c0f9_1, local_t2p_l3691_9acec7227e_2, local_t2p_l3692_0d13699563_3, local_t2p_l3693_7a49d0b60d_4, local_t2p_l3694_e27f55dbb3_5, local_t2p_l3695_f68f722cfb_6, local_t2p_l3696_7c69511e53_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3689_84e1075ce4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3690_f85fe5c0f9_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3691_9acec7227e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3692_0d13699563_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3696_7c69511e53_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3693_7a49d0b60d_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3694_e27f55dbb3_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3695_f68f722cfb_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3696_7c69511e53_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3696_7c69511e53_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3696_7c69511e53_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(2.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_30821____b2db67706e(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29, value_34, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_34422____7905abf92a = False
def fn_resource_0_mjs_t2p_fn_34422____7905abf92a(state, local_t2p_l3876_9e67303504_0, local_t2p_l3877_898598f1f3_1, local_t2p_l3878_0b55a940d4_2, local_t2p_l3879_8f0a91fd1c_3, local_t2p_l3880_8562d86ede_4, local_t2p_l3881_7c32a11c9d_5, local_t2p_l3882_dec969d01c_6, local_t2p_l3883_43b2620de2_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_34422____7905abf92a"
    global _linked_fn_resource_0_mjs_t2p_fn_34422____7905abf92a, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_34422____7905abf92a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_34422____7905abf92a = True
    with state._heap.frame(state, (local_t2p_l3876_9e67303504_0, local_t2p_l3877_898598f1f3_1, local_t2p_l3878_0b55a940d4_2, local_t2p_l3879_8f0a91fd1c_3, local_t2p_l3880_8562d86ede_4, local_t2p_l3881_7c32a11c9d_5, local_t2p_l3882_dec969d01c_6, local_t2p_l3883_43b2620de2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("hooks")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3884_1986341455_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3884_1986341455_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l3885_435185c1ee_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3885_435185c1ee_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = local_t2p_l3885_435185c1ee_15
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_21 = _Cell("Object")
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(True)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l3886_9218b70aac_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l3886_9218b70aac_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l3886_9218b70aac_23
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = "entries"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l3887_4b392d64ea_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l3887_4b392d64ea_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l3886_9218b70aac_23
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l3887_4b392d64ea_30
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l3888_ae2169f0e5_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l3888_ae2169f0e5_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = local_t2p_l3888_ae2169f0e5_36
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l3886_9218b70aac_23
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l3887_4b392d64ea_30
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = local_t2p_l3881_7c32a11c9d_5.get()
                                    value_45 = _Cell(value_44)
                                    value_46 = _Vector([value_45], 1)
                                    local_t2p_l3889_38ccbe6bec_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = _roots.keep(local_t2p_l3889_38ccbe6bec_46)
                                value_49 = value_48
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_39, value_41, value_43, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l3890_94597f3538_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l3890_94597f3538_54.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(0.0)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_57, value_58)
                        local_t2p_l3891_914c2b2885_59 = value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_61 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_63 = local_t2p_l3891_914c2b2885_59
                                            value_64 = value_63 >= 0.0
                                            value_65 = value_64
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_65:
                                            break
                                        try:
                                            def value_66():
                                                nonlocal local_t2p_l3891_914c2b2885_59
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_67 = local_t2p_l3890_94597f3538_54.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l3891_914c2b2885_59
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_68, value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        local_t2p_l3892_bc6cbd8cb9_73 = _roots.bind(_Cell(value_73))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l3893_99b7d79967_74 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_76 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_78 = local_t2p_l3892_bc6cbd8cb9_73.get()
                                                                            _stmt_stack[-1].append(value_78)
                                                                            value_79 = _Cell(value_78)
                                                                            _stmt_stack[-1].append(value_79)
                                                                            value_80 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_80)
                                                                            value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_79, value_80)
                                                                            _stmt_stack[-1].append(value_81)
                                                                            value_82 = _Cell(value_81)
                                                                            _stmt_stack[-1].append(value_82)
                                                                            value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_82)
                                                                            local_t2p_l3893_99b7d79967_74.value = value_83
                                                                    except _Thrown as value_77:
                                                                        if value_77.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l3894_183c09a86e_83 = _roots.bind(_Cell(value_77.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_85 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_87():
                                                                                                nonlocal local_t2p_l3891_914c2b2885_59
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_88 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_90 = local_t2p_l3892_bc6cbd8cb9_73.get()
                                                                                                                _stmt_stack[-1].append(value_90)
                                                                                                                value_91 = _Cell(value_90)
                                                                                                                _stmt_stack[-1].append(value_91)
                                                                                                                value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_91)
                                                                                                        except _Thrown as value_89:
                                                                                                            if value_89.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l3895_e0df159cc8_92 = _roots.bind(_Cell(value_89.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_89:
                                                                                                        value_88 = value_89
                                                                                                    if not isinstance(value_88, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_88):
                                                                                                                pass
                                                                                                        except BaseException as value_89:
                                                                                                            value_88 = value_89
                                                                                                    if value_88 is not None:
                                                                                                        raise value_88
                                                                                            value_87()
                                                                                        except _Thrown as value_86:
                                                                                            if value_86.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l3896_ec5103c7eb_93 = _roots.bind(_Cell(value_86.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_86:
                                                                                        value_85 = value_86
                                                                                    if not isinstance(value_85, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_85):
                                                                                                pass
                                                                                        except BaseException as value_86:
                                                                                            value_85 = value_86
                                                                                    if value_85 is not None:
                                                                                        raise value_85
                                                                                with _roots.heap.statement_context:
                                                                                    value_95 = local_t2p_l3894_183c09a86e_83.get()
                                                                                    _stmt_stack[-1].append(value_95)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_95, True)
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
                                                            value_96 = local_t2p_l3893_99b7d79967_74.get()
                                                            value_97 = _roots.keep(value_96)
                                                        local_t2p_l3897_bbf548d1f6_97 = value_97
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l3898_dcfdfad600_98 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_100 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_102 = local_t2p_l3892_bc6cbd8cb9_73.get()
                                                                            _stmt_stack[-1].append(value_102)
                                                                            value_103 = _Cell(value_102)
                                                                            _stmt_stack[-1].append(value_103)
                                                                            value_104 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_103, value_104)
                                                                            _stmt_stack[-1].append(value_105)
                                                                            local_t2p_l3898_dcfdfad600_98.value = value_105
                                                                    except _Thrown as value_101:
                                                                        if value_101.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l3899_0f9c71178a_105 = _roots.bind(_Cell(value_101.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_107 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_109():
                                                                                                nonlocal local_t2p_l3891_914c2b2885_59, local_t2p_l3897_bbf548d1f6_97
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_110 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_112 = local_t2p_l3892_bc6cbd8cb9_73.get()
                                                                                                                _stmt_stack[-1].append(value_112)
                                                                                                                value_113 = _Cell(value_112)
                                                                                                                _stmt_stack[-1].append(value_113)
                                                                                                                value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_113)
                                                                                                        except _Thrown as value_111:
                                                                                                            if value_111.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l3900_dcea64ea88_114 = _roots.bind(_Cell(value_111.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_111:
                                                                                                        value_110 = value_111
                                                                                                    if not isinstance(value_110, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_110):
                                                                                                                pass
                                                                                                        except BaseException as value_111:
                                                                                                            value_110 = value_111
                                                                                                    if value_110 is not None:
                                                                                                        raise value_110
                                                                                            value_109()
                                                                                        except _Thrown as value_108:
                                                                                            if value_108.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l3901_9c516daf3a_115 = _roots.bind(_Cell(value_108.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_108:
                                                                                        value_107 = value_108
                                                                                    if not isinstance(value_107, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_107):
                                                                                                pass
                                                                                        except BaseException as value_108:
                                                                                            value_107 = value_108
                                                                                    if value_107 is not None:
                                                                                        raise value_107
                                                                                with _roots.heap.statement_context:
                                                                                    value_117 = local_t2p_l3899_0f9c71178a_105.get()
                                                                                    _stmt_stack[-1].append(value_117)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_117, True)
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
                                                            value_118 = local_t2p_l3898_dcfdfad600_98.get()
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = value_118
                                                        local_t2p_l3902_759ce84f36_119 = value_119
                                                        _roots.scopes[-1].append(local_t2p_l3902_759ce84f36_119)
                                                    with _roots.heap.statement_context:
                                                        value_121 = local_t2p_l3892_bc6cbd8cb9_73.get()
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_122, value_123)
                                                    with _roots.heap.statement_context:
                                                        value_125 = _Cell("hookName")
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(False)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_125, value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        local_t2p_l3903_70d35cc4c7_127 = value_127
                                                        _roots.scopes[-1].append(local_t2p_l3903_70d35cc4c7_127)
                                                    with _roots.heap.statement_context:
                                                        value_129 = local_t2p_l3903_70d35cc4c7_127
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_131 = 0.0
                                                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_131,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_133 = local_t2p_l3876_9e67303504_0.get()
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = _Cell(value_133)
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                                                            _stmt_stack[-1].append(value_135)
                                                            value_136 = _Cell(value_135)
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = _Cell("standardHookPropName")
                                                            _stmt_stack[-1].append(value_137)
                                                            value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_136, value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = value_138
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_143 = local_t2p_l3897_bbf548d1f6_97
                                                                value_144 = value_143
                                                                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_144,))
                                                                value_146 = _Cell(value_145)
                                                                value_147 = _Vector([value_146], 1)
                                                                local_t2p_l3904_b9f590ac35_147 = _roots.bind(_Cell(value_147))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_149 = _roots.keep(local_t2p_l3904_b9f590ac35_147)
                                                            value_150 = value_149
                                                        value_151 = _Cell(value_150)
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell("")
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell(False)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_140, value_142, value_151, value_152, value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = _Cell(value_154)
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_130, value_155)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_157 = local_t2p_l3884_1986341455_11.get()
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                local_t2p_l3905_2e8af64e2f_159 = value_159
                                                                _roots.scopes[-1].append(local_t2p_l3905_2e8af64e2f_159)
                                                            with _roots.heap.statement_context:
                                                                value_161 = local_t2p_l3903_70d35cc4c7_127
                                                                value_162 = _Cell(value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                                                _stmt_stack[-1].append(value_163)
                                                                local_t2p_l3906_1172a91ae2_163 = value_163
                                                                _roots.scopes[-1].append(local_t2p_l3906_1172a91ae2_163)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_165 = local_t2p_l3902_759ce84f36_119
                                                                    value_166 = _Cell(value_165)
                                                                    _stmt_stack[-1].append(value_166)
                                                                    value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_167)
                                                                    value_168 = _Cell(value_167)
                                                                    _stmt_stack[-1].append(value_168)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_169 = local_t2p_l3882_dec969d01c_6.get()
                                                                            value_170 = _Cell(value_169)
                                                                            value_171 = local_t2p_l3883_43b2620de2_7.get()
                                                                            value_172 = _Cell(value_171)
                                                                            value_173 = _Vector([value_170, value_172], 2)
                                                                            local_t2p_l3907_0850f2baa0_173 = _roots.bind(_Cell(value_173))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_175 = _roots.keep(local_t2p_l3907_0850f2baa0_173)
                                                                        value_176 = value_175
                                                                    value_177 = _Cell(value_176)
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = _Cell("factory")
                                                                    _stmt_stack[-1].append(value_178)
                                                                    value_179 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_166, value_168, value_177, value_178, value_179)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    local_t2p_l3908_6be419af5f_180 = value_180
                                                                    _roots.scopes[-1].append(local_t2p_l3908_6be419af5f_180)
                                                                with _roots.heap.statement_context:
                                                                    value_182 = local_t2p_l3905_2e8af64e2f_159
                                                                    value_183 = _Cell(value_182)
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = local_t2p_l3906_1172a91ae2_163
                                                                    value_185 = _Cell(value_184)
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = local_t2p_l3908_6be419af5f_180
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_183, value_185, value_187, value_188)
                                                                value_190 = local_t2p_l3908_6be419af5f_180
                                                                value_191 = value_190
                                                            value_192 = _roots.keep(value_191)
                                            value_66()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_193():
                                                nonlocal local_t2p_l3891_914c2b2885_59
                                                _stmt_stack.append([])
                                                try:
                                                    value_194 = local_t2p_l3890_94597f3538_54.get()
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = local_t2p_l3891_914c2b2885_59
                                                    value_197 = value_196 + 1.0
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_195, value_198)
                                                    local_t2p_l3891_914c2b2885_59 = value_199
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_193()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_62:
                                if value_62.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3909_e2848e50b3_199 = _roots.bind(_Cell(value_62.value))
                                        with _roots.heap.statement_context:
                                            value_201 = None
                                            try:
                                                try:
                                                    def value_203():
                                                        nonlocal local_t2p_l3891_914c2b2885_59
                                                        with _roots.heap.statement_context:
                                                            value_204 = local_t2p_l3890_94597f3538_54.get()
                                                            _stmt_stack[-1].append(value_204)
                                                            value_205 = _Cell(value_204)
                                                            _stmt_stack[-1].append(value_205)
                                                            value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_205)
                                                    value_203()
                                                except _Thrown as value_202:
                                                    if value_202.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3910_2e4c3c1aa8_206 = _roots.bind(_Cell(value_202.value))
                                                    else:
                                                        raise
                                            except BaseException as value_202:
                                                value_201 = value_202
                                            if not isinstance(value_201, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_201):
                                                        pass
                                                except BaseException as value_202:
                                                    value_201 = value_202
                                            if value_201 is not None:
                                                raise value_201
                                        _stmt_stack.append([])
                                        try:
                                            value_208 = local_t2p_l3909_e2848e50b3_199.get()
                                            _stmt_stack[-1].append(value_208)
                                            raise _Thrown("_exception_1aae260824799b", value_208, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_62:
                            value_61 = value_62
                        if not isinstance(value_61, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_61):
                                    _stmt_stack.append([])
                                    try:
                                        value_209 = local_t2p_l3890_94597f3538_54.get()
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell(value_209)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_210)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_62:
                                value_61 = value_62
                        if value_61 is not None:
                            raise value_61
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l3884_1986341455_11.get()
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                _stmt_stack[-1].append(value_214)
                raise _Return(value_214)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_215)
                raise _Return(value_215)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_36206____c2b5474241 = False
def fn_resource_0_mjs_t2p_call_36206____c2b5474241(state, local_t2p_l4137_ad8cb80933_0, local_t2p_l4138_803ad005a5_1, local_t2p_l4139_2f7d79d12c_2, local_t2p_l4140_381be2339f_3, local_t2p_l4141_0e4760964c_4, local_t2p_l4142_3cbdb2ed28_5, local_t2p_l4143_43b65b1995_6, local_t2p_l4144_a925c78a45_7):
    "Generated function: fn_resource_0_mjs_t2p_call_36206____c2b5474241"
    global _linked_fn_resource_0_mjs_t2p_call_36206____c2b5474241, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_36206____c2b5474241:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_36206____c2b5474241 = True
    with state._heap.frame(state, (local_t2p_l4137_ad8cb80933_0, local_t2p_l4138_803ad005a5_1, local_t2p_l4139_2f7d79d12c_2, local_t2p_l4140_381be2339f_3, local_t2p_l4141_0e4760964c_4, local_t2p_l4142_3cbdb2ed28_5, local_t2p_l4143_43b65b1995_6, local_t2p_l4144_a925c78a45_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4137_ad8cb80933_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4138_803ad005a5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4139_2f7d79d12c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4140_381be2339f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4144_a925c78a45_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4141_0e4760964c_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4142_3cbdb2ed28_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4143_43b65b1995_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4144_a925c78a45_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_36206____9240ef612b(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_36667____72be6e490d = False
def fn_resource_0_mjs_t2p_call_36667____72be6e490d(state, local_t2p_l4189_d29c797048_0, local_t2p_l4190_c6f3de03d6_1, local_t2p_l4191_8fe4024c4d_2, local_t2p_l4192_b60664d868_3, local_t2p_l4193_3af312b69d_4, local_t2p_l4194_6e6c684be9_5):
    "Generated function: fn_resource_0_mjs_t2p_call_36667____72be6e490d"
    global _linked_fn_resource_0_mjs_t2p_call_36667____72be6e490d, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_36667____72be6e490d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_36667____72be6e490d = True
    with state._heap.frame(state, (local_t2p_l4189_d29c797048_0, local_t2p_l4190_c6f3de03d6_1, local_t2p_l4191_8fe4024c4d_2, local_t2p_l4192_b60664d868_3, local_t2p_l4193_3af312b69d_4, local_t2p_l4194_6e6c684be9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4189_d29c797048_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4190_c6f3de03d6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4194_6e6c684be9_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4191_8fe4024c4d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4192_b60664d868_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4193_3af312b69d_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4194_6e6c684be9_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_fn_42691____4404f4447e = False
def fn_resource_0_mjs_t2p_fn_42691____4404f4447e(state, local_t2p_l4608_a934ad9554_0, local_t2p_l4609_b3f8ebca38_1, local_t2p_l4610_3d3381b811_2, local_t2p_l4611_036d9dce60_3, local_t2p_l4612_d9919790f0_4, local_t2p_l4613_84994d9651_5, local_t2p_l4614_7c32e4cda6_6, local_t2p_l4615_6a4951bd6d_7, local_t2p_l4616_e4a51e279d_8, local_t2p_l4617_cb2ec1ab44_9, local_t2p_l4618_0a6ab0e3f9_10, local_t2p_l4619_8bab494d31_11, local_t2p_l4620_aa81388377_12, local_t2p_l4621_635244bf76_13, local_t2p_l4622_9ebf54d5a0_14, local_t2p_l4623_f46311b6fe_15):
    "Generated function: fn_resource_0_mjs_t2p_fn_42691____4404f4447e"
    global _linked_fn_resource_0_mjs_t2p_fn_42691____4404f4447e, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_42691____4404f4447e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_42691____4404f4447e = True
    with state._heap.frame(state, (local_t2p_l4608_a934ad9554_0, local_t2p_l4609_b3f8ebca38_1, local_t2p_l4610_3d3381b811_2, local_t2p_l4611_036d9dce60_3, local_t2p_l4612_d9919790f0_4, local_t2p_l4613_84994d9651_5, local_t2p_l4614_7c32e4cda6_6, local_t2p_l4615_6a4951bd6d_7, local_t2p_l4616_e4a51e279d_8, local_t2p_l4617_cb2ec1ab44_9, local_t2p_l4618_0a6ab0e3f9_10, local_t2p_l4619_8bab494d31_11, local_t2p_l4620_aa81388377_12, local_t2p_l4621_635244bf76_13, local_t2p_l4622_9ebf54d5a0_14, local_t2p_l4623_f46311b6fe_15,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l4619_8bab494d31_11.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("slotHookFactories")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = 0.0
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_22,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_24)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_21, value_26)
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_28,))
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_30)
                if value_31:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_32 = 0.0
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_32,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = local_t2p_l4608_a934ad9554_0.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("jsx")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = value_39
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l4615_6a4951bd6d_7.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_46)
                                        local_t2p_l4624_812a6ef755_46 = value_46
                                        _roots.scopes[-1].append(local_t2p_l4624_812a6ef755_46)
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l4624_812a6ef755_46
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = local_t2p_l4616_e4a51e279d_8.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_49, value_51)
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l4624_812a6ef755_46
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l4618_0a6ab0e3f9_10.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_54, value_56)
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l4624_812a6ef755_46
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l4619_8bab494d31_11.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell("props")
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_61, value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_59, value_64)
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l4624_812a6ef755_46
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l4620_aa81388377_12.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_67, value_69)
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l4624_812a6ef755_46
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell("children")
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l4623_f46311b6fe_15.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_72, value_73, value_75)
                                    value_77 = local_t2p_l4624_812a6ef755_46
                                    value_78 = value_77
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _roots.keep(_Vector([value_45, value_79], 2))
                                local_t2p_l4625_59e45e657b_80 = _roots.bind(_Cell(value_80))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l4625_59e45e657b_80)
                            value_83 = value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(False)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_84, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        _roots.operands[0].append(value_87)
                        return value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l4608_a934ad9554_0.get()
                    _stmt_stack[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell("jsx")
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_93, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l4609_b3f8ebca38_1.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_104)
                                local_t2p_l4626_2e9b824621_104 = value_104
                                _roots.scopes[-1].append(local_t2p_l4626_2e9b824621_104)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l4626_2e9b824621_104
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell("slotKey")
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l4614_7c32e4cda6_6.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_107, value_108, value_110)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l4626_2e9b824621_104
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell("Comp")
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l4615_6a4951bd6d_7.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_113, value_114, value_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l4626_2e9b824621_104
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell("kit")
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l4616_e4a51e279d_8.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_119, value_120, value_122)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_124 = local_t2p_l4626_2e9b824621_104
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell("standard")
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l4617_cb2ec1ab44_9.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_125, value_126, value_128)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l4626_2e9b824621_104
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell("injected")
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l4618_0a6ab0e3f9_10.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_131, value_132, value_134)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_136 = local_t2p_l4626_2e9b824621_104
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell("slotInjected")
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l4619_8bab494d31_11.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_137, value_138, value_140)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_142 = local_t2p_l4626_2e9b824621_104
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("ownerProps")
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l4620_aa81388377_12.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_143, value_144, value_146)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_148 = local_t2p_l4626_2e9b824621_104
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell("hookContext")
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l4621_635244bf76_13.get()
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_149, value_150, value_152)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_154 = local_t2p_l4626_2e9b824621_104
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell("hasHookContext")
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l4622_9ebf54d5a0_14.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_155, value_156, value_158)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_160 = local_t2p_l4626_2e9b824621_104
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell("children")
                                _stmt_stack[-1].append(value_162)
                                value_163 = local_t2p_l4623_f46311b6fe_15.get()
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_161, value_162, value_164)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_166 = local_t2p_l4626_2e9b824621_104
                            value_167 = value_166
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _roots.keep(_Vector([value_103, value_168], 2))
                        local_t2p_l4627_0d9729eec9_169 = _roots.bind(_Cell(value_169))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = _roots.keep(local_t2p_l4627_0d9729eec9_169)
                    value_172 = value_171
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(False)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_97, value_99, value_173, value_174, value_175)
                _stmt_stack[-1].append(value_176)
                _roots.operands[0].append(value_176)
                return value_176
            except (_Return, _Thrown) as _stmt_error:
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
                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_177)
                return value_177
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_44334____bceb8a2885 = False
def fn_resource_0_mjs_t2p_fn_44334____bceb8a2885(state, local_t2p_l4745_13d95fb8c9_0, local_t2p_l4746_219bfa7f0c_1, local_t2p_l4747_b0058b8096_2, local_t2p_l4748_8989ca6213_3, local_t2p_l4749_823ccb07eb_4, local_t2p_l4750_6cf8e0b1fe_5, local_t2p_l4751_70aa3e142a_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_44334____bceb8a2885"
    global _linked_fn_resource_0_mjs_t2p_fn_44334____bceb8a2885, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_44334____bceb8a2885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_44334____bceb8a2885 = True
    with state._heap.frame(state, (local_t2p_l4745_13d95fb8c9_0, local_t2p_l4746_219bfa7f0c_1, local_t2p_l4747_b0058b8096_2, local_t2p_l4748_8989ca6213_3, local_t2p_l4749_823ccb07eb_4, local_t2p_l4750_6cf8e0b1fe_5, local_t2p_l4751_70aa3e142a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("identity")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l4752_48770cca22_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("state")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l4753_3a076f504f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l4753_3a076f504f_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("setState")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l4754_480b22df04_18 = value_18
                _roots.scopes[-1].append(local_t2p_l4754_480b22df04_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("adopted")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l4755_7aa3432e4d_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("epoch")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l4756_fbf159bf75_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l4752_48770cca22_10.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4751_70aa3e142a_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("key")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_35,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_34, value_39)
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_43)
                if value_44:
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
                    value_45 = value_49
                else:
                    value_50 = local_t2p_l4751_70aa3e142a_6.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell("ctx")
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_51, value_52)
                    _stmt_stack[-1].append(value_53)
                    value_45 = value_53
                value_54 = _Cell(value_45)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_56 = 0.0
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_56,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l4745_13d95fb8c9_0.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell("useState")
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_61, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l4746_219bfa7f0c_1.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _roots.keep(_Vector([value_71], 1))
                        local_t2p_l4757_3b8aab83e2_72 = _roots.bind(_Cell(value_72))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = _roots.keep(local_t2p_l4757_3b8aab83e2_72)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(False)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_65, value_67, value_76, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_80)
                _stmt_stack[-1].append(value_81)
                local_t2p_l4758_06e522fa6f_81 = _roots.bind(_Cell(value_81))
            except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l4753_3a076f504f_14
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l4759_5b1593738d_84 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_86 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l4758_06e522fa6f_81.get()
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_89, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l4759_5b1593738d_84.value = value_91
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_87:
                                if value_87.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4760_d9c094409b_91 = _roots.bind(_Cell(value_87.value))
                                        with _roots.heap.statement_context:
                                            value_93 = None
                                            try:
                                                try:
                                                    def value_95():
                                                        with _roots.heap.statement_context:
                                                            value_96 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_98 = local_t2p_l4758_06e522fa6f_81.get()
                                                                        _stmt_stack[-1].append(value_98)
                                                                        value_99 = _Cell(value_98)
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_99)
                                                                except _Thrown as value_97:
                                                                    if value_97.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l4761_1f2975405b_100 = _roots.bind(_Cell(value_97.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_97:
                                                                value_96 = value_97
                                                            if not isinstance(value_96, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_96):
                                                                        pass
                                                                except BaseException as value_97:
                                                                    value_96 = value_97
                                                            if value_96 is not None:
                                                                raise value_96
                                                    value_95()
                                                except _Thrown as value_94:
                                                    if value_94.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4762_4204b36b28_101 = _roots.bind(_Cell(value_94.value))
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
                                            value_103 = local_t2p_l4760_d9c094409b_91.get()
                                            _stmt_stack[-1].append(value_103)
                                            raise _Thrown("_exception_1aae260824799b", value_103, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                    value_104 = local_t2p_l4759_5b1593738d_84.get()
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_106)
            with _roots.heap.statement_context:
                value_108 = local_t2p_l4754_480b22df04_18
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l4763_8a36ba3496_109 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_111 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l4758_06e522fa6f_81.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_114, value_115)
                                    _stmt_stack[-1].append(value_116)
                                    local_t2p_l4763_8a36ba3496_109.value = value_116
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_112:
                                if value_112.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4764_cb65c19c18_116 = _roots.bind(_Cell(value_112.value))
                                        with _roots.heap.statement_context:
                                            value_118 = None
                                            try:
                                                try:
                                                    def value_120():
                                                        with _roots.heap.statement_context:
                                                            value_121 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_123 = local_t2p_l4758_06e522fa6f_81.get()
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = _Cell(value_123)
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_124)
                                                                except _Thrown as value_122:
                                                                    if value_122.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l4765_50a1fab8c4_125 = _roots.bind(_Cell(value_122.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_122:
                                                                value_121 = value_122
                                                            if not isinstance(value_121, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_121):
                                                                        pass
                                                                except BaseException as value_122:
                                                                    value_121 = value_122
                                                            if value_121 is not None:
                                                                raise value_121
                                                    value_120()
                                                except _Thrown as value_119:
                                                    if value_119.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4766_0d75e8f860_126 = _roots.bind(_Cell(value_119.value))
                                                    else:
                                                        raise
                                            except BaseException as value_119:
                                                value_118 = value_119
                                            if not isinstance(value_118, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_118):
                                                        pass
                                                except BaseException as value_119:
                                                    value_118 = value_119
                                            if value_118 is not None:
                                                raise value_118
                                        _stmt_stack.append([])
                                        try:
                                            value_128 = local_t2p_l4764_cb65c19c18_116.get()
                                            _stmt_stack[-1].append(value_128)
                                            raise _Thrown("_exception_1aae260824799b", value_128, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_112:
                            value_111 = value_112
                        if not isinstance(value_111, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_111):
                                    pass
                            except BaseException as value_112:
                                value_111 = value_112
                        if value_111 is not None:
                            raise value_111
                    value_129 = local_t2p_l4763_8a36ba3496_109.get()
                    _stmt_stack[-1].append(value_129)
                    value_130 = value_129
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_131)
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l4758_06e522fa6f_81.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(2.0)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_134, value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l4753_3a076f504f_14
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_140)
                _stmt_stack[-1].append(value_141)
                local_t2p_l4767_488ff1d5f4_141 = value_141
                _roots.scopes[-1].append(local_t2p_l4767_488ff1d5f4_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l4755_7aa3432e4d_22.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l4767_488ff1d5f4_141
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("adopted")
                _stmt_stack[-1].append(value_147)
                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_146, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l4756_fbf159bf75_26.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l4767_488ff1d5f4_141
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("epoch")
                _stmt_stack[-1].append(value_155)
                value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_154, value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_152, value_157)
            except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l4768_8517143f58_158 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_160 = local_t2p_l4768_8517143f58_158
                    if value_160:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_161 = local_t2p_l4752_48770cca22_10.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_165 = 0.0
                                            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_165,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = value_167
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_164, value_169)
                                    value_171 = not (value_170)
                                    value_172 = value_171
                                    value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_172,))
                                    _stmt_stack[-1].append(value_173)
                                    local_t2p_l4769_48bb153985_173 = value_173
                                    _roots.scopes[-1].append(local_t2p_l4769_48bb153985_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_175 = local_t2p_l4769_48bb153985_173
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_176)
                                if value_177:
                                    value_179 = local_t2p_l4755_7aa3432e4d_22.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_183 = 0.0
                                            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_183,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = value_185
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_182, value_187)
                                    value_189 = value_188
                                    value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_189,))
                                    _stmt_stack[-1].append(value_190)
                                    value_178 = value_190
                                else:
                                    value_191 = local_t2p_l4769_48bb153985_173
                                    value_178 = value_191
                                value_192 = _roots.keep(value_178)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_193)
                            if value_194:
                                try:
                                    local_t2p_l4768_8517143f58_158 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_195():
                                            nonlocal local_t2p_l4768_8517143f58_158
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_196 = local_t2p_l4752_48770cca22_10.get()
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    local_t2p_l4770_d7f557a777_198 = value_198
                                                    _roots.scopes[-1].append(local_t2p_l4770_d7f557a777_198)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_200 = local_t2p_l4755_7aa3432e4d_22.get()
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = _Cell(value_200)
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = local_t2p_l4770_d7f557a777_198
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_201, value_203)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_205 = local_t2p_l4770_d7f557a777_198
                                                value_206 = value_205
                                            return value_206
                                        value_207 = _roots.keep(value_195())
                                        value_208 = value_207
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_209 = local_t2p_l4754_480b22df04_18
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_215():
                                                nonlocal local_t2p_l4768_8517143f58_158
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_216 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_216)
                                                        local_t2p_l4771_8eb2e40015_216 = value_216
                                                        _roots.scopes[-1].append(local_t2p_l4771_8eb2e40015_216)
                                                    with _roots.heap.statement_context:
                                                        value_218 = local_t2p_l4771_8eb2e40015_216
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = _Cell("adopted")
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = local_t2p_l4755_7aa3432e4d_22.get()
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_219, value_220, value_224)
                                                    with _roots.heap.statement_context:
                                                        value_226 = local_t2p_l4771_8eb2e40015_216
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = _Cell("epoch")
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = local_t2p_l4756_fbf159bf75_26.get()
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_227, value_228, value_232)
                                                    value_234 = local_t2p_l4771_8eb2e40015_216
                                                    value_235 = value_234
                                                return value_235
                                            value_236 = _roots.keep(value_215())
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _roots.keep(_Vector([value_237], 1))
                                            local_t2p_l4772_755024543f_238 = _roots.bind(_Cell(value_238))
                                        value_240 = _roots.keep(local_t2p_l4772_755024543f_238)
                                        value_241 = value_240
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell("setState")
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(True)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_212, value_214, value_242, value_243, value_244)
                                    _stmt_stack[-1].append(value_245)
                            else:
                                pass
                    else:
                        pass
                with _roots.heap.statement_context:
                    value_246 = local_t2p_l4768_8517143f58_158
                    if value_246:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_247 = local_t2p_l4755_7aa3432e4d_22.get()
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_251 = 0.0
                                            value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_251,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = value_253
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_250, value_255)
                                    value_257 = not (value_256)
                                    value_258 = value_257
                                    value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_258,))
                                    _stmt_stack[-1].append(value_259)
                                    local_t2p_l4773_75386a0f89_259 = _roots.bind(_Cell(value_259))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_261 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_261:
                                            break
                                        try:
                                            def value_262():
                                                nonlocal local_t2p_l4768_8517143f58_158
                                                with _roots.heap.statement_context:
                                                    value_263 = local_t2p_l4773_75386a0f89_259.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = _Cell(value_263)
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_264)
                                                    if value_265:
                                                        with _roots.heap.statement_context:
                                                            value_266 = local_t2p_l4752_48770cca22_10.get()
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = _Cell(value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                                            _stmt_stack[-1].append(value_268)
                                                            value_269 = _Cell(value_268)
                                                            _stmt_stack[-1].append(value_269)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_270 = 0.0
                                                                    value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_270,))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = value_272
                                                            value_274 = _Cell(value_273)
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_269, value_274)
                                                            value_276 = not (value_275)
                                                            value_277 = value_276
                                                            value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_277,))
                                                            _stmt_stack[-1].append(value_278)
                                                            local_t2p_l4773_75386a0f89_259.value = value_278
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_279 = local_t2p_l4773_75386a0f89_259.get()
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = _Cell(value_279)
                                                    _stmt_stack[-1].append(value_280)
                                                    value_281 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_280)
                                                    if value_281:
                                                        with _roots.heap.statement_context:
                                                            value_282 = local_t2p_l4752_48770cca22_10.get()
                                                            _stmt_stack[-1].append(value_282)
                                                            value_283 = _Cell(value_282)
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = _Cell(value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = local_t2p_l4755_7aa3432e4d_22.get()
                                                            _stmt_stack[-1].append(value_286)
                                                            value_287 = _Cell(value_286)
                                                            _stmt_stack[-1].append(value_287)
                                                            value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = _Cell(value_288)
                                                            _stmt_stack[-1].append(value_289)
                                                            value_290 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_285, value_289)
                                                            value_291 = not (value_290)
                                                            value_292 = value_291
                                                            value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_292,))
                                                            _stmt_stack[-1].append(value_293)
                                                            local_t2p_l4773_75386a0f89_259.value = value_293
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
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
                                            value_262()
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
                                value_294 = local_t2p_l4773_75386a0f89_259.get()
                                _stmt_stack[-1].append(value_294)
                                value_295 = value_294
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_296)
                            if value_297:
                                try:
                                    local_t2p_l4768_8517143f58_158 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_298():
                                            nonlocal local_t2p_l4768_8517143f58_158
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_299 = local_t2p_l4752_48770cca22_10.get()
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell(value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    local_t2p_l4774_e33487242c_301 = value_301
                                                    _roots.scopes[-1].append(local_t2p_l4774_e33487242c_301)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_303 = local_t2p_l4755_7aa3432e4d_22.get()
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = local_t2p_l4774_e33487242c_301
                                                    value_306 = _Cell(value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_304, value_306)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_308 = local_t2p_l4774_e33487242c_301
                                                value_309 = value_308
                                            return value_309
                                        value_310 = _roots.keep(value_298())
                                        value_311 = value_310
                                except (_Return, _Thrown) as _stmt_error:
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
                                        def value_312():
                                            nonlocal local_t2p_l4768_8517143f58_158
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_313 = local_t2p_l4756_fbf159bf75_26.get()
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = _Cell(value_313)
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = _Cell("epoch")
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_314, value_315)
                                                    _stmt_stack[-1].append(value_316)
                                                    local_t2p_l4775_798cbfe53d_316 = value_316
                                                    _roots.scopes[-1].append(local_t2p_l4775_798cbfe53d_316)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        value_318 = local_t2p_l4775_798cbfe53d_316
                                                        value_319 = _Cell(value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = 1.0
                                                        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_320,))
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_319, value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        local_t2p_l4776_d396f3a4cb_323 = value_323
                                                        _roots.scopes[-1].append(local_t2p_l4776_d396f3a4cb_323)
                                                    with _roots.heap.statement_context:
                                                        value_325 = local_t2p_l4756_fbf159bf75_26.get()
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = _Cell(value_325)
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = local_t2p_l4776_d396f3a4cb_323
                                                        value_328 = _Cell(value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_326, value_328)
                                                    value_330 = local_t2p_l4776_d396f3a4cb_323
                                                    value_331 = value_330
                                                value_332 = _roots.keep(value_331)
                                            return value_332
                                        value_333 = _roots.keep(value_312())
                                        value_334 = value_333
                                with _roots.heap.statement_context:
                                    value_335 = local_t2p_l4754_480b22df04_18
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_341():
                                                nonlocal local_t2p_l4768_8517143f58_158
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_342 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_342)
                                                        local_t2p_l4777_503ae664d0_342 = value_342
                                                        _roots.scopes[-1].append(local_t2p_l4777_503ae664d0_342)
                                                    with _roots.heap.statement_context:
                                                        value_344 = local_t2p_l4777_503ae664d0_342
                                                        value_345 = _Cell(value_344)
                                                        _stmt_stack[-1].append(value_345)
                                                        value_346 = _Cell("adopted")
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = local_t2p_l4755_7aa3432e4d_22.get()
                                                        _stmt_stack[-1].append(value_347)
                                                        value_348 = _Cell(value_347)
                                                        _stmt_stack[-1].append(value_348)
                                                        value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348)
                                                        _stmt_stack[-1].append(value_349)
                                                        value_350 = _Cell(value_349)
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_345, value_346, value_350)
                                                    with _roots.heap.statement_context:
                                                        value_352 = local_t2p_l4777_503ae664d0_342
                                                        value_353 = _Cell(value_352)
                                                        _stmt_stack[-1].append(value_353)
                                                        value_354 = _Cell("epoch")
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = local_t2p_l4756_fbf159bf75_26.get()
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = _Cell(value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356)
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = _Cell(value_357)
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_353, value_354, value_358)
                                                    value_360 = local_t2p_l4777_503ae664d0_342
                                                    value_361 = value_360
                                                return value_361
                                            value_362 = _roots.keep(value_341())
                                            value_363 = _Cell(value_362)
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _roots.keep(_Vector([value_363], 1))
                                            local_t2p_l4778_4b204f269c_364 = _roots.bind(_Cell(value_364))
                                        value_366 = _roots.keep(local_t2p_l4778_4b204f269c_364)
                                        value_367 = value_366
                                    value_368 = _Cell(value_367)
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = _Cell("setState")
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(True)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_338, value_340, value_368, value_369, value_370)
                                    _stmt_stack[-1].append(value_371)
                            else:
                                pass
                    else:
                        pass
                with _roots.heap.statement_context:
                    value_372 = local_t2p_l4768_8517143f58_158
                    if value_372:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_373 = local_t2p_l4755_7aa3432e4d_22.get()
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = _Cell(value_375)
                                    _stmt_stack[-1].append(value_376)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_377 = 0.0
                                            value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_377,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = value_379
                                    value_381 = _Cell(value_380)
                                    _stmt_stack[-1].append(value_381)
                                    value_382 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_376, value_381)
                                    value_383 = not (value_382)
                                    value_384 = value_383
                                    value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_384,))
                                    _stmt_stack[-1].append(value_385)
                                    local_t2p_l4779_728625f88f_385 = value_385
                                    _roots.scopes[-1].append(local_t2p_l4779_728625f88f_385)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_387 = local_t2p_l4779_728625f88f_385
                                value_388 = _Cell(value_387)
                                _stmt_stack[-1].append(value_388)
                                value_389 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_388)
                                if value_389:
                                    value_391 = local_t2p_l4752_48770cca22_10.get()
                                    _stmt_stack[-1].append(value_391)
                                    value_392 = _Cell(value_391)
                                    _stmt_stack[-1].append(value_392)
                                    value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                                    _stmt_stack[-1].append(value_393)
                                    value_394 = _Cell(value_393)
                                    _stmt_stack[-1].append(value_394)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_395 = 0.0
                                            value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_395,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_397)
                                        value_398 = value_397
                                    value_399 = _Cell(value_398)
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_394, value_399)
                                    value_401 = value_400
                                    value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_401,))
                                    _stmt_stack[-1].append(value_402)
                                    value_390 = value_402
                                else:
                                    value_403 = local_t2p_l4779_728625f88f_385
                                    value_390 = value_403
                                value_404 = _roots.keep(value_390)
                            value_405 = _Cell(value_404)
                            _stmt_stack[-1].append(value_405)
                            value_406 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_405)
                            if value_406:
                                try:
                                    local_t2p_l4768_8517143f58_158 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_407():
                                            nonlocal local_t2p_l4768_8517143f58_158
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_408 = 0.0
                                                            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_408,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = value_410
                                                    local_t2p_l4780_c1b2209cdb_411 = value_411
                                                    _roots.scopes[-1].append(local_t2p_l4780_c1b2209cdb_411)
                                                _stmt_stack.append([])
                                                try:
                                                    value_413 = local_t2p_l4755_7aa3432e4d_22.get()
                                                    _stmt_stack[-1].append(value_413)
                                                    value_414 = _Cell(value_413)
                                                    _stmt_stack[-1].append(value_414)
                                                    value_415 = local_t2p_l4780_c1b2209cdb_411
                                                    value_416 = _Cell(value_415)
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_414, value_416)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_418 = local_t2p_l4780_c1b2209cdb_411
                                                value_419 = value_418
                                            return value_419
                                        value_420 = _roots.keep(value_407())
                                        value_421 = value_420
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_422():
                                            nonlocal local_t2p_l4768_8517143f58_158
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_423 = local_t2p_l4756_fbf159bf75_26.get()
                                                    _stmt_stack[-1].append(value_423)
                                                    value_424 = _Cell(value_423)
                                                    _stmt_stack[-1].append(value_424)
                                                    value_425 = _Cell("epoch")
                                                    _stmt_stack[-1].append(value_425)
                                                    value_426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_424, value_425)
                                                    _stmt_stack[-1].append(value_426)
                                                    local_t2p_l4781_71c76fa4be_426 = value_426
                                                    _roots.scopes[-1].append(local_t2p_l4781_71c76fa4be_426)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        value_428 = local_t2p_l4781_71c76fa4be_426
                                                        value_429 = _Cell(value_428)
                                                        _stmt_stack[-1].append(value_429)
                                                        value_430 = 1.0
                                                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_430,))
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = _Cell(value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        value_433 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_429, value_432)
                                                        _stmt_stack[-1].append(value_433)
                                                        local_t2p_l4782_cecb2f0652_433 = value_433
                                                        _roots.scopes[-1].append(local_t2p_l4782_cecb2f0652_433)
                                                    with _roots.heap.statement_context:
                                                        value_435 = local_t2p_l4756_fbf159bf75_26.get()
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = _Cell(value_435)
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = local_t2p_l4782_cecb2f0652_433
                                                        value_438 = _Cell(value_437)
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_436, value_438)
                                                    value_440 = local_t2p_l4782_cecb2f0652_433
                                                    value_441 = value_440
                                                value_442 = _roots.keep(value_441)
                                            return value_442
                                        value_443 = _roots.keep(value_422())
                                        value_444 = value_443
                                with _roots.heap.statement_context:
                                    value_445 = local_t2p_l4754_480b22df04_18
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_446)
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = _Cell(value_447)
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = _Cell(value_449)
                                    _stmt_stack[-1].append(value_450)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_451():
                                                nonlocal local_t2p_l4768_8517143f58_158
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_452 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_452)
                                                        local_t2p_l4783_7be70a752f_452 = value_452
                                                        _roots.scopes[-1].append(local_t2p_l4783_7be70a752f_452)
                                                    with _roots.heap.statement_context:
                                                        value_454 = local_t2p_l4783_7be70a752f_452
                                                        value_455 = _Cell(value_454)
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = _Cell("adopted")
                                                        _stmt_stack[-1].append(value_456)
                                                        value_457 = local_t2p_l4755_7aa3432e4d_22.get()
                                                        _stmt_stack[-1].append(value_457)
                                                        value_458 = _Cell(value_457)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458)
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = _Cell(value_459)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_455, value_456, value_460)
                                                    with _roots.heap.statement_context:
                                                        value_462 = local_t2p_l4783_7be70a752f_452
                                                        value_463 = _Cell(value_462)
                                                        _stmt_stack[-1].append(value_463)
                                                        value_464 = _Cell("epoch")
                                                        _stmt_stack[-1].append(value_464)
                                                        value_465 = local_t2p_l4756_fbf159bf75_26.get()
                                                        _stmt_stack[-1].append(value_465)
                                                        value_466 = _Cell(value_465)
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_466)
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell(value_467)
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_463, value_464, value_468)
                                                    value_470 = local_t2p_l4783_7be70a752f_452
                                                    value_471 = value_470
                                                return value_471
                                            value_472 = _roots.keep(value_451())
                                            value_473 = _Cell(value_472)
                                            _stmt_stack[-1].append(value_473)
                                            value_474 = _roots.keep(_Vector([value_473], 1))
                                            local_t2p_l4784_342e484047_474 = _roots.bind(_Cell(value_474))
                                        value_476 = _roots.keep(local_t2p_l4784_342e484047_474)
                                        value_477 = value_476
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = _Cell("setState")
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = _Cell(True)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_448, value_450, value_478, value_479, value_480)
                                    _stmt_stack[-1].append(value_481)
                            else:
                                pass
                    else:
                        pass
            _stmt_stack.append([])
            try:
                value_482 = local_t2p_l4756_fbf159bf75_26.get()
                _stmt_stack[-1].append(value_482)
                value_483 = _Cell(value_482)
                _stmt_stack[-1].append(value_483)
                value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483)
                _stmt_stack[-1].append(value_484)
                raise _Return(value_484)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_485)
                raise _Return(value_485)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_44820____ba573a26a3 = False
def fn_resource_0_mjs_t2p_fn_44820____ba573a26a3(state, local_t2p_l4791_b0cbd07318_0, local_t2p_l4792_b54250eeb6_1, local_t2p_l4793_540195b9e8_2, local_t2p_l4794_3555f386b6_3, local_t2p_l4795_1df9e3ce57_4, local_t2p_l4796_3728be6f79_5, local_t2p_l4797_99afa7bead_6, local_t2p_l4798_6e365cd059_7, local_t2p_l4799_b8b7c58b81_8, local_t2p_l4800_b9d8fc4742_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_44820____ba573a26a3"
    global _linked_fn_resource_0_mjs_t2p_fn_44820____ba573a26a3, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_44820____ba573a26a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_44820____ba573a26a3 = True
    with state._heap.frame(state, (local_t2p_l4791_b0cbd07318_0, local_t2p_l4792_b54250eeb6_1, local_t2p_l4793_540195b9e8_2, local_t2p_l4794_3555f386b6_3, local_t2p_l4795_1df9e3ce57_4, local_t2p_l4796_3728be6f79_5, local_t2p_l4797_99afa7bead_6, local_t2p_l4798_6e365cd059_7, local_t2p_l4799_b8b7c58b81_8, local_t2p_l4800_b9d8fc4742_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l4800_b9d8fc4742_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l4801_7d2cc3fdf6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l4801_7d2cc3fdf6_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l4801_7d2cc3fdf6_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("entry")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l4802_f77a654dd1_18 = value_18
                _roots.scopes[-1].append(local_t2p_l4802_f77a654dd1_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l4801_7d2cc3fdf6_13
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("ownerProps")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l4803_e105046bf8_23 = value_23
                _roots.scopes[-1].append(local_t2p_l4803_e105046bf8_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l4801_7d2cc3fdf6_13
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("slotKey")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l4804_ad0b912b7e_28 = value_28
                _roots.scopes[-1].append(local_t2p_l4804_ad0b912b7e_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l4801_7d2cc3fdf6_13
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("slotInjected")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l4805_dccc0e8080_33 = value_33
                _roots.scopes[-1].append(local_t2p_l4805_dccc0e8080_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l4801_7d2cc3fdf6_13
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("hookContext")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l4806_2bee23091e_38 = value_38
                _roots.scopes[-1].append(local_t2p_l4806_2bee23091e_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l4801_7d2cc3fdf6_13
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("hasHookContext")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l4807_1e3c2d6e07_43 = value_43
                _roots.scopes[-1].append(local_t2p_l4807_1e3c2d6e07_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l4801_7d2cc3fdf6_13
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("children")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l4808_4d03ff5f86_48 = value_48
                _roots.scopes[-1].append(local_t2p_l4808_4d03ff5f86_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = _Cell("host")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(False)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l4809_ce2337ba59_52 = value_52
                _roots.scopes[-1].append(local_t2p_l4809_ce2337ba59_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = _Cell("rootBinding")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l4810_888f0ee412_56 = value_56
                _roots.scopes[-1].append(local_t2p_l4810_888f0ee412_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = _Cell("Comp")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l4811_684bcc2aea_60 = value_60
                _roots.scopes[-1].append(local_t2p_l4811_684bcc2aea_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = _Cell("kit")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l4812_2db8a31342_64 = value_64
                _roots.scopes[-1].append(local_t2p_l4812_2db8a31342_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = _Cell("standard")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(False)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l4813_582b9bc6e8_68 = value_68
                _roots.scopes[-1].append(local_t2p_l4813_582b9bc6e8_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = _Cell("actions")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(False)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                local_t2p_l4814_bb22a7db52_72 = value_72
                _roots.scopes[-1].append(local_t2p_l4814_bb22a7db52_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l4809_ce2337ba59_52
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l4791_b0cbd07318_0.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        value_82 = _Vector([], 0)
                        local_t2p_l4815_d4a7b79381_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l4815_d4a7b79381_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("useHost")
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(True)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_79, value_81, value_86, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_90)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = local_t2p_l4810_888f0ee412_56
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l4792_b54250eeb6_1.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l4816_ed7eff1347_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l4816_ed7eff1347_100)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("useRootBinding")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_97, value_99, value_104, value_105, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l4811_684bcc2aea_60
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l4802_f77a654dd1_18
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("component")
                _stmt_stack[-1].append(value_114)
                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_113, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_111, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l4794_3555f386b6_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l4809_ce2337ba59_52
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l4802_f77a654dd1_18
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = "root"
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_130,))
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l4810_888f0ee412_56
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        with _roots.heap.scope_context:
                            try:
                                value_137 = 0.0
                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_137,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_139)
                            value_140 = value_139
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _roots.keep(_Vector([value_127, value_129, value_132, value_136, value_141], 5))
                        local_t2p_l4817_3ae7236c15_142 = _roots.bind(_Cell(value_142))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = _roots.keep(local_t2p_l4817_3ae7236c15_142)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("standardKit")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(True)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_121, value_123, value_146, value_147, value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_150)
                _stmt_stack[-1].append(value_151)
                local_t2p_l4818_d0089798cf_151 = value_151
                _roots.scopes[-1].append(local_t2p_l4818_d0089798cf_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_153 = local_t2p_l4812_2db8a31342_64
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l4818_d0089798cf_151
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("kit")
                _stmt_stack[-1].append(value_157)
                value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_156, value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_159)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_161 = local_t2p_l4813_582b9bc6e8_68
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = local_t2p_l4818_d0089798cf_151
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("standard")
                _stmt_stack[-1].append(value_165)
                value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_164, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_162, value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_169 = local_t2p_l4814_bb22a7db52_72
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l4818_d0089798cf_151
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("actions")
                _stmt_stack[-1].append(value_173)
                value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_170, value_175)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_177 = local_t2p_l4795_1df9e3ce57_4.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l4804_ad0b912b7e_28
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l4811_684bcc2aea_60
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = local_t2p_l4812_2db8a31342_64
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l4813_582b9bc6e8_68
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = local_t2p_l4793_540195b9e8_2.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_203 = local_t2p_l4802_f77a654dd1_18
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l4814_bb22a7db52_72
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = _roots.keep(_Vector([value_204, value_208], 2))
                                local_t2p_l4819_0d18f24284_209 = _roots.bind(_Cell(value_209))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_211 = _roots.keep(local_t2p_l4819_0d18f24284_209)
                            value_212 = value_211
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("cachedRootInject")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(True)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_200, value_202, value_213, value_214, value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l4805_dccc0e8080_33
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l4803_e105046bf8_23
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l4806_2bee23091e_38
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = local_t2p_l4807_1e3c2d6e07_43
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = local_t2p_l4808_4d03ff5f86_48
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _roots.keep(_Vector([value_184, value_188, value_192, value_196, value_217, value_219, value_221, value_223, value_225, value_227], 10))
                        local_t2p_l4820_a1b6893c76_228 = _roots.bind(_Cell(value_228))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_230 = _roots.keep(local_t2p_l4820_a1b6893c76_228)
                    value_231 = value_230
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("renderEntry")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(True)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_180, value_182, value_232, value_233, value_234)
                _stmt_stack[-1].append(value_235)
                _roots.operands[0].append(value_235)
                return value_235
            except (_Return, _Thrown) as _stmt_error:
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
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_236)
                return value_236
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_47914____08b9881847 = False
def fn_resource_0_mjs_t2p_call_47914____08b9881847(state, local_t2p_l4841_f243451070_0, local_t2p_l4842_5606ffa0d0_1, local_t2p_l4843_7c847da269_2, local_t2p_l4844_81ac21db89_3, local_t2p_l4845_2f76b3e0b9_4, local_t2p_l4846_2eb75fbac4_5, local_t2p_l4847_cc2a9b0733_6):
    "Generated function: fn_resource_0_mjs_t2p_call_47914____08b9881847"
    global _linked_fn_resource_0_mjs_t2p_call_47914____08b9881847, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_47914____08b9881847:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_47914____08b9881847 = True
    with state._heap.frame(state, (local_t2p_l4841_f243451070_0, local_t2p_l4842_5606ffa0d0_1, local_t2p_l4843_7c847da269_2, local_t2p_l4844_81ac21db89_3, local_t2p_l4845_2f76b3e0b9_4, local_t2p_l4846_2eb75fbac4_5, local_t2p_l4847_cc2a9b0733_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4841_f243451070_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4842_5606ffa0d0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4843_7c847da269_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4847_cc2a9b0733_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4844_81ac21db89_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4845_2f76b3e0b9_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4847_cc2a9b0733_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_47914____190e7774f8(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_resource_0_mjs_t2p_call_46206____f4288c0439 = False
def fn_resource_0_mjs_t2p_call_46206____f4288c0439(state, local_t2p_l4967_c9baa8336f_0, local_t2p_l4968_ba26ea756f_1, local_t2p_l4969_2122209352_2, local_t2p_l4970_786444dcdf_3, local_t2p_l4971_656114e1e7_4, local_t2p_l4972_9678b4c25b_5, local_t2p_l4973_5ac391e602_6, local_t2p_l4974_010eda32a1_7, local_t2p_l4975_9bd5e57b26_8, local_t2p_l4976_74bafde528_9, local_t2p_l4977_b5e66d4efe_10, local_t2p_l4978_6295989631_11, local_t2p_l4979_41f5800dbe_12, local_t2p_l4980_1dcee79976_13, local_t2p_l4981_9c05299ddb_14, local_t2p_l4982_347124378a_15, local_t2p_l4983_71f7452db8_16, local_t2p_l4984_0ab21c1248_17, local_t2p_l4985_8f5132e604_18, local_t2p_l4986_fbf36d5d91_19, local_t2p_l4987_a4d42c3c58_20, local_t2p_l4988_b2b8d4f60c_21, local_t2p_l4989_b29631f5a9_22, local_t2p_l4990_71c915dc7b_23, local_t2p_l4991_f612db7398_24):
    "Generated function: fn_resource_0_mjs_t2p_call_46206____f4288c0439"
    global _linked_fn_resource_0_mjs_t2p_call_46206____f4288c0439, unit_6f581fc356f0
    if not _linked_fn_resource_0_mjs_t2p_call_46206____f4288c0439:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        _linked_fn_resource_0_mjs_t2p_call_46206____f4288c0439 = True
    with state._heap.frame(state, (local_t2p_l4967_c9baa8336f_0, local_t2p_l4968_ba26ea756f_1, local_t2p_l4969_2122209352_2, local_t2p_l4970_786444dcdf_3, local_t2p_l4971_656114e1e7_4, local_t2p_l4972_9678b4c25b_5, local_t2p_l4973_5ac391e602_6, local_t2p_l4974_010eda32a1_7, local_t2p_l4975_9bd5e57b26_8, local_t2p_l4976_74bafde528_9, local_t2p_l4977_b5e66d4efe_10, local_t2p_l4978_6295989631_11, local_t2p_l4979_41f5800dbe_12, local_t2p_l4980_1dcee79976_13, local_t2p_l4981_9c05299ddb_14, local_t2p_l4982_347124378a_15, local_t2p_l4983_71f7452db8_16, local_t2p_l4984_0ab21c1248_17, local_t2p_l4985_8f5132e604_18, local_t2p_l4986_fbf36d5d91_19, local_t2p_l4987_a4d42c3c58_20, local_t2p_l4988_b2b8d4f60c_21, local_t2p_l4989_b29631f5a9_22, local_t2p_l4990_71c915dc7b_23, local_t2p_l4991_f612db7398_24,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l4967_c9baa8336f_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4968_ba26ea756f_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4969_2122209352_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4970_786444dcdf_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4971_656114e1e7_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4972_9678b4c25b_5.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4973_5ac391e602_6.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4974_010eda32a1_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4975_9bd5e57b26_8.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4976_74bafde528_9.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4977_b5e66d4efe_10.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l4978_6295989631_11.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l4979_41f5800dbe_12.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l4980_1dcee79976_13.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l4981_9c05299ddb_14.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l4982_347124378a_15.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l4983_71f7452db8_16.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l4984_0ab21c1248_17.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l4985_8f5132e604_18.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l4986_fbf36d5d91_19.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l4987_a4d42c3c58_20.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l4991_f612db7398_24.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l4988_b2b8d4f60c_21.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l4989_b29631f5a9_22.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l4990_71c915dc7b_23.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_46206____af7dc2fb8c(state, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_45371____96d9b406b5 = False
def fn_resource_0_mjs_t2p_call_45371____96d9b406b5(state, local_t2p_l5033_b3990c8571_0, local_t2p_l5034_edf2a2c54a_1, local_t2p_l5035_1ccbef3d73_2, local_t2p_l5036_d34e0a64ff_3, local_t2p_l5037_db2f8a59b8_4, local_t2p_l5038_dccd5839aa_5, local_t2p_l5039_8c85573b85_6, local_t2p_l5040_b8807351f0_7, local_t2p_l5041_c2e912a596_8, local_t2p_l5042_c6fa46c8cc_9, local_t2p_l5043_ee0e7f8d26_10, local_t2p_l5044_bbc23d999e_11, local_t2p_l5045_074f275d3f_12, local_t2p_l5046_022bff1df2_13, local_t2p_l5047_9d5dd1035d_14, local_t2p_l5048_21cd978113_15, local_t2p_l5049_454e55d01d_16, local_t2p_l5050_1b1cd98dec_17):
    "Generated function: fn_resource_0_mjs_t2p_call_45371____96d9b406b5"
    global _linked_fn_resource_0_mjs_t2p_call_45371____96d9b406b5, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_45371____96d9b406b5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_45371____96d9b406b5 = True
    with state._heap.frame(state, (local_t2p_l5033_b3990c8571_0, local_t2p_l5034_edf2a2c54a_1, local_t2p_l5035_1ccbef3d73_2, local_t2p_l5036_d34e0a64ff_3, local_t2p_l5037_db2f8a59b8_4, local_t2p_l5038_dccd5839aa_5, local_t2p_l5039_8c85573b85_6, local_t2p_l5040_b8807351f0_7, local_t2p_l5041_c2e912a596_8, local_t2p_l5042_c6fa46c8cc_9, local_t2p_l5043_ee0e7f8d26_10, local_t2p_l5044_bbc23d999e_11, local_t2p_l5045_074f275d3f_12, local_t2p_l5046_022bff1df2_13, local_t2p_l5047_9d5dd1035d_14, local_t2p_l5048_21cd978113_15, local_t2p_l5049_454e55d01d_16, local_t2p_l5050_1b1cd98dec_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l5033_b3990c8571_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5034_edf2a2c54a_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5035_1ccbef3d73_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5036_d34e0a64ff_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5037_db2f8a59b8_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5038_dccd5839aa_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5039_8c85573b85_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5040_b8807351f0_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5041_c2e912a596_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5042_c6fa46c8cc_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5043_ee0e7f8d26_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5044_bbc23d999e_11.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5045_074f275d3f_12.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l5046_022bff1df2_13.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5050_1b1cd98dec_17.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l5047_9d5dd1035d_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l5048_21cd978113_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l5049_454e55d01d_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l5050_1b1cd98dec_17.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(0.0)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5050_1b1cd98dec_17.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(1.0)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_45371____b88b1c759f(state, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_59, value_64)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_57818____0f313eff7a = False
def fn_resource_0_mjs_t2p_fn_57818____0f313eff7a(state, local_t2p_l6020_b7742e6d12_0, local_t2p_l6021_f8e8a29c1d_1, local_t2p_l6022_3c17caae3e_2, local_t2p_l6023_4d53262a2f_3, local_t2p_l6024_2c5261851f_4, local_t2p_l6025_cda4f357e6_5, local_t2p_l6026_3ed998871c_6, local_t2p_l6027_215d7b55d4_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_57818____0f313eff7a"
    global _linked_fn_resource_0_mjs_t2p_fn_57818____0f313eff7a, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_57818____0f313eff7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_57818____0f313eff7a = True
    with state._heap.frame(state, (local_t2p_l6020_b7742e6d12_0, local_t2p_l6021_f8e8a29c1d_1, local_t2p_l6022_3c17caae3e_2, local_t2p_l6023_4d53262a2f_3, local_t2p_l6024_2c5261851f_4, local_t2p_l6025_cda4f357e6_5, local_t2p_l6026_3ed998871c_6, local_t2p_l6027_215d7b55d4_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6027_215d7b55d4_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l6028_e91cc4b31b_11 = value_11
                _roots.scopes[-1].append(local_t2p_l6028_e91cc4b31b_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l6028_e91cc4b31b_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("ownerProps")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l6029_0ad33225ae_16 = value_16
                _roots.scopes[-1].append(local_t2p_l6029_0ad33225ae_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l6028_e91cc4b31b_11
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("renderLayers")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l6030_af92ac0fac_21 = value_21
                _roots.scopes[-1].append(local_t2p_l6030_af92ac0fac_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l6028_e91cc4b31b_11
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("children")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l6031_f937c749e4_26 = value_26
                _roots.scopes[-1].append(local_t2p_l6031_f937c749e4_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l6030_af92ac0fac_21
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l6022_3c17caae3e_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_29, value_33)
                value_35 = value_34
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_35,))
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_37)
                if value_38:
                    try:
                        value_39 = local_t2p_l6031_f937c749e4_26
                        _roots.operands[0].append(value_39)
                        return value_39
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
                    try:
                        value_40 = 0.0
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_40,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l6020_b7742e6d12_0.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell("jsx")
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_45, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l6021_f8e8a29c1d_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l6032_392143a743_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l6032_392143a743_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l6032_392143a743_56
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell("children")
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l6030_af92ac0fac_21
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                with _roots.heap.scope_context:
                                    try:
                                        value_65 = local_t2p_l6029_0ad33225ae_16
                                        value_66 = _Cell(value_65)
                                        value_67 = local_t2p_l6031_f937c749e4_26
                                        value_68 = _Cell(value_67)
                                        value_69 = _Vector([value_66, value_68], 2)
                                        local_t2p_l6033_d3d4feccfe_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_71 = _roots.keep(local_t2p_l6033_d3d4feccfe_69)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell("renderLayers")
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(True)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_62, value_64, value_73, value_74, value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_59, value_60, value_77)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_79 = local_t2p_l6032_392143a743_56
                            value_80 = value_79
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _roots.keep(_Vector([value_55, value_81], 2))
                        local_t2p_l6034_8a60659975_82 = _roots.bind(_Cell(value_82))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l6034_8a60659975_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("")
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(False)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_49, value_51, value_86, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                _roots.operands[0].append(value_89)
                return value_89
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_90)
                return value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_58216____33b3a2d7f2 = False
def fn_resource_0_mjs_t2p_call_58216____33b3a2d7f2(state, local_t2p_l6067_123ebec3e9_0, local_t2p_l6068_372189a4d8_1, local_t2p_l6069_29f07ea5fa_2, local_t2p_l6070_b7ee1bb986_3, local_t2p_l6071_3e049a1d6a_4, local_t2p_l6072_b1b620b779_5):
    "Generated function: fn_resource_0_mjs_t2p_call_58216____33b3a2d7f2"
    global _linked_fn_resource_0_mjs_t2p_call_58216____33b3a2d7f2, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_58216____33b3a2d7f2:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_58216____33b3a2d7f2 = True
    with state._heap.frame(state, (local_t2p_l6067_123ebec3e9_0, local_t2p_l6068_372189a4d8_1, local_t2p_l6069_29f07ea5fa_2, local_t2p_l6070_b7ee1bb986_3, local_t2p_l6071_3e049a1d6a_4, local_t2p_l6072_b1b620b779_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6067_123ebec3e9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6068_372189a4d8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6072_b1b620b779_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6069_29f07ea5fa_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6070_b7ee1bb986_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_58216____de23a85c7c(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_62654____dbf19e9ec4 = False
def fn_resource_0_mjs_t2p_fn_62654____dbf19e9ec4(state, local_t2p_l6522_36c9243cdf_0, local_t2p_l6523_425ce90d16_1, local_t2p_l6524_c07c613ec7_2, local_t2p_l6525_022a7509bd_3, local_t2p_l6526_2564d25af2_4, local_t2p_l6527_aeb4457e06_5, local_t2p_l6528_02c99c3619_6, local_t2p_l6529_7dc311a21f_7, local_t2p_l6530_789115355d_8, local_t2p_l6531_24bcb27197_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_62654____dbf19e9ec4"
    global _linked_fn_resource_0_mjs_t2p_fn_62654____dbf19e9ec4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_62654____dbf19e9ec4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_62654____dbf19e9ec4 = True
    with state._heap.frame(state, (local_t2p_l6522_36c9243cdf_0, local_t2p_l6523_425ce90d16_1, local_t2p_l6524_c07c613ec7_2, local_t2p_l6525_022a7509bd_3, local_t2p_l6526_2564d25af2_4, local_t2p_l6527_aeb4457e06_5, local_t2p_l6528_02c99c3619_6, local_t2p_l6529_7dc311a21f_7, local_t2p_l6530_789115355d_8, local_t2p_l6531_24bcb27197_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l6529_7dc311a21f_7.get()
                        local_t2p_l6532_5973bf3aed_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l6532_5973bf3aed_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l6532_5973bf3aed_11
                    value_14 = value_13.tag
                    value_15 = value_14 == 0
                    value_16 = value_15
                    if not value_15:
                        value_17 = local_t2p_l6532_5973bf3aed_11
                        value_18 = value_17.tag
                        value_19 = value_18 == 1
                        value_16 = value_19
                    if value_16:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_21)
                        value_20 = value_21
                    else:
                        value_22 = local_t2p_l6532_5973bf3aed_11
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("overlay")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_20 = value_25
                    value_26 = _roots.keep(value_20)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_27)
                value_29 = not (value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_32)
                if value_33:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_34 = local_t2p_l6528_02c99c3619_6.get()
                                local_t2p_l6533_872977be08_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l6533_872977be08_34)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l6533_872977be08_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l6533_872977be08_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                with _roots.heap.scope_context:
                                    try:
                                        value_44 = 0.0
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_44,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_46 = local_t2p_l6522_36c9243cdf_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("jsx")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = value_51
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l6522_36c9243cdf_0.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell("Fragment")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_59, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        def value_63():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_64)
                                                    local_t2p_l6534_6010908fc6_64 = value_64
                                                    _roots.scopes[-1].append(local_t2p_l6534_6010908fc6_64)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_66 = local_t2p_l6534_6010908fc6_64
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = _Cell("children")
                                                    _stmt_stack[-1].append(value_68)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_69 = local_t2p_l6529_7dc311a21f_7.get()
                                                                    local_t2p_l6535_b0e6977acf_69 = value_69
                                                                    _roots.scopes[-1].append(local_t2p_l6535_b0e6977acf_69)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_71 = local_t2p_l6535_b0e6977acf_69
                                                                value_72 = value_71.tag
                                                                value_73 = value_72 == 0
                                                                value_74 = value_73
                                                                if not value_73:
                                                                    value_75 = local_t2p_l6535_b0e6977acf_69
                                                                    value_76 = value_75.tag
                                                                    value_77 = value_76 == 1
                                                                    value_74 = value_77
                                                                if value_74:
                                                                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_79)
                                                                    value_78 = value_79
                                                                else:
                                                                    value_80 = local_t2p_l6535_b0e6977acf_69
                                                                    value_81 = _Cell(value_80)
                                                                    _stmt_stack[-1].append(value_81)
                                                                    value_82 = _Cell("fallback")
                                                                    _stmt_stack[-1].append(value_82)
                                                                    value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                                                                    _stmt_stack[-1].append(value_83)
                                                                    value_78 = value_83
                                                                value_84 = _roots.keep(value_78)
                                                            local_t2p_l6536_e4d082f582_84 = value_84
                                                            _roots.scopes[-1].append(local_t2p_l6536_e4d082f582_84)
                                                        value_86 = local_t2p_l6536_e4d082f582_84
                                                        value_87 = value_86.tag
                                                        value_88 = value_87 == 0
                                                        value_89 = value_88
                                                        if not value_88:
                                                            value_90 = local_t2p_l6536_e4d082f582_84
                                                            value_91 = value_90.tag
                                                            value_92 = value_91 == 1
                                                            value_89 = value_92
                                                        if value_89:
                                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                                            _stmt_stack[-1].append(value_94)
                                                            value_93 = value_94
                                                        else:
                                                            value_95 = local_t2p_l6536_e4d082f582_84
                                                            value_93 = value_95
                                                        value_96 = _roots.keep(value_93)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_67, value_68, value_97)
                                                value_99 = local_t2p_l6534_6010908fc6_64
                                                value_100 = value_99
                                            return value_100
                                        value_101 = _roots.keep(value_63())
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _roots.keep(_Vector([value_62, value_102], 2))
                                        local_t2p_l6537_5bdf853459_103 = _roots.bind(_Cell(value_103))
                                    value_105 = _roots.keep(local_t2p_l6537_5bdf853459_103)
                                    value_106 = value_105
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell("")
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(False)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_53, value_55, value_107, value_108, value_109)
                                _stmt_stack[-1].append(value_110)
                                value_43 = value_110
                            else:
                                value_111 = local_t2p_l6533_872977be08_34
                                value_43 = value_111
                            value_112 = _roots.keep(value_43)
                        _roots.operands[0].append(value_112)
                        return value_112
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_113 = 0.0
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_113,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_115 = local_t2p_l6522_36c9243cdf_0.get()
                    _stmt_stack[-1].append(value_115)
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell("jsxs")
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_118, value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = value_120
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_125 = local_t2p_l6522_36c9243cdf_0.get()
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("Fragment")
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_128, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_132)
                                local_t2p_l6538_798d019a84_132 = value_132
                                _roots.scopes[-1].append(local_t2p_l6538_798d019a84_132)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_134 = local_t2p_l6538_798d019a84_132
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell("children")
                                _stmt_stack[-1].append(value_136)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_137():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_138 = 0.0
                                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_138,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_140 = local_t2p_l6522_36c9243cdf_0.get()
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = _Cell(value_140)
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = _Cell(value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = _Cell("jsx")
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_143, value_144)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = value_145
                                            return value_146
                                        value_147 = _roots.keep(value_137())
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        def value_151():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_152 = local_t2p_l6530_789115355d_8.get()
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = _Cell(value_152)
                                                    _stmt_stack[-1].append(value_153)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_154 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                            _stmt_stack[-1].append(value_154)
                                                            local_t2p_l6539_507c36c799_154 = value_154
                                                            _roots.scopes[-1].append(local_t2p_l6539_507c36c799_154)
                                                        with _roots.heap.statement_context:
                                                            value_156 = local_t2p_l6539_507c36c799_154
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = _Cell("data-plugin")
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = local_t2p_l6531_24bcb27197_9.get()
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = _Cell(value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_157, value_158, value_160)
                                                        with _roots.heap.statement_context:
                                                            value_162 = local_t2p_l6539_507c36c799_154
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = _Cell("data-chain-overlay-fallback")
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = local_t2p_l6527_aeb4457e06_5.get()
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = _Cell(value_165)
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_163, value_164, value_166)
                                                        with _roots.heap.statement_context:
                                                            value_168 = local_t2p_l6539_507c36c799_154
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = _Cell("style")
                                                            _stmt_stack[-1].append(value_170)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                    _stmt_stack[-1].append(value_171)
                                                                    local_t2p_l6540_5fca83cdcb_171 = value_171
                                                                    _roots.scopes[-1].append(local_t2p_l6540_5fca83cdcb_171)
                                                                with _roots.heap.statement_context:
                                                                    value_173 = local_t2p_l6540_5fca83cdcb_171
                                                                    value_174 = _Cell(value_173)
                                                                    _stmt_stack[-1].append(value_174)
                                                                    value_175 = _Cell("display")
                                                                    _stmt_stack[-1].append(value_175)
                                                                    value_176 = local_t2p_l6528_02c99c3619_6.get()
                                                                    _stmt_stack[-1].append(value_176)
                                                                    value_177 = _Cell(value_176)
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                                                    _stmt_stack[-1].append(value_178)
                                                                    value_179 = _Cell(value_178)
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_177, value_179)
                                                                    value_181 = value_180
                                                                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_181,))
                                                                    _stmt_stack[-1].append(value_182)
                                                                    value_183 = _Cell(value_182)
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_183)
                                                                    if value_184:
                                                                        value_186 = "contents"
                                                                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_186,))
                                                                        _stmt_stack[-1].append(value_187)
                                                                        value_185 = value_187
                                                                    else:
                                                                        value_188 = "none"
                                                                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_188,))
                                                                        _stmt_stack[-1].append(value_189)
                                                                        value_185 = value_189
                                                                    value_190 = _Cell(value_185)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_174, value_175, value_190)
                                                                value_192 = local_t2p_l6540_5fca83cdcb_171
                                                                value_193 = value_192
                                                            value_194 = _Cell(value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_169, value_170, value_194)
                                                        with _roots.heap.statement_context:
                                                            value_196 = local_t2p_l6539_507c36c799_154
                                                            value_197 = _Cell(value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = _Cell("children")
                                                            _stmt_stack[-1].append(value_198)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_199 = local_t2p_l6529_7dc311a21f_7.get()
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = _Cell("fallback")
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_200, value_201)
                                                                    _stmt_stack[-1].append(value_202)
                                                                    local_t2p_l6541_f30035942f_202 = value_202
                                                                    _roots.scopes[-1].append(local_t2p_l6541_f30035942f_202)
                                                                value_204 = local_t2p_l6541_f30035942f_202
                                                                value_205 = value_204.tag
                                                                value_206 = value_205 == 0
                                                                value_207 = value_206
                                                                if not value_206:
                                                                    value_208 = local_t2p_l6541_f30035942f_202
                                                                    value_209 = value_208.tag
                                                                    value_210 = value_209 == 1
                                                                    value_207 = value_210
                                                                if value_207:
                                                                    value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                                                    _stmt_stack[-1].append(value_212)
                                                                    value_211 = value_212
                                                                else:
                                                                    value_213 = local_t2p_l6541_f30035942f_202
                                                                    value_211 = value_213
                                                                value_214 = _roots.keep(value_211)
                                                            value_215 = _Cell(value_214)
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_197, value_198, value_215)
                                                        value_217 = local_t2p_l6539_507c36c799_154
                                                        value_218 = value_217
                                                    value_219 = _Cell(value_218)
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _roots.keep(_Vector([value_153, value_219], 2))
                                                    local_t2p_l6542_f77df8c19f_220 = _roots.bind(_Cell(value_220))
                                                value_222 = _roots.keep(local_t2p_l6542_f77df8c19f_220)
                                                value_223 = value_222
                                            return value_223
                                        value_224 = _roots.keep(value_151())
                                        value_225 = _Cell(value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell("")
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _Cell(False)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_148, value_150, value_225, value_226, value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = local_t2p_l6528_02c99c3619_6.get()
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = _roots.keep(_Vector([value_229, value_231], 2))
                                        local_t2p_l6543_df3091c911_232 = _roots.bind(_Cell(value_232))
                                    value_234 = _roots.keep(local_t2p_l6543_df3091c911_232)
                                    value_235 = value_234
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_135, value_136, value_238)
                            value_240 = local_t2p_l6538_798d019a84_132
                            value_241 = value_240
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _roots.keep(_Vector([value_131, value_242], 2))
                        local_t2p_l6544_dfd4a1af93_243 = _roots.bind(_Cell(value_243))
                    value_245 = _roots.keep(local_t2p_l6544_dfd4a1af93_243)
                    value_246 = value_245
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell("")
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(False)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_122, value_124, value_247, value_248, value_249)
                _stmt_stack[-1].append(value_250)
                _roots.operands[0].append(value_250)
                return value_250
            try:
                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_251)
                return value_251
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_63100____d048edea49 = False
def fn_resource_0_mjs_t2p_fn_63100____d048edea49(state, local_t2p_l6577_fe0e790d29_0, local_t2p_l6578_64da6bcb1f_1, local_t2p_l6579_edcdf1aa47_2, local_t2p_l6580_abadde4e66_3, local_t2p_l6581_ca580b8a50_4, local_t2p_l6582_7c95d7aaa4_5, local_t2p_l6583_82491d4dbb_6, local_t2p_l6584_628556d803_7, local_t2p_l6585_293a58fd80_8, local_t2p_l6586_ce8f251851_9, local_t2p_l6587_075d050cd2_10, local_t2p_l6588_818978047c_11, local_t2p_l6589_f318f09800_12):
    "Generated function: fn_resource_0_mjs_t2p_fn_63100____d048edea49"
    global _linked_fn_resource_0_mjs_t2p_fn_63100____d048edea49, unit_3d0c4d3b503e, unit_4c2ce7d21b60, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_63100____d048edea49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_63100____d048edea49 = True
    with state._heap.frame(state, (local_t2p_l6577_fe0e790d29_0, local_t2p_l6578_64da6bcb1f_1, local_t2p_l6579_edcdf1aa47_2, local_t2p_l6580_abadde4e66_3, local_t2p_l6581_ca580b8a50_4, local_t2p_l6582_7c95d7aaa4_5, local_t2p_l6583_82491d4dbb_6, local_t2p_l6584_628556d803_7, local_t2p_l6585_293a58fd80_8, local_t2p_l6586_ce8f251851_9, local_t2p_l6587_075d050cd2_10, local_t2p_l6588_818978047c_11, local_t2p_l6589_f318f09800_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l6589_f318f09800_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l6590_94472228ee_16 = value_16
                _roots.scopes[-1].append(local_t2p_l6590_94472228ee_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l6590_94472228ee_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("ownerProps")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l6591_739bb4fd24_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("host")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l6592_29aec3d64d_25 = value_25
                _roots.scopes[-1].append(local_t2p_l6592_29aec3d64d_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("entry")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l6593_c67825b18c_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l6592_29aec3d64d_25
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6580_abadde4e66_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = _Vector([], 0)
                        local_t2p_l6594_027d0df1e8_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l6594_027d0df1e8_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("useHost")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_36, value_38, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = 0.0
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_49,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l6577_fe0e790d29_0.get()
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell("useSyncExternalStore")
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_54, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(1.0)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("fn=>host.subscribe(`root`,fn)")
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(False)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(True)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l6592_29aec3d64d_25
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        def value_68(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_63186____f3b15fb950(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_69 = capture0.get()
                                value_70 = _Cell(value_69)
                                return value_68(value_70)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_63186____f3b15fb950, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_63186____f3b15fb950), (state, capture0,))
                        value_71 = _roots.keep(value_68(value_67))
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_61, value_62, value_63, value_64, value_65, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(0.0)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("()=>host.getVersion(`root`)")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(True)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l6592_29aec3d64d_25
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        def value_82(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_63216____742ec65155(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_83 = capture0.get()
                                value_84 = _Cell(value_83)
                                return value_82(value_84)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_63216____742ec65155, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_63216____742ec65155), (state, capture0,))
                        value_85 = _roots.keep(value_82(value_81))
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_75, value_76, value_77, value_78, value_79, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _roots.keep(_Vector([value_74, value_88], 2))
                        local_t2p_l6595_8678eb5482_89 = _roots.bind(_Cell(value_89))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = _roots.keep(local_t2p_l6595_8678eb5482_89)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(False)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_58, value_60, value_93, value_94, value_95)
                _stmt_stack[-1].append(value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l6581_ca580b8a50_4.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l6592_29aec3d64d_25
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("locale")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_106, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _roots.keep(_Vector([value_109], 1))
                        local_t2p_l6596_6e1da24ad8_110 = _roots.bind(_Cell(value_110))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l6596_6e1da24ad8_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("useLocaleRevision")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_100, value_102, value_114, value_115, value_116)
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
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l6593_c67825b18c_29.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l6592_29aec3d64d_25
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        local_t2p_l6597_bb15a0688e_122 = value_122
                        _roots.scopes[-1].append(local_t2p_l6597_bb15a0688e_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l6597_bb15a0688e_122
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = "entriesOfSlot"
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_125, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l6598_7f24c9b15b_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l6598_7f24c9b15b_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l6597_bb15a0688e_122
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l6598_7f24c9b15b_129
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_132, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l6599_315fffee87_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l6599_315fffee87_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_137 = local_t2p_l6599_315fffee87_135
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = local_t2p_l6597_bb15a0688e_122
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = local_t2p_l6598_7f24c9b15b_129
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    with _roots.heap.scope_context:
                        try:
                            value_143 = "root"
                            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_143,))
                            value_145 = _Cell(value_144)
                            value_146 = _Vector([value_145], 1)
                            local_t2p_l6600_c3925d6da4_146 = _roots.bind(_Cell(value_146))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_148 = _roots.keep(local_t2p_l6600_c3925d6da4_146)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_138, value_140, value_142, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = 0.0
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_154,))
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_153, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l6593_c67825b18c_29.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_163)
                value_165 = not (value_164)
                value_166 = value_165
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_166,))
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_168)
                if value_169:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l6592_29aec3d64d_25
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                                _stmt_stack[-1].append(value_172)
                                local_t2p_l6601_11b1616e90_172 = value_172
                                _roots.scopes[-1].append(local_t2p_l6601_11b1616e90_172)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_174 = local_t2p_l6601_11b1616e90_172
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = "entriesOf"
                                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_176,))
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_175, value_178)
                                _stmt_stack[-1].append(value_179)
                                local_t2p_l6602_7d6cf6ec0c_179 = value_179
                                _roots.scopes[-1].append(local_t2p_l6602_7d6cf6ec0c_179)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_181 = local_t2p_l6601_11b1616e90_172
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = local_t2p_l6602_7d6cf6ec0c_179
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_182, value_184)
                                _stmt_stack[-1].append(value_185)
                                local_t2p_l6603_6a3c30d62e_185 = value_185
                                _roots.scopes[-1].append(local_t2p_l6603_6a3c30d62e_185)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_187 = local_t2p_l6603_6a3c30d62e_185
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = local_t2p_l6601_11b1616e90_172
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = local_t2p_l6602_7d6cf6ec0c_179
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            with _roots.heap.scope_context:
                                try:
                                    value_193 = "root"
                                    value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_193,))
                                    value_195 = _Cell(value_194)
                                    value_196 = _Vector([value_195], 1)
                                    local_t2p_l6604_535c4ad1ca_196 = _roots.bind(_Cell(value_196))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_198 = _roots.keep(local_t2p_l6604_535c4ad1ca_196)
                                value_199 = value_198
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_188, value_190, value_192, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = value_201
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell("length")
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_203, value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = 0.0
                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_207,))
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell("Gt")
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsRelational_357403____dadea94a1a(state, value_206, value_209, value_210)
                        value_212 = value_211
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_212,))
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_214)
                        if value_215:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_216 = 0.0
                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_216,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_218 = local_t2p_l6578_64da6bcb1f_1.get()
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell("jsx")
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_221, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = value_223
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_226)
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_228 = "div"
                                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_228,))
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        def value_231():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_232)
                                                    local_t2p_l6605_5e0f8fdbf0_232 = value_232
                                                    _roots.scopes[-1].append(local_t2p_l6605_5e0f8fdbf0_232)
                                                with _roots.heap.statement_context:
                                                    value_234 = local_t2p_l6605_5e0f8fdbf0_232
                                                    value_235 = _Cell(value_234)
                                                    _stmt_stack[-1].append(value_235)
                                                    value_236 = _Cell("data-plugin")
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = ""
                                                    value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_237,))
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = _Cell(value_238)
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_235, value_236, value_239)
                                                with _roots.heap.statement_context:
                                                    value_241 = local_t2p_l6605_5e0f8fdbf0_232
                                                    value_242 = _Cell(value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = _Cell("data-slot-error")
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = "root"
                                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_244,))
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _Cell(value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_242, value_243, value_246)
                                                value_248 = local_t2p_l6605_5e0f8fdbf0_232
                                                value_249 = value_248
                                            return value_249
                                        value_250 = _roots.keep(value_231())
                                        value_251 = _Cell(value_250)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = _roots.keep(_Vector([value_230, value_251], 2))
                                        local_t2p_l6606_aa83c08f5a_252 = _roots.bind(_Cell(value_252))
                                    value_254 = _roots.keep(local_t2p_l6606_aa83c08f5a_252)
                                    value_255 = value_254
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = _Cell("")
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(False)
                                _stmt_stack[-1].append(value_258)
                                value_259 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_225, value_227, value_256, value_257, value_258)
                                _stmt_stack[-1].append(value_259)
                                raise _Return(value_259)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_260 = local_t2p_l6579_edcdf1aa47_2.get()
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        with _roots.heap.scope_context:
                            try:
                                value_264 = "renderSlot('root') before any 'root' registration (boot order)"
                                value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_264,))
                                value_266 = _Cell(value_265)
                                value_267 = _Vector([value_266], 1)
                                local_t2p_l6607_193a618702_267 = _roots.bind(_Cell(value_267))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_269 = _roots.keep(local_t2p_l6607_193a618702_267)
                            value_270 = value_269
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_263, value_271)
                        _stmt_stack[-1].append(value_272)
                        raise _Thrown("_exception_1aae260824799b", value_272, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_273 = 0.0
                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_273,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_275 = local_t2p_l6578_64da6bcb1f_1.get()
                    _stmt_stack[-1].append(value_275)
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276)
                    _stmt_stack[-1].append(value_277)
                    value_278 = _Cell(value_277)
                    _stmt_stack[-1].append(value_278)
                    value_279 = _Cell("jsx")
                    _stmt_stack[-1].append(value_279)
                    value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_278, value_279)
                    _stmt_stack[-1].append(value_280)
                    value_281 = value_280
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_285 = "div"
                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_285,))
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_288 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_288)
                                local_t2p_l6608_19dc96d70e_288 = value_288
                                _roots.scopes[-1].append(local_t2p_l6608_19dc96d70e_288)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_290 = local_t2p_l6608_19dc96d70e_288
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell("data-plugin")
                                _stmt_stack[-1].append(value_292)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_293 = local_t2p_l6593_c67825b18c_29.get()
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_294)
                                        _stmt_stack[-1].append(value_295)
                                        value_296 = _Cell(value_295)
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _Cell("module")
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_296, value_297)
                                        _stmt_stack[-1].append(value_298)
                                        local_t2p_l6609_caeaa03b76_298 = value_298
                                        _roots.scopes[-1].append(local_t2p_l6609_caeaa03b76_298)
                                    value_300 = local_t2p_l6609_caeaa03b76_298
                                    value_301 = value_300.tag
                                    value_302 = value_301 == 0
                                    value_303 = value_302
                                    if not value_302:
                                        value_304 = local_t2p_l6609_caeaa03b76_298
                                        value_305 = value_304.tag
                                        value_306 = value_305 == 1
                                        value_303 = value_306
                                    if value_303:
                                        value_308 = ""
                                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_308,))
                                        _stmt_stack[-1].append(value_309)
                                        value_307 = value_309
                                    else:
                                        value_310 = local_t2p_l6609_caeaa03b76_298
                                        value_307 = value_310
                                    value_311 = _roots.keep(value_307)
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_291, value_292, value_312)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_314 = local_t2p_l6608_19dc96d70e_288
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell("data-slot")
                                _stmt_stack[-1].append(value_316)
                                value_317 = "root"
                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_317,))
                                _stmt_stack[-1].append(value_318)
                                value_319 = _Cell(value_318)
                                _stmt_stack[-1].append(value_319)
                                value_320 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_315, value_316, value_319)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_321 = local_t2p_l6608_19dc96d70e_288
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell("style")
                                _stmt_stack[-1].append(value_323)
                                value_324 = local_t2p_l6583_82491d4dbb_6.get()
                                _stmt_stack[-1].append(value_324)
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_322, value_323, value_327)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_329 = local_t2p_l6608_19dc96d70e_288
                                value_330 = _Cell(value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = _Cell("children")
                                _stmt_stack[-1].append(value_331)
                                with _roots.heap.scope_context:
                                    try:
                                        value_332 = 0.0
                                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_332,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_334 = local_t2p_l6578_64da6bcb1f_1.get()
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = _Cell(value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell("jsx")
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_337, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = value_339
                                value_341 = _Cell(value_340)
                                _stmt_stack[-1].append(value_341)
                                value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_342)
                                value_343 = _Cell(value_342)
                                _stmt_stack[-1].append(value_343)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_344 = local_t2p_l6584_628556d803_7.get()
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _Cell(value_344)
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = _Cell(value_346)
                                        _stmt_stack[-1].append(value_347)
                                        def value_348():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_349 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_349)
                                                    local_t2p_l6610_9a07cbf52f_349 = value_349
                                                    _roots.scopes[-1].append(local_t2p_l6610_9a07cbf52f_349)
                                                with _roots.heap.statement_context:
                                                    value_351 = local_t2p_l6610_9a07cbf52f_349
                                                    value_352 = _Cell(value_351)
                                                    _stmt_stack[-1].append(value_352)
                                                    value_353 = _Cell("entry")
                                                    _stmt_stack[-1].append(value_353)
                                                    value_354 = local_t2p_l6593_c67825b18c_29.get()
                                                    _stmt_stack[-1].append(value_354)
                                                    value_355 = _Cell(value_354)
                                                    _stmt_stack[-1].append(value_355)
                                                    value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = _Cell(value_356)
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_352, value_353, value_357)
                                                with _roots.heap.statement_context:
                                                    value_359 = local_t2p_l6610_9a07cbf52f_349
                                                    value_360 = _Cell(value_359)
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = _Cell("ownerProps")
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = local_t2p_l6591_739bb4fd24_21.get()
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_360, value_361, value_363)
                                                value_365 = local_t2p_l6610_9a07cbf52f_349
                                                value_366 = value_365
                                            return value_366
                                        value_367 = _roots.keep(value_348())
                                        value_368 = _Cell(value_367)
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = local_t2p_l6582_7c95d7aaa4_5.get()
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = _Cell(value_369)
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = _Cell(value_371)
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_373)
                                        value_374 = _Cell(value_373)
                                        _stmt_stack[-1].append(value_374)
                                        def value_375():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_376 = local_t2p_l6593_c67825b18c_29.get()
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = _Cell(value_376)
                                                    _stmt_stack[-1].append(value_377)
                                                    value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(value_378)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = _roots.keep(_Vector([value_379], 1))
                                                    local_t2p_l6611_e902162309_380 = _roots.bind(_Cell(value_380))
                                                value_382 = _roots.keep(local_t2p_l6611_e902162309_380)
                                                value_383 = value_382
                                            return value_383
                                        value_384 = _roots.keep(value_375())
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = _Cell("entryKeyOf")
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _Cell(True)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_372, value_374, value_385, value_386, value_387)
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = _roots.keep(_Vector([value_347, value_368, value_389], 3))
                                        local_t2p_l6612_588c408449_390 = _roots.bind(_Cell(value_390))
                                    value_392 = _roots.keep(local_t2p_l6612_588c408449_390)
                                    value_393 = value_392
                                value_394 = _Cell(value_393)
                                _stmt_stack[-1].append(value_394)
                                value_395 = _Cell("")
                                _stmt_stack[-1].append(value_395)
                                value_396 = _Cell(False)
                                _stmt_stack[-1].append(value_396)
                                value_397 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_341, value_343, value_394, value_395, value_396)
                                _stmt_stack[-1].append(value_397)
                                value_398 = _Cell(value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_330, value_331, value_398)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_400 = local_t2p_l6608_19dc96d70e_288
                            value_401 = value_400
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _roots.keep(_Vector([value_287, value_402], 2))
                        local_t2p_l6613_2aa09bbf27_403 = _roots.bind(_Cell(value_403))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_405 = _roots.keep(local_t2p_l6613_2aa09bbf27_403)
                    value_406 = value_405
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell("")
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell(False)
                _stmt_stack[-1].append(value_409)
                value_410 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_282, value_284, value_407, value_408, value_409)
                _stmt_stack[-1].append(value_410)
                raise _Return(value_410)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_411)
                raise _Return(value_411)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_77361____94c804ef69 = False
def fn_resource_0_mjs_t2p_call_77361____94c804ef69(state, local_t2p_l6945_c5bc2759b8_0, local_t2p_l6946_6f4cff8fc8_1, local_t2p_l6947_fc52ab0661_2, local_t2p_l6948_26cf595b48_3, local_t2p_l6949_baf8406556_4):
    "Generated function: fn_resource_0_mjs_t2p_call_77361____94c804ef69"
    global _linked_fn_resource_0_mjs_t2p_call_77361____94c804ef69, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_77361____94c804ef69:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_77361____94c804ef69 = True
    with state._heap.frame(state, (local_t2p_l6945_c5bc2759b8_0, local_t2p_l6946_6f4cff8fc8_1, local_t2p_l6947_fc52ab0661_2, local_t2p_l6948_26cf595b48_3, local_t2p_l6949_baf8406556_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6945_c5bc2759b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6949_baf8406556_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6946_6f4cff8fc8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6947_fc52ab0661_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_77361____894fdc669f(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_fn_78000____9de40891ba = False
def fn_resource_0_mjs_t2p_fn_78000____9de40891ba(state, local_t2p_l7091_4fa5cae30f_0, local_t2p_l7092_bf8075068c_1, local_t2p_l7093_062dc24d80_2, local_t2p_l7094_4017ea7fe7_3, local_t2p_l7095_908c5921b0_4, local_t2p_l7096_753c1dbaf3_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_78000____9de40891ba"
    global _linked_fn_resource_0_mjs_t2p_fn_78000____9de40891ba, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_fn_78000____9de40891ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_fn_78000____9de40891ba = True
    with state._heap.frame(state, (local_t2p_l7091_4fa5cae30f_0, local_t2p_l7092_bf8075068c_1, local_t2p_l7093_062dc24d80_2, local_t2p_l7094_4017ea7fe7_3, local_t2p_l7095_908c5921b0_4, local_t2p_l7096_753c1dbaf3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("view")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7097_a15ae886d2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7097_a15ae886d2_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7097_a15ae886d2_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7091_4fa5cae30f_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("defaultView")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_19 = local_t2p_l7097_a15ae886d2_9
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l7098_55c3d76733_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l7098_55c3d76733_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l7098_55c3d76733_21
                    value_24 = value_23.tag
                    value_25 = value_24 == 0
                    value_26 = value_25
                    if not value_25:
                        value_27 = local_t2p_l7098_55c3d76733_21
                        value_28 = value_27.tag
                        value_29 = value_28 == 1
                        value_26 = value_29
                    if value_26:
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_31)
                        value_30 = value_31
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_32 = local_t2p_l7098_55c3d76733_21
                                local_t2p_l7099_80cd15b541_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l7099_80cd15b541_32)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l7099_80cd15b541_32
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = "addEventListener"
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_36,))
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_35, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l7100_728d0f23f4_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l7100_728d0f23f4_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l7099_80cd15b541_32
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l7100_728d0f23f4_39
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_42, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l7101_388cd65f61_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l7101_388cd65f61_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = local_t2p_l7101_388cd65f61_45
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l7099_80cd15b541_32
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l7100_728d0f23f4_39
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = "resize"
                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_53,))
                                    value_55 = _Cell(value_54)
                                    value_56 = local_t2p_l7096_753c1dbaf3_5.get()
                                    value_57 = _Cell(value_56)
                                    value_58 = _Vector([value_55, value_57], 2)
                                    local_t2p_l7102_27c628d871_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l7102_27c628d871_58)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_48, value_50, value_52, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = value_63
                        value_30 = value_64
                    value_65 = _roots.keep(value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = _Cell("")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(0.0)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("()=>{view?.removeEventListener(`resize`,listener)}")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l7096_753c1dbaf3_5.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l7097_a15ae886d2_9
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_78096____2a770d0ae8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _storage._copy_1aae260824799b(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture1.get()
                        value_80 = _Cell(value_79)
                        return value_75(value_78, value_80)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_78096____2a770d0ae8, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_78096____2a770d0ae8), (state, capture0, capture1,))
                value_81 = _roots.keep(value_75(value_72, value_74))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_66, value_67, value_68, value_69, value_70, value_82)
                _stmt_stack[-1].append(value_83)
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

_linked_fn_resource_0_mjs_t2p_call_84931____beb506230f = False
def fn_resource_0_mjs_t2p_call_84931____beb506230f(state, local_t2p_l7282_6e10849818_0, local_t2p_l7283_af4ad8eb8f_1, local_t2p_l7284_54bf158d98_2, local_t2p_l7285_47d0a6143a_3, local_t2p_l7286_dc2e2e7bf1_4, local_t2p_l7287_bba289ad9e_5, local_t2p_l7288_0455cc20a2_6):
    "Generated function: fn_resource_0_mjs_t2p_call_84931____beb506230f"
    global _linked_fn_resource_0_mjs_t2p_call_84931____beb506230f, unit_48257737a064
    if not _linked_fn_resource_0_mjs_t2p_call_84931____beb506230f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        _linked_fn_resource_0_mjs_t2p_call_84931____beb506230f = True
    with state._heap.frame(state, (local_t2p_l7282_6e10849818_0, local_t2p_l7283_af4ad8eb8f_1, local_t2p_l7284_54bf158d98_2, local_t2p_l7285_47d0a6143a_3, local_t2p_l7286_dc2e2e7bf1_4, local_t2p_l7287_bba289ad9e_5, local_t2p_l7288_0455cc20a2_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7282_6e10849818_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7283_af4ad8eb8f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7284_54bf158d98_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7288_0455cc20a2_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7285_47d0a6143a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7286_dc2e2e7bf1_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_84931____63dee3431a(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_86829____6b294f2103 = False
def fn_resource_0_mjs_t2p_call_86829____6b294f2103(state, local_t2p_l7418_76129464d7_0, local_t2p_l7419_6b7430a388_1, local_t2p_l7420_ace4a7eed5_2, local_t2p_l7421_fdc8d6c993_3, local_t2p_l7422_dcc7cfabf7_4, local_t2p_l7423_c61bc54d61_5, local_t2p_l7424_d7ee11a0b2_6):
    "Generated function: fn_resource_0_mjs_t2p_call_86829____6b294f2103"
    global _linked_fn_resource_0_mjs_t2p_call_86829____6b294f2103, unit_891d62c5f64a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_86829____6b294f2103:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_86829____6b294f2103 = True
    with state._heap.frame(state, (local_t2p_l7418_76129464d7_0, local_t2p_l7419_6b7430a388_1, local_t2p_l7420_ace4a7eed5_2, local_t2p_l7421_fdc8d6c993_3, local_t2p_l7422_dcc7cfabf7_4, local_t2p_l7423_c61bc54d61_5, local_t2p_l7424_d7ee11a0b2_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7418_76129464d7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7419_6b7430a388_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7420_ace4a7eed5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7424_d7ee11a0b2_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7421_fdc8d6c993_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7422_dcc7cfabf7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7423_c61bc54d61_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7424_d7ee11a0b2_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_86829____7d570a4fa6(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_call_22244____172681a1be = False
def fn_resource_0_mjs_t2p_call_22244____172681a1be(state, local_t2p_l7524_05c0d23a84_0, local_t2p_l7525_46b5289266_1, local_t2p_l7526_4eca7fbd68_2, local_t2p_l7527_18a293ab03_3, local_t2p_l7528_754334cf55_4, local_t2p_l7529_1f0f71b7c8_5, local_t2p_l7530_978633f8ad_6, local_t2p_l7531_c40569b22b_7):
    "Generated function: fn_resource_0_mjs_t2p_call_22244____172681a1be"
    global _linked_fn_resource_0_mjs_t2p_call_22244____172681a1be, unit_0f7ae018257e
    if not _linked_fn_resource_0_mjs_t2p_call_22244____172681a1be:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        _linked_fn_resource_0_mjs_t2p_call_22244____172681a1be = True
    with state._heap.frame(state, (local_t2p_l7524_05c0d23a84_0, local_t2p_l7525_46b5289266_1, local_t2p_l7526_4eca7fbd68_2, local_t2p_l7527_18a293ab03_3, local_t2p_l7528_754334cf55_4, local_t2p_l7529_1f0f71b7c8_5, local_t2p_l7530_978633f8ad_6, local_t2p_l7531_c40569b22b_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7524_05c0d23a84_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7525_46b5289266_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7526_4eca7fbd68_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7527_18a293ab03_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7531_c40569b22b_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7528_754334cf55_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7529_1f0f71b7c8_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7530_978633f8ad_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_22244____fcb3ed22b9(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24)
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

_linked_fn_resource_0_mjs_t2p_fn_21905____52ba0435b8 = False
def fn_resource_0_mjs_t2p_fn_21905____52ba0435b8(state, local_t2p_l7532_97cddaf76d_0, local_t2p_l7533_c85469dd63_1, local_t2p_l7534_d2f04731a0_2, local_t2p_l7535_87d6ff9dd5_3, local_t2p_l7536_fc5bcfc55d_4, local_t2p_l7537_c09366467d_5, local_t2p_l7538_09068f222c_6, local_t2p_l7539_26cf548643_7, local_t2p_l7540_d264b35c9f_8, local_t2p_l7541_f78df1d9e1_9, local_t2p_l7542_620dc9c033_10):
    "Generated function: fn_resource_0_mjs_t2p_fn_21905____52ba0435b8"
    global _linked_fn_resource_0_mjs_t2p_fn_21905____52ba0435b8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_891d62c5f64a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_21905____52ba0435b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_21905____52ba0435b8 = True
    with state._heap.frame(state, (local_t2p_l7532_97cddaf76d_0, local_t2p_l7533_c85469dd63_1, local_t2p_l7534_d2f04731a0_2, local_t2p_l7535_87d6ff9dd5_3, local_t2p_l7536_fc5bcfc55d_4, local_t2p_l7537_c09366467d_5, local_t2p_l7538_09068f222c_6, local_t2p_l7539_26cf548643_7, local_t2p_l7540_d264b35c9f_8, local_t2p_l7541_f78df1d9e1_9, local_t2p_l7542_620dc9c033_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("value")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l7543_de44112b3a_14 = value_14
                _roots.scopes[-1].append(local_t2p_l7543_de44112b3a_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l7543_de44112b3a_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("_useState")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l7544_0c1cdd0e88_23 = value_23
                _roots.scopes[-1].append(local_t2p_l7544_0c1cdd0e88_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l7544_0c1cdd0e88_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("inst")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l7545_ba1d1e7a9b_32 = value_32
                _roots.scopes[-1].append(local_t2p_l7545_ba1d1e7a9b_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l7545_ba1d1e7a9b_32
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("forceUpdate")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l7546_90cad1237d_41 = value_41
                _roots.scopes[-1].append(local_t2p_l7546_90cad1237d_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l7546_90cad1237d_41
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l7543_de44112b3a_14
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7542_620dc9c033_10.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                with _roots.heap.scope_context:
                    try:
                        value_54 = _Vector([], 0)
                        local_t2p_l7547_0975c0fde2_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l7547_0975c0fde2_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("getSnapshot")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_51, value_53, value_58, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_49, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l7544_0c1cdd0e88_23
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l7532_97cddaf76d_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l7548_d3e9f31316_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l7548_d3e9f31316_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l7548_d3e9f31316_72
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("inst")
                                _stmt_stack[-1].append(value_76)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l7549_a0d56f7ba7_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l7549_a0d56f7ba7_77)
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l7549_a0d56f7ba7_77
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell("value")
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = local_t2p_l7543_de44112b3a_14
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_80, value_81, value_85)
                                    with _roots.heap.statement_context:
                                        value_87 = local_t2p_l7549_a0d56f7ba7_77
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell("getSnapshot")
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l7542_620dc9c033_10.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_88, value_89, value_91)
                                    value_93 = local_t2p_l7549_a0d56f7ba7_77
                                    value_94 = value_93
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_75, value_76, value_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_97 = local_t2p_l7548_d3e9f31316_72
                            value_98 = value_97
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _roots.keep(_Vector([value_99], 1))
                        local_t2p_l7550_a4fb91ad9d_100 = _roots.bind(_Cell(value_100))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l7550_a4fb91ad9d_100)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("useState")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_69, value_71, value_104, value_105, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_65, value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l7545_ba1d1e7a9b_32
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l7544_0c1cdd0e88_23
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = 0.0
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_116,))
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_115, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("inst")
                _stmt_stack[-1].append(value_121)
                value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_120, value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_111, value_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_125 = local_t2p_l7546_90cad1237d_41
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l7544_0c1cdd0e88_23
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = 1.0
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_131,))
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_130, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_126, value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l7534_d2f04731a0_2.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_143 = _Cell("")
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(0.0)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell("function(){inst.value=value;inst.getSnapshot=getSnapshot;checkIfSnapshotChanged(inst)&&forceUpdate({inst})}")
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(True)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(True)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l7542_620dc9c033_10.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l7543_de44112b3a_14
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l7545_ba1d1e7a9b_32
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l7546_90cad1237d_41
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l7536_fc5bcfc55d_4.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        def value_158(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5, argument6, argument7, argument8):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_22095____f883d871d3(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                            def clone():
                                value_159 = capture0.get()
                                value_160 = _storage._copy_1aae260824799b(value_159, True)
                                value_161 = _Cell(value_160)
                                value_162 = capture1.get()
                                value_163 = _Cell(value_162)
                                value_164 = capture2.get()
                                value_165 = _Cell(value_164)
                                value_166 = capture3.get()
                                value_167 = _Cell(value_166)
                                value_168 = capture4.get()
                                value_169 = _Cell(value_168)
                                return value_158(value_161, value_163, value_165, value_167, value_169)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_22095____f883d871d3, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_22095____f883d871d3), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_170 = _roots.keep(value_158(value_149, value_151, value_153, value_155, value_157))
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_143, value_144, value_145, value_146, value_147, value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_174 = local_t2p_l7541_f78df1d9e1_9.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = local_t2p_l7543_de44112b3a_14
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l7542_620dc9c033_10.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _roots.keep(_Vector([value_175, value_179, value_181], 3))
                                local_t2p_l7551_b11c2b7c32_182 = _roots.bind(_Cell(value_182))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_184 = _roots.keep(local_t2p_l7551_b11c2b7c32_182)
                            value_185 = value_184
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _roots.keep(_Vector([value_173, value_188], 2))
                        local_t2p_l7552_9b52f11871_189 = _roots.bind(_Cell(value_189))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = _roots.keep(local_t2p_l7552_9b52f11871_189)
                    value_192 = value_191
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("useLayoutEffect")
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(True)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_140, value_142, value_193, value_194, value_195)
                _stmt_stack[-1].append(value_196)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_197 = local_t2p_l7533_c85469dd63_1.get()
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_203 = _Cell("")
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(0.0)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell("function(){checkIfSnapshotChanged(inst)&&forceUpdate({inst});return subscribe(function(){checkIfSnapshotChanged(inst)&&forceUpdate({inst})})}")
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(True)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(True)
                        _stmt_stack[-1].append(value_207)
                        value_208 = local_t2p_l7541_f78df1d9e1_9.get()
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = local_t2p_l7545_ba1d1e7a9b_32
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l7546_90cad1237d_41
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l7536_fc5bcfc55d_4.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        def value_216(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return fn_resource_0_mjs_t2p_call_22244____172681a1be(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_217 = capture0.get()
                                value_218 = _storage._copy_1aae260824799b(value_217, True)
                                value_219 = _Cell(value_218)
                                value_220 = capture1.get()
                                value_221 = _Cell(value_220)
                                value_222 = capture2.get()
                                value_223 = _Cell(value_222)
                                value_224 = capture3.get()
                                value_225 = _Cell(value_224)
                                return value_216(value_219, value_221, value_223, value_225)
                            return _Function(fn_resource_0_mjs_t2p_call_22244____172681a1be, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_22244____172681a1be), (state, capture0, capture1, capture2, capture3,))
                        value_226 = _roots.keep(value_216(value_209, value_211, value_213, value_215))
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_203, value_204, value_205, value_206, value_207, value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        with _roots.heap.scope_context:
                            try:
                                value_230 = local_t2p_l7541_f78df1d9e1_9.get()
                                value_231 = _Cell(value_230)
                                value_232 = _Vector([value_231], 1)
                                local_t2p_l7553_faba483053_232 = _roots.bind(_Cell(value_232))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_234 = _roots.keep(local_t2p_l7553_faba483053_232)
                            value_235 = value_234
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _roots.keep(_Vector([value_229, value_238], 2))
                        local_t2p_l7554_cbb597bee7_239 = _roots.bind(_Cell(value_239))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_241 = _roots.keep(local_t2p_l7554_cbb597bee7_239)
                    value_242 = value_241
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("useEffect")
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(True)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_200, value_202, value_243, value_244, value_245)
                _stmt_stack[-1].append(value_246)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_247 = local_t2p_l7535_87d6ff9dd5_3.get()
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_253 = local_t2p_l7543_de44112b3a_14
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = _roots.keep(_Vector([value_256], 1))
                        local_t2p_l7555_b56cbe6eac_257 = _roots.bind(_Cell(value_257))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_259 = _roots.keep(local_t2p_l7555_b56cbe6eac_257)
                    value_260 = value_259
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("useDebugValue")
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(True)
                _stmt_stack[-1].append(value_263)
                value_264 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_250, value_252, value_261, value_262, value_263)
                _stmt_stack[-1].append(value_264)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_265 = local_t2p_l7543_de44112b3a_14
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266)
                _stmt_stack[-1].append(value_267)
                _roots.operands[0].append(value_267)
                return value_267
            except (_Return, _Thrown) as _stmt_error:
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
                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_268)
                return value_268
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_23408____664f03fa42 = False
def fn_resource_0_mjs_t2p_fn_23408____664f03fa42(state, local_t2p_l7802_a4b7ffe4bb_0, local_t2p_l7803_a2a97b6307_1, local_t2p_l7804_15149e1fa1_2, local_t2p_l7805_1fc4f28141_3, local_t2p_l7806_a155fe2d21_4, local_t2p_l7807_3821ff7754_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_23408____664f03fa42"
    global _linked_fn_resource_0_mjs_t2p_fn_23408____664f03fa42, unit_3d0c4d3b503e, unit_48257737a064, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_23408____664f03fa42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_23408____664f03fa42 = True
    with state._heap.frame(state, (local_t2p_l7802_a4b7ffe4bb_0, local_t2p_l7803_a2a97b6307_1, local_t2p_l7804_15149e1fa1_2, local_t2p_l7805_1fc4f28141_3, local_t2p_l7806_a155fe2d21_4, local_t2p_l7807_3821ff7754_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("is")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7808_b0fe10cfea_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7808_b0fe10cfea_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7808_b0fe10cfea_9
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
                value_16 = _Cell("React")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l7809_c2eb29f1b1_18 = value_18
                _roots.scopes[-1].append(local_t2p_l7809_c2eb29f1b1_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7809_c2eb29f1b1_18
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
                value_25 = _Cell("shim")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l7810_96dcddffd0_27 = value_27
                _roots.scopes[-1].append(local_t2p_l7810_96dcddffd0_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l7810_96dcddffd0_27
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("objectIs")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l7811_1b3acb755b_36 = value_36
                _roots.scopes[-1].append(local_t2p_l7811_1b3acb755b_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l7811_1b3acb755b_36
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = _Cell("useSyncExternalStore")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l7812_6244c79f60_45 = value_45
                _roots.scopes[-1].append(local_t2p_l7812_6244c79f60_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l7812_6244c79f60_45
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = _Cell("useRef")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l7813_459bf154c0_54 = value_54
                _roots.scopes[-1].append(local_t2p_l7813_459bf154c0_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l7813_459bf154c0_54
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = _Cell("useEffect")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l7814_4765fa51c2_63 = value_63
                _roots.scopes[-1].append(local_t2p_l7814_4765fa51c2_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l7814_4765fa51c2_63
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = _Cell("useMemo")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                local_t2p_l7815_dc36e2673d_72 = value_72
                _roots.scopes[-1].append(local_t2p_l7815_dc36e2673d_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l7815_dc36e2673d_72
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = _Cell("useDebugValue")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                local_t2p_l7816_9ff81381ff_81 = value_81
                _roots.scopes[-1].append(local_t2p_l7816_9ff81381ff_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l7816_9ff81381ff_81
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l7808_b0fe10cfea_9
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("is")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(2.0)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("function is(x,y){return x===y&&(0!==x||1/x===1/y)||x!==x&&y!==y}")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_call_23465____5ffc5d8921(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_95()
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_23465____5ffc5d8921, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_23465____5ffc5d8921), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_90, value_91, value_92, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_89, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l7809_c2eb29f1b1_18
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l7802_a4b7ffe4bb_0.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                with _roots.heap.scope_context:
                    try:
                        value_107 = "react"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_107,))
                        value_109 = _Cell(value_108)
                        value_110 = _Vector([value_109], 1)
                        local_t2p_l7817_841fe28608_110 = _roots.bind(_Cell(value_110))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l7817_841fe28608_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("require")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_104, value_106, value_114, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l7810_96dcddffd0_27
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l7803_a2a97b6307_1.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                with _roots.heap.scope_context:
                    try:
                        value_128 = _Vector([], 0)
                        local_t2p_l7818_121f081b6e_128 = _roots.bind(_Cell(value_128))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l7818_121f081b6e_128)
                    value_131 = value_130
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("require_shim")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(True)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_125, value_127, value_132, value_133, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_121, value_136)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l7811_1b3acb755b_36
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = "function"
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("Object")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(True)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_143, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("is")
                _stmt_stack[-1].append(value_147)
                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_146, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_149)
                value_151 = value_150
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_151,))
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_142, value_153)
                value_155 = value_154
                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_155,))
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_157)
                if value_158:
                    value_160 = _Cell("Object")
                    _stmt_stack[-1].append(value_160)
                    value_161 = _Cell(True)
                    _stmt_stack[-1].append(value_161)
                    value_162 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_160, value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell("is")
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_163, value_164)
                    _stmt_stack[-1].append(value_165)
                    value_159 = value_165
                else:
                    value_166 = local_t2p_l7808_b0fe10cfea_9
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_159 = value_168
                value_169 = _Cell(value_159)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_139, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l7812_6244c79f60_45
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l7810_96dcddffd0_27
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("useSyncExternalStore")
                _stmt_stack[-1].append(value_177)
                value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_176, value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_172, value_179)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_181 = local_t2p_l7813_459bf154c0_54
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l7809_c2eb29f1b1_18
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("useRef")
                _stmt_stack[-1].append(value_187)
                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_186, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_182, value_189)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_191 = local_t2p_l7814_4765fa51c2_63
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l7809_c2eb29f1b1_18
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell("useEffect")
                _stmt_stack[-1].append(value_197)
                value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_196, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_192, value_199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = local_t2p_l7815_dc36e2673d_72
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l7809_c2eb29f1b1_18
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("useMemo")
                _stmt_stack[-1].append(value_207)
                value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_206, value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_202, value_209)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_211 = local_t2p_l7816_9ff81381ff_81
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = local_t2p_l7809_c2eb29f1b1_18
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("useDebugValue")
                _stmt_stack[-1].append(value_217)
                value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_216, value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_212, value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_221 = local_t2p_l7807_3821ff7754_5.get()
                        local_t2p_l7819_1be0237220_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l7819_1be0237220_221)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_223 = "useSyncExternalStoreWithSelector"
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_223,))
                        local_t2p_l7820_e521d95c08_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l7820_e521d95c08_224)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_226 = _Cell("")
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(5.0)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell("function(subscribe,getSnapshot,getServerSnapshot,selector,isEqual){var instRef=useRef(null);if(null===instRef.current){var inst={hasValue:!1,value:null};instRef.current=inst}else inst=instRef.current;instRef=useMemo(function(){function memoizedSelector(nextSnapshot){if(!hasMemo){hasMemo=!0;memoizedSnapshot=nextSnapshot;nextSnapshot=selector(nextSnapshot);if(void 0!==isEqual&&inst.hasValue){var currentSelection=inst.value;if(isEqual(currentSelection,nextSnapshot))return memoizedSelection=currentSelection}return memoizedSelection=nextSnapshot}currentSelection=memoizedSelection;if(objectIs(memoizedSnapshot,nextSnapshot))return currentSelection;var nextSelection=selector(nextSnapshot);if(void 0!==isEqual&&isEqual(currentSelection,nextSelection))return memoizedSnapshot=nextSnapshot,currentSelection;memoizedSnapshot=nextSnapshot;return memoizedSelection=nextSelection}var hasMemo=!1,memoizedSnapshot,memoizedSelection,maybeGetServerSnapshot=void 0===getServerSnapshot?null:getServerSnapshot;return[function(){return memoizedSelector(getSnapshot())},null===maybeGetServerSnapshot?void 0:function(){return memoizedSelector(maybeGetServerSnapshot())}]},[getSnapshot,getServerSnapshot,selector,isEqual]);var value=useSyncExternalStore(subscribe,instRef[0],instRef[1]);useEffect(function(){inst.hasValue=!0;inst.value=value},[value]);useDebugValue(value);return value}")
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(True)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(True)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l7811_1b3acb755b_36
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = local_t2p_l7812_6244c79f60_45
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l7813_459bf154c0_54
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = local_t2p_l7814_4765fa51c2_63
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = local_t2p_l7815_dc36e2673d_72
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = local_t2p_l7816_9ff81381ff_81
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            def value_243(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke(argument6, argument7, argument8, argument9):
                                    return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_23775____0dd1c1e7ed(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                def clone():
                                    value_244 = capture0.get()
                                    value_245 = _Cell(value_244)
                                    value_246 = capture1.get()
                                    value_247 = _Cell(value_246)
                                    value_248 = capture2.get()
                                    value_249 = _Cell(value_248)
                                    value_250 = capture3.get()
                                    value_251 = _Cell(value_250)
                                    value_252 = capture4.get()
                                    value_253 = _Cell(value_252)
                                    value_254 = capture5.get()
                                    value_255 = _Cell(value_254)
                                    return value_243(value_245, value_247, value_249, value_251, value_253, value_255)
                                return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_23775____0dd1c1e7ed, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_23775____0dd1c1e7ed), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_256 = _roots.keep(value_243(value_232, value_234, value_236, value_238, value_240, value_242))
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_226, value_227, value_228, value_229, value_230, value_257)
                            _stmt_stack[-1].append(value_258)
                            local_t2p_l7821_0154f2f969_258 = value_258
                            _roots.scopes[-1].append(local_t2p_l7821_0154f2f969_258)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_260 = local_t2p_l7819_1be0237220_221
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = local_t2p_l7820_e521d95c08_224
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = local_t2p_l7821_0154f2f969_258
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell(True)
                            _stmt_stack[-1].append(value_266)
                            value_267 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_261, value_263, value_265, value_266)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_268 = local_t2p_l7821_0154f2f969_258
                        value_269 = value_268
                    value_270 = _roots.keep(value_269)
            except (_Return, _Thrown) as _stmt_error:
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
                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_271)
                return value_271
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_65151____72e6ed8600 = False
def fn_resource_0_mjs_t2p_call_65151____72e6ed8600(state, local_t2p_l8234_df655cf503_0, local_t2p_l8235_d5ba41557c_1, local_t2p_l8236_c875fe204b_2, local_t2p_l8237_f5933bda89_3, local_t2p_l8238_39977167b5_4, local_t2p_l8239_f1d10d13de_5, local_t2p_l8240_abd4555eb9_6):
    "Generated function: fn_resource_0_mjs_t2p_call_65151____72e6ed8600"
    global _linked_fn_resource_0_mjs_t2p_call_65151____72e6ed8600, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_65151____72e6ed8600:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_65151____72e6ed8600 = True
    with state._heap.frame(state, (local_t2p_l8234_df655cf503_0, local_t2p_l8235_d5ba41557c_1, local_t2p_l8236_c875fe204b_2, local_t2p_l8237_f5933bda89_3, local_t2p_l8238_39977167b5_4, local_t2p_l8239_f1d10d13de_5, local_t2p_l8240_abd4555eb9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8234_df655cf503_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8235_d5ba41557c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8236_c875fe204b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8240_abd4555eb9_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8237_f5933bda89_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8238_39977167b5_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_65151____4df711b59b(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2 = False
def fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2(state, local_t2p_l8407_f2a352882f_0, local_t2p_l8408_f2f13fd12a_1, local_t2p_l8409_7c66114584_2, local_t2p_l8410_93144b851f_3, local_t2p_l8411_1816f23b2c_4, local_t2p_l8412_1cff6ee566_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2"
    global _linked_fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_6f581fc356f0, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_66204____1c58da6fe2 = True
    with state._heap.frame(state, (local_t2p_l8407_f2a352882f_0, local_t2p_l8408_f2f13fd12a_1, local_t2p_l8409_7c66114584_2, local_t2p_l8410_93144b851f_3, local_t2p_l8411_1816f23b2c_4, local_t2p_l8412_1cff6ee566_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_7 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l8409_7c66114584_2.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = _Vector([], 0)
                                    local_t2p_l8413_eeb4051d53_15 = _roots.bind(_Cell(value_15))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_17 = _roots.keep(local_t2p_l8413_eeb4051d53_15)
                                value_18 = value_17
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("reconcile")
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_12, value_14, value_19, value_20, value_21)
                            _stmt_stack[-1].append(value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_8:
                        if value_8.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l8414_ff7da76ed6_22 = _roots.bind(_Cell(value_8.value))
                                _stmt_stack.append([])
                                try:
                                    value_24 = _Cell("failure")
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    local_t2p_l8415_599d698bf6_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l8415_599d698bf6_26)
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_28 = local_t2p_l8414_ff7da76ed6_22.get()
                                            local_t2p_l8416_28d7dee055_28 = value_28
                                            _roots.scopes[-1].append(local_t2p_l8416_28d7dee055_28)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_30 = local_t2p_l8416_28d7dee055_28
                                        value_31 = value_30.tag
                                        value_32 = value_31 == 0
                                        value_33 = value_32
                                        if not value_32:
                                            value_34 = local_t2p_l8416_28d7dee055_28
                                            value_35 = value_34.tag
                                            value_36 = value_35 == 1
                                            value_33 = value_36
                                        if value_33:
                                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                            _stmt_stack[-1].append(value_38)
                                            value_37 = value_38
                                        else:
                                            value_39 = local_t2p_l8416_28d7dee055_28
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell("code")
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_40, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_37 = value_42
                                        value_43 = _roots.keep(value_37)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = "INACTIVE_EFFECT"
                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_45,))
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_44, value_47)
                                    value_49 = value_48
                                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_51)
                                    if value_52:
                                        def value_53():
                                            with _roots.heap.statement_context:
                                                value_54 = local_t2p_l8408_f2f13fd12a_1.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(value_56)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_60 = _Vector([], 0)
                                                        local_t2p_l8417_9c81fbfc3e_60 = _roots.bind(_Cell(value_60))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_62 = _roots.keep(local_t2p_l8417_9c81fbfc3e_60)
                                                    value_63 = value_62
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell("stop")
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(True)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_57, value_59, value_64, value_65, value_66)
                                                _stmt_stack[-1].append(value_67)
                                            _stmt_stack.append([])
                                            try:
                                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                _stmt_stack[-1].append(value_68)
                                                raise _Return(value_68)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_53()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l8408_f2f13fd12a_1.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_75 = _Vector([], 0)
                                            local_t2p_l8418_c355d4cf17_75 = _roots.bind(_Cell(value_75))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_77 = _roots.keep(local_t2p_l8418_c355d4cf17_75)
                                        value_78 = value_77
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell("stop")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(True)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_72, value_74, value_79, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_83 = local_t2p_l8415_599d698bf6_26
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l8414_ff7da76ed6_22.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("Error")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(True)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_86, value_90)
                                    value_92 = value_91
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_92,))
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_94)
                                    if value_95:
                                        value_97 = local_t2p_l8414_ff7da76ed6_22.get()
                                        _stmt_stack[-1].append(value_97)
                                        value_96 = value_97
                                    else:
                                        value_98 = _Cell("Error")
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(True)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_98, value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        def value_102():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_103 = _Cell("String")
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(True)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_103, value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_109 = local_t2p_l8414_ff7da76ed6_22.get()
                                                            value_110 = _Cell(value_109)
                                                            value_111 = _Vector([value_110], 1)
                                                            local_t2p_l8419_68a7510da0_111 = _roots.bind(_Cell(value_111))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_113 = _roots.keep(local_t2p_l8419_68a7510da0_111)
                                                        value_114 = value_113
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell("String")
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(True)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_106, value_108, value_115, value_116, value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _roots.keep(_Vector([value_119], 1))
                                                    local_t2p_l8420_955f82c6d2_120 = _roots.bind(_Cell(value_120))
                                                value_122 = _roots.keep(local_t2p_l8420_955f82c6d2_120)
                                                value_123 = value_122
                                            return value_123
                                        value_124 = _roots.keep(value_102())
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_101, value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_96 = value_126
                                    value_127 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_127)
                                _stmt_stack.append([])
                                try:
                                    value_129 = _Cell("queueMicrotask")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(True)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_129, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_135 = _Cell("")
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = _Cell("()=>{throw failure}")
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell(False)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell(True)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = local_t2p_l8407_f2a352882f_0.get()
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = local_t2p_l8415_599d698bf6_26
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            def value_144(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_66378____55e4ac4081(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_145 = capture0.get()
                                                    value_146 = _Cell(value_145)
                                                    value_147 = capture1.get()
                                                    value_148 = _Cell(value_147)
                                                    return value_144(value_146, value_148)
                                                return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_66378____55e4ac4081, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_66378____55e4ac4081), (state, capture0, capture1,))
                                            value_149 = _roots.keep(value_144(value_141, value_143))
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_135, value_136, value_137, value_138, value_139, value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = _roots.keep(_Vector([value_152], 1))
                                            local_t2p_l8421_353c0e47df_153 = _roots.bind(_Cell(value_153))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_155 = _roots.keep(local_t2p_l8421_353c0e47df_153)
                                        value_156 = value_155
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell("queueMicrotask")
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(True)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_132, value_134, value_157, value_158, value_159)
                                    _stmt_stack[-1].append(value_160)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            pass
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            _stmt_stack.append([])
            try:
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_161)
                raise _Return(value_161)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7 = False
def fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7(state, local_t2p_l8461_82caf51bc6_0, local_t2p_l8462_3905701545_1, local_t2p_l8463_f0ba8cf4a7_2, local_t2p_l8464_9a1400bfe6_3, local_t2p_l8465_9d304a61db_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7"
    global _linked_fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_66565____bc57f4a0d7 = True
    with state._heap.frame(state, (local_t2p_l8461_82caf51bc6_0, local_t2p_l8462_3905701545_1, local_t2p_l8463_f0ba8cf4a7_2, local_t2p_l8464_9a1400bfe6_3, local_t2p_l8465_9d304a61db_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8462_3905701545_1.get()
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
                        local_t2p_l8466_29581f528f_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l8466_29581f528f_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("disposeController")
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

_linked_fn_resource_0_mjs_t2p_method_68898____1e4a17e545 = False
def fn_resource_0_mjs_t2p_method_68898____1e4a17e545(state, local_t2p_l8968_048c4f4ee8_0, local_t2p_l8969_eb83463e24_1, local_t2p_l8970_166184e360_2, local_t2p_l8971_bc0f876e29_3, local_t2p_l8972_c9007f9cfc_4, local_t2p_l8973_a9595eda2e_5, local_t2p_l8974_a8d45cc116_6, local_t2p_l8975_735039f4f1_7, local_t2p_l8976_579a977059_8, local_t2p_l8977_8e9d1fef8e_9, local_t2p_l8978_169e11ac19_10):
    "Generated function: fn_resource_0_mjs_t2p_method_68898____1e4a17e545"
    global _linked_fn_resource_0_mjs_t2p_method_68898____1e4a17e545, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_68898____1e4a17e545:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_68898____1e4a17e545 = True
    with state._heap.frame(state, (local_t2p_l8968_048c4f4ee8_0, local_t2p_l8969_eb83463e24_1, local_t2p_l8970_166184e360_2, local_t2p_l8971_bc0f876e29_3, local_t2p_l8972_c9007f9cfc_4, local_t2p_l8973_a9595eda2e_5, local_t2p_l8974_a8d45cc116_6, local_t2p_l8975_735039f4f1_7, local_t2p_l8976_579a977059_8, local_t2p_l8977_8e9d1fef8e_9, local_t2p_l8978_169e11ac19_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l8976_579a977059_8.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("_core")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l8979_68e80f2bde_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l8979_68e80f2bde_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l8979_68e80f2bde_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "snapshot"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l8980_aa313b158a_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l8980_aa313b158a_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8979_68e80f2bde_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8980_aa313b158a_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l8981_158537e77e_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l8981_158537e77e_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l8981_158537e77e_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l8979_68e80f2bde_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l8980_aa313b158a_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l8978_169e11ac19_10.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l8982_f42d8ad2c8_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l8982_f42d8ad2c8_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_31, value_33, value_35, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d = False
def fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d(state, local_t2p_l9797_14f53df20c_0, local_t2p_l9798_e64dfe485d_1, local_t2p_l9799_4f82787447_2, local_t2p_l9800_690ab61bbe_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d"
    global _linked_fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l9797_14f53df20c_0, local_t2p_l9798_e64dfe485d_1, local_t2p_l9799_4f82787447_2, local_t2p_l9800_690ab61bbe_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_74744____ceb624284f = False
def fn_resource_0_mjs_t2p_call_74744____ceb624284f(state, local_t2p_l9832_cc9003eb95_0, local_t2p_l9833_dd3cb19ec4_1, local_t2p_l9834_db2195470b_2, local_t2p_l9835_ba3e21ac3a_3, local_t2p_l9836_efc7701d6c_4, local_t2p_l9837_fbdfccd634_5, local_t2p_l9838_b5b9f5ac86_6, local_t2p_l9839_1832297d70_7, local_t2p_l9840_dcffd256a3_8):
    "Generated function: fn_resource_0_mjs_t2p_call_74744____ceb624284f"
    global _linked_fn_resource_0_mjs_t2p_call_74744____ceb624284f, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_call_74744____ceb624284f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_call_74744____ceb624284f = True
    with state._heap.frame(state, (local_t2p_l9832_cc9003eb95_0, local_t2p_l9833_dd3cb19ec4_1, local_t2p_l9834_db2195470b_2, local_t2p_l9835_ba3e21ac3a_3, local_t2p_l9836_efc7701d6c_4, local_t2p_l9837_fbdfccd634_5, local_t2p_l9838_b5b9f5ac86_6, local_t2p_l9839_1832297d70_7, local_t2p_l9840_dcffd256a3_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9832_cc9003eb95_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9833_dd3cb19ec4_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9834_db2195470b_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9835_ba3e21ac3a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9836_efc7701d6c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9840_dcffd256a3_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9837_fbdfccd634_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9838_b5b9f5ac86_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_resource_0_mjs_t2p_call_74866____4ee5087d5a = False
def fn_resource_0_mjs_t2p_call_74866____4ee5087d5a(state, local_t2p_l9933_30d4558398_0, local_t2p_l9934_1670375ecd_1, local_t2p_l9935_c4d63ad7c5_2, local_t2p_l9936_4b92fd56ee_3, local_t2p_l9937_0ddc3e7820_4, local_t2p_l9938_a6732355b1_5, local_t2p_l9939_d02d1cb2f8_6, local_t2p_l9940_1304ebd7d0_7, local_t2p_l9941_98c50534ea_8, local_t2p_l9942_f85e688bc3_9, local_t2p_l9943_a89b3c1ed4_10):
    "Generated function: fn_resource_0_mjs_t2p_call_74866____4ee5087d5a"
    global _linked_fn_resource_0_mjs_t2p_call_74866____4ee5087d5a, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_74866____4ee5087d5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_74866____4ee5087d5a = True
    with state._heap.frame(state, (local_t2p_l9933_30d4558398_0, local_t2p_l9934_1670375ecd_1, local_t2p_l9935_c4d63ad7c5_2, local_t2p_l9936_4b92fd56ee_3, local_t2p_l9937_0ddc3e7820_4, local_t2p_l9938_a6732355b1_5, local_t2p_l9939_d02d1cb2f8_6, local_t2p_l9940_1304ebd7d0_7, local_t2p_l9941_98c50534ea_8, local_t2p_l9942_f85e688bc3_9, local_t2p_l9943_a89b3c1ed4_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9933_30d4558398_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9934_1670375ecd_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9935_c4d63ad7c5_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9936_4b92fd56ee_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9937_0ddc3e7820_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9938_a6732355b1_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9939_d02d1cb2f8_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9940_1304ebd7d0_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9942_f85e688bc3_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9941_98c50534ea_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9943_a89b3c1ed4_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_method_74866____ef3510b144(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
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

_linked_fn_resource_0_mjs_t2p_call_75274____881ed26211 = False
def fn_resource_0_mjs_t2p_call_75274____881ed26211(state, local_t2p_l10006_13fc0f2d3c_0, local_t2p_l10007_fee7bfe55d_1, local_t2p_l10008_202e7af225_2, local_t2p_l10009_4fb56220fe_3, local_t2p_l10010_9e9912cac3_4, local_t2p_l10011_11798f5644_5, local_t2p_l10012_bb4fd76dcd_6, local_t2p_l10013_2b79b0de21_7, local_t2p_l10014_a784addf44_8, local_t2p_l10015_14d4c11b2d_9, local_t2p_l10016_0579901475_10):
    "Generated function: fn_resource_0_mjs_t2p_call_75274____881ed26211"
    global _linked_fn_resource_0_mjs_t2p_call_75274____881ed26211, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_75274____881ed26211:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_75274____881ed26211 = True
    with state._heap.frame(state, (local_t2p_l10006_13fc0f2d3c_0, local_t2p_l10007_fee7bfe55d_1, local_t2p_l10008_202e7af225_2, local_t2p_l10009_4fb56220fe_3, local_t2p_l10010_9e9912cac3_4, local_t2p_l10011_11798f5644_5, local_t2p_l10012_bb4fd76dcd_6, local_t2p_l10013_2b79b0de21_7, local_t2p_l10014_a784addf44_8, local_t2p_l10015_14d4c11b2d_9, local_t2p_l10016_0579901475_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10006_13fc0f2d3c_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10007_fee7bfe55d_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10008_202e7af225_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10009_4fb56220fe_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10010_9e9912cac3_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10011_11798f5644_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10012_bb4fd76dcd_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10013_2b79b0de21_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10015_14d4c11b2d_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l10014_a784addf44_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l10016_0579901475_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_75274____15b20cd49f(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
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

_linked_fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9 = False
def fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9(state, local_t2p_l10204_2fa018f4bd_0, local_t2p_l10205_1fe7716ffd_1, local_t2p_l10206_9ec5e7b8c4_2):
    "Generated function: fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9"
    global _linked_fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9, unit_05b0e11c6767, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9 = True
    with state._heap.frame(state, (local_t2p_l10204_2fa018f4bd_0, local_t2p_l10205_1fe7716ffd_1, local_t2p_l10206_9ec5e7b8c4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l10205_1fe7716ffd_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("captured")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_5, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10205_1fe7716ffd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("options")
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l10207_ce2d24a980_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l10207_ce2d24a980_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l10207_ce2d24a980_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("onUncaughtError")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("onUncaughtError")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(1.0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("error=>{if(this.captured===void 0)globalThis.reportError(error);else this.captured.push(error)}")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l10204_2fa018f4bd_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l10205_1fe7716ffd_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_78210____58930faffe(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture1.get()
                                value_31 = _storage._copy_1aae260824799b(value_30, True)
                                value_32 = _Cell(value_31)
                                return value_27(value_29, value_32)
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_78210____58930faffe, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_78210____58930faffe), (state, capture0, capture1,))
                        value_33 = _roots.keep(value_27(value_24, value_26))
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_18, value_19, value_20, value_21, value_22, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_16, value_17, value_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l10207_ce2d24a980_13
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_11, value_12, value_40)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_class_expression_7817_eef4af2f9e = False
def fn_resource_0_mjs_t2p_class_expression_7817_eef4af2f9e(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_7817_eef4af2f9e"
    global _linked_fn_resource_0_mjs_t2p_class_expression_7817_eef4af2f9e, unit_05b0e11c6767, unit_232313f05355, unit_3d0c4d3b503e, unit_891d62c5f64a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_7817_eef4af2f9e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_7817_eef4af2f9e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("RootErrorCapture")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l10212_156ee06c71_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l10212_156ee06c71_3)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l10213_9b7846e675_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l10213_9b7846e675_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("RootErrorCapture")
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l10212_156ee06c71_3
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_construct_78170____b8d0fff915(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_construct_78170____b8d0fff915, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_construct_78170____b8d0fff915), (state, capture0,))
                        value_13 = _roots.keep(value_10(value_9))
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l10213_9b7846e675_5
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_7, value_14, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l10214_6aa4465306_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l10214_6aa4465306_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l10214_6aa4465306_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("prototype")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l10215_af432792f9_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l10215_af432792f9_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l10215_af432792f9_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("run")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("run")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(1.0)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l10212_156ee06c71_3
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0):
                            def invoke(argument1, argument2):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_78307____4891688f94(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _Cell(value_32)
                                return value_31(value_33)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_78307____4891688f94, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_78307____4891688f94), (state, capture0,))
                        value_34 = _roots.keep(value_31(value_30))
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_27, value_28, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_25, value_26, value_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l10212_156ee06c71_3
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l10214_6aa4465306_17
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
                    value_44 = local_t2p_l10214_6aa4465306_17
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs__initialization_____4a2eb0fa73 = False
def fn_resource_0_mjs__initialization_____4a2eb0fa73(state) -> None:
    "Generated function: fn_resource_0_mjs__initialization_____4a2eb0fa73"
    global _linked_fn_resource_0_mjs__initialization_____4a2eb0fa73, unit_5f1acd6a945c, unit_a129759e5133, unit_a75de213592d, unit_ad0ba3e4a0c1, unit_ea6b3ecffbf5, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs__initialization_____4a2eb0fa73:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap import resource_0_db51a99638 as unit_a129759e5133
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs__initialization_____4a2eb0fa73 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_module_dependencies___82af5ab52f(state)
                    def clone():
                        return value_3()
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_module_dependencies___82af5ab52f, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_module_dependencies___82af5ab52f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_a75de213592d.fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7(state)
                    def clone():
                        return value_6()
                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_module_exports____c97feda47c(state)
                    def clone():
                        return value_12()
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_module_exports____c97feda47c, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_module_exports____c97feda47c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_module_imports____55c36af38f(state)
                    def clone():
                        return value_15()
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_module_imports____55c36af38f, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_module_imports____55c36af38f), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_module_record___initi_7999263dc3 = False
def fn_resource_0_mjs_t2p_module_record___initi_7999263dc3(state):
    "Generated function: fn_resource_0_mjs_t2p_module_record___initi_7999263dc3"
    global _linked_fn_resource_0_mjs_t2p_module_record___initi_7999263dc3, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_module_record___initi_7999263dc3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_module_record___initi_7999263dc3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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
