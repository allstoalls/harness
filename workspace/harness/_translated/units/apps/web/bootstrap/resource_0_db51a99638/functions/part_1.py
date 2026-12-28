# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_top_36220____5729ad28fd(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_36220____5729ad28fd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d = False
def fn_resource_0_mjs_t2p_method_802____ca0a2c561d(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, local_t2p_l126_a538c967b7_5, local_t2p_l127_ca7e0756c7_6):
    "Generated function: fn_resource_0_mjs_t2p_method_802____ca0a2c561d"
    global _linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_method_802____ca0a2c561d = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, local_t2p_l126_a538c967b7_5, local_t2p_l127_ca7e0756c7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l124_90f030d837_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("ctx")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l128_3a025aedb1_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l128_3a025aedb1_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "effect"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l129_56603719a4_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l128_3a025aedb1_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l129_56603719a4_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l130_57da4bd172_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l130_57da4bd172_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l130_57da4bd172_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l128_3a025aedb1_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l129_56603719a4_18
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
                            value_37 = local_t2p_l121_e79894b9e9_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l124_90f030d837_3.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l126_a538c967b7_5.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l127_ca7e0756c7_6.get()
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
                                    local_t2p_l131_8161343142_63 = value_63
                                    _roots.scopes[-1].append(local_t2p_l131_8161343142_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l131_8161343142_63
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = "stringify"
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_67,))
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_66, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l132_5f21fb8a24_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l131_8161343142_63
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l132_5f21fb8a24_70
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_73, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l133_93c8fd8dd5_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l133_93c8fd8dd5_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l131_8161343142_63
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l132_5f21fb8a24_70
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                with _roots.heap.scope_context:
                                    try:
                                        value_84 = local_t2p_l126_a538c967b7_5.get()
                                        value_85 = _Cell(value_84)
                                        value_86 = _Vector([value_85], 1)
                                        local_t2p_l134_a802cd0be7_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = _roots.keep(local_t2p_l134_a802cd0be7_86)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_79, value_81, value_83, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_93)
                            value_95 = value_94 + ")"
                            value_96 = "scriptRealms.register(" + value_95
                            value_97 = value_96
                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _roots.keep(_Vector([value_60, value_99], 2))
                            local_t2p_l135_096085a258_100 = _roots.bind(_Cell(value_100))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l135_096085a258_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_27, value_29, value_31, value_104)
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
def fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_1100_1094_1389__7f74dd2b87 = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l145_0cd52f4c23_3.get()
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
def fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e, unit_232313f05355, unit_508c2b477129, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_1100_1135_1159__51ab31194e = True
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l199_7c77063e68_3.get()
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
                        local_t2p_l200_41909c15b8_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l200_41909c15b8_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l200_41909c15b8_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "get"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l201_6cec617665_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l200_41909c15b8_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l201_6cec617665_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l202_29620d5fd4_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l202_29620d5fd4_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l200_41909c15b8_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l201_6cec617665_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l199_7c77063e68_3.get()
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
                            local_t2p_l203_4e0e49947a_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l203_4e0e49947a_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_28, value_30, value_32, value_42)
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
                value_47 = local_t2p_l199_7c77063e68_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l196_c7afb23433_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l197_205f8a75d2_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l198_da5bf2b888_2.get()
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
def fn_resource_0_mjs_t2p_call_762____4af1b7afc4(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6):
    "Generated function: fn_resource_0_mjs_t2p_call_762____4af1b7afc4"
    global _linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_762____4af1b7afc4 = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l241_ea025e53d8_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l242_b6edf2537f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l243_ca8ea9adc4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l247_8ba40fafca_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l244_a1c0e986e2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l245_2dbae27358_4.get()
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
def fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9, unit_48257737a064, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9 = True
    with state._heap.frame(state, (local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l351_b2d5fd1391_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_6140")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l351_b2d5fd1391_3.get()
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
                value_13 = local_t2p_l351_b2d5fd1391_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l348_5ae7dcd2e8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l349_5e2d6d5316_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l350_8dda48208b_2.get()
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
def fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_6017_6055__b32163ca1a = True
    with state._heap.frame(state, (local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l368_362cc58a57_3.get()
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
                        local_t2p_l369_94f30f14f9_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l369_94f30f14f9_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l369_94f30f14f9_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "throwIfAborted"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l370_2b87c65c33_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l370_2b87c65c33_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l369_94f30f14f9_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l370_2b87c65c33_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l371_6ecd3c440e_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l371_6ecd3c440e_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l371_6ecd3c440e_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l369_94f30f14f9_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l370_2b87c65c33_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l372_e9c71ca793_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l372_e9c71ca793_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_27, value_29, value_31, value_36)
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
                value_39 = local_t2p_l368_362cc58a57_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l365_dc11485d25_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l366_a68c10f84e_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l367_14d9630820_2.get()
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
def fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_5991_6017__184cb7c1d8 = True
    with state._heap.frame(state, (local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l376_fb16f85676_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("document_5868")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l377_3c3776ac74_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l377_3c3776ac74_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l378_4cbf8bf8ea_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l376_fb16f85676_3.get()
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
                            local_t2p_l379_bc5cb47596_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l377_3c3776ac74_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l378_4cbf8bf8ea_11
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l379_bc5cb47596_19
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_22, value_24, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = local_t2p_l379_bc5cb47596_19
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
                value_32 = local_t2p_l376_fb16f85676_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l373_fd1ef3ff75_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l374_9ec5c4477e_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l375_d66d67585e_2.get()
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
def fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a = True
    with state._heap.frame(state, (local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3,)) as _roots:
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
                        local_t2p_l583_86a49d153c_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l583_86a49d153c_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l583_86a49d153c_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "defineProperties"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l584_57f02854f9_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l584_57f02854f9_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l583_86a49d153c_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l584_57f02854f9_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l585_ac66cdd81c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l585_ac66cdd81c_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l583_86a49d153c_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l584_57f02854f9_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l582_9d7e92cd4c_3.get()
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
                            value_35 = local_t2p_l582_9d7e92cd4c_3.get()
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
                            local_t2p_l586_d888c7611e_40 = _roots.bind(_Cell(value_40))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l586_d888c7611e_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_23, value_25, value_27, value_44)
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
                value_47 = local_t2p_l582_9d7e92cd4c_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l579_5663c96628_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l580_2e3b90f1e5_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l581_a21ccbd132_2.get()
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
def fn_resource_0_mjs_t2p_call_2790____93dccea848(state, local_t2p_l609_8eb6f84026_0, local_t2p_l610_8fcb7e5587_1, local_t2p_l611_023b6f0a0f_2, local_t2p_l612_762577214f_3, local_t2p_l613_d8b1291d46_4):
    "Generated function: fn_resource_0_mjs_t2p_call_2790____93dccea848"
    global _linked_fn_resource_0_mjs_t2p_call_2790____93dccea848, unit_e54da5a4103e, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_2790____93dccea848:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_2790____93dccea848 = True
    with state._heap.frame(state, (local_t2p_l609_8eb6f84026_0, local_t2p_l610_8fcb7e5587_1, local_t2p_l611_023b6f0a0f_2, local_t2p_l612_762577214f_3, local_t2p_l613_d8b1291d46_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l609_8eb6f84026_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l613_d8b1291d46_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l610_8fcb7e5587_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l611_023b6f0a0f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l613_d8b1291d46_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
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
def fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237 = True
    with state._heap.frame(state, (local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l642_998f1173c8_3.get()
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
                        local_t2p_l643_9b82357b6d_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l643_9b82357b6d_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "isExtensible"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l644_1fb6468999_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l644_1fb6468999_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l643_9b82357b6d_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l644_1fb6468999_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l645_e74e9d1d11_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l645_e74e9d1d11_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l643_9b82357b6d_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l644_1fb6468999_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l642_998f1173c8_3.get()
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
                            local_t2p_l646_9f9576e58c_37 = _roots.bind(_Cell(value_37))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l646_9f9576e58c_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_25, value_27, value_29, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_44)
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
                value_51 = local_t2p_l642_998f1173c8_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l639_d53044111a_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l640_85f8367caa_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l641_85da2fe7a1_2.get()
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
def fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9(state, local_t2p_l844_629c53ca5e_0, local_t2p_l845_203952d32f_1, local_t2p_l846_4f06959680_2, local_t2p_l847_6e7a22aa7c_3, local_t2p_l848_a567c30fd7_4, local_t2p_l849_f06c4e3c00_5, local_t2p_l850_0b696ecda2_6, local_t2p_l851_e0ba5d4a20_7):
    "Generated function: fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9"
    global _linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9, unit_e54da5a4103e, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_3788____f6cd5e74b9 = True
    with state._heap.frame(state, (local_t2p_l844_629c53ca5e_0, local_t2p_l845_203952d32f_1, local_t2p_l846_4f06959680_2, local_t2p_l847_6e7a22aa7c_3, local_t2p_l848_a567c30fd7_4, local_t2p_l849_f06c4e3c00_5, local_t2p_l850_0b696ecda2_6, local_t2p_l851_e0ba5d4a20_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l844_629c53ca5e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l845_203952d32f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l846_4f06959680_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l847_6e7a22aa7c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l851_e0ba5d4a20_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l848_a567c30fd7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l849_f06c4e3c00_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l851_e0ba5d4a20_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_24, value_25)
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
def fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3(state, local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, local_t2p_l997_2b492acdb8_2, local_t2p_l998_cf72a4614e_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3, unit_48257737a064, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3199_3255__6aa74065b3 = True
    with state._heap.frame(state, (local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, local_t2p_l997_2b492acdb8_2, local_t2p_l998_cf72a4614e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l998_cf72a4614e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l995_e0740b51c7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l996_fe74c5e2ac_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l997_2b492acdb8_2.get()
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
def fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123(state, local_t2p_l1023_c295018892_0, local_t2p_l1024_b77f686448_1, local_t2p_l1025_d9659c70bd_2, local_t2p_l1026_e9986fd524_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123, unit_891d62c5f64a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__0ce227c123 = True
    with state._heap.frame(state, (local_t2p_l1023_c295018892_0, local_t2p_l1024_b77f686448_1, local_t2p_l1025_d9659c70bd_2, local_t2p_l1026_e9986fd524_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1026_e9986fd524_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1026_e9986fd524_3.get()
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
                value_13 = local_t2p_l1026_e9986fd524_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1023_c295018892_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1024_b77f686448_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1025_d9659c70bd_2.get()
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

_linked_fn_resource_0_mjs_t2p_call_7655____32e7a953fd = False
def fn_resource_0_mjs_t2p_call_7655____32e7a953fd(state, local_t2p_l1381_01a430b33d_0, local_t2p_l1382_39d7107cdb_1, local_t2p_l1383_af411e62a2_2, local_t2p_l1384_fdd4fd397e_3, local_t2p_l1385_7ba36f6e3a_4):
    "Generated function: fn_resource_0_mjs_t2p_call_7655____32e7a953fd"
    global _linked_fn_resource_0_mjs_t2p_call_7655____32e7a953fd, unit_2d3b924127bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_7655____32e7a953fd:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_7655____32e7a953fd = True
    with state._heap.frame(state, (local_t2p_l1381_01a430b33d_0, local_t2p_l1382_39d7107cdb_1, local_t2p_l1383_af411e62a2_2, local_t2p_l1384_fdd4fd397e_3, local_t2p_l1385_7ba36f6e3a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1381_01a430b33d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1385_7ba36f6e3a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1382_39d7107cdb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1383_af411e62a2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1384_fdd4fd397e_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1385_7ba36f6e3a_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_7655____3a6f83477c(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_resource_0_mjs_t2p_call_11760____e3a9c01155 = False
def fn_resource_0_mjs_t2p_call_11760____e3a9c01155(state, local_t2p_l1754_c6fa8987d4_0, local_t2p_l1755_fd2098fd46_1, local_t2p_l1756_25fbec2ec3_2, local_t2p_l1757_1d9acc1885_3, local_t2p_l1758_fe53652931_4, local_t2p_l1759_d77ab98d2b_5):
    "Generated function: fn_resource_0_mjs_t2p_call_11760____e3a9c01155"
    global _linked_fn_resource_0_mjs_t2p_call_11760____e3a9c01155, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_11760____e3a9c01155:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_11760____e3a9c01155 = True
    with state._heap.frame(state, (local_t2p_l1754_c6fa8987d4_0, local_t2p_l1755_fd2098fd46_1, local_t2p_l1756_25fbec2ec3_2, local_t2p_l1757_1d9acc1885_3, local_t2p_l1758_fe53652931_4, local_t2p_l1759_d77ab98d2b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1754_c6fa8987d4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1755_fd2098fd46_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1759_d77ab98d2b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1756_25fbec2ec3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1757_1d9acc1885_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_11760____adb0551b43(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_fn_11950____ee0325fde4 = False
def fn_resource_0_mjs_t2p_fn_11950____ee0325fde4(state, local_t2p_l1760_a56754c5c5_0, local_t2p_l1761_226bbb179e_1, local_t2p_l1762_7b5c061821_2, local_t2p_l1763_196a0fa073_3, local_t2p_l1764_761977bbe0_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_11950____ee0325fde4"
    global _linked_fn_resource_0_mjs_t2p_fn_11950____ee0325fde4, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_11950____ee0325fde4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_11950____ee0325fde4 = True
    with state._heap.frame(state, (local_t2p_l1760_a56754c5c5_0, local_t2p_l1761_226bbb179e_1, local_t2p_l1762_7b5c061821_2, local_t2p_l1763_196a0fa073_3, local_t2p_l1764_761977bbe0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                            local_t2p_l1765_66a86edfd2_6 = value_6
                            _roots.scopes[-1].append(local_t2p_l1765_66a86edfd2_6)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l1760_a56754c5c5_0.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = local_t2p_l1765_66a86edfd2_6
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_13 = local_t2p_l1765_66a86edfd2_6
                        value_14 = value_13
                    value_15 = _roots.keep(value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1761_226bbb179e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l1766_b803a03842_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l1766_b803a03842_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("measure")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_19, value_21, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_30)
                return value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_11663____87ff82b994 = False
def fn_resource_0_mjs_t2p_fn_11663____87ff82b994(state, local_t2p_l1808_8d3b704df6_0, local_t2p_l1809_c7c1522d57_1, local_t2p_l1810_149d83d473_2, local_t2p_l1811_fc8bc43709_3, local_t2p_l1812_08ddfd15f3_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_11663____87ff82b994"
    global _linked_fn_resource_0_mjs_t2p_fn_11663____87ff82b994, unit_232313f05355, unit_2d3b924127bd, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_11663____87ff82b994:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_11663____87ff82b994 = True
    with state._heap.frame(state, (local_t2p_l1808_8d3b704df6_0, local_t2p_l1809_c7c1522d57_1, local_t2p_l1810_149d83d473_2, local_t2p_l1811_fc8bc43709_3, local_t2p_l1812_08ddfd15f3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("el")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1813_869e7240c7_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1813_869e7240c7_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("raf")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1814_a6b4e07565_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1814_a6b4e07565_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("disposed")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1815_54b1aa7ace_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("measure")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1816_4de8ee08d1_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1816_4de8ee08d1_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("observer")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1817_f1d8fe27b6_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1817_f1d8fe27b6_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1813_869e7240c7_8
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1809_c7c1522d57_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("current")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l1813_869e7240c7_8
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_39, value_41)
                value_43 = value_42
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_43,))
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_45)
                if value_46:
                    try:
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_47)
                        return value_47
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
                value_48 = local_t2p_l1814_a6b4e07565_12
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l1815_54b1aa7ace_16
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = False
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_55,))
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l1816_4de8ee08d1_20
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("measure")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(0.0)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("()=>{const width=el.getBoundingClientRect().width;if(width>0)actions.setViewportWidth(width)}")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l1808_8d3b704df6_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l1813_869e7240c7_8
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                def value_70(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_resource_0_mjs_t2p_call_11760____e3a9c01155(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _storage._copy_1aae260824799b(value_71, True)
                        value_73 = _Cell(value_72)
                        value_74 = capture1.get()
                        value_75 = _Cell(value_74)
                        return value_70(value_73, value_75)
                    return _Function(fn_resource_0_mjs_t2p_call_11760____e3a9c01155, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_11760____e3a9c01155), (state, capture0, capture1,))
                value_76 = _roots.keep(value_70(value_67, value_69))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_61, value_62, value_63, value_64, value_65, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l1816_4de8ee08d1_20
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                with _roots.heap.scope_context:
                    try:
                        value_87 = _Vector([], 0)
                        local_t2p_l1818_e739cb0fcb_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l1818_e739cb0fcb_87)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("measure")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_84, value_86, value_91, value_92, value_93)
                _stmt_stack[-1].append(value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l1817_f1d8fe27b6_24
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(True)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_97, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_101 = _Cell("")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(0.0)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("()=>{if(disposed)return;raf??=requestAnimationFrame(()=>{raf=null;measure()})}")
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(False)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(True)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l1814_a6b4e07565_12
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l1815_54b1aa7ace_16
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l1816_4de8ee08d1_20
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        def value_112(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_11898____7a835c6a90(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_113 = capture0.get()
                                value_114 = _Cell(value_113)
                                value_115 = capture1.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture2.get()
                                value_118 = _Cell(value_117)
                                return value_112(value_114, value_116, value_118)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_11898____7a835c6a90, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_11898____7a835c6a90), (state, capture0, capture1, capture2,))
                        value_119 = _roots.keep(value_112(value_107, value_109, value_111))
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_101, value_102, value_103, value_104, value_105, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _roots.keep(_Vector([value_122], 1))
                        local_t2p_l1819_a9f6c5765b_123 = _roots.bind(_Cell(value_123))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = _roots.keep(local_t2p_l1819_a9f6c5765b_123)
                    value_126 = value_125
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_100, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_131 = local_t2p_l1817_f1d8fe27b6_24
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l1820_ade621eb4f_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l1820_ade621eb4f_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l1820_ade621eb4f_133
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = "observe"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_137,))
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_136, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l1821_0790a6e4dc_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l1821_0790a6e4dc_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l1820_ade621eb4f_133
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l1821_0790a6e4dc_140
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_143, value_145)
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l1822_f71eb15f2a_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l1822_f71eb15f2a_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = local_t2p_l1822_f71eb15f2a_146
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l1820_ade621eb4f_133
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l1821_0790a6e4dc_140
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_154 = local_t2p_l1813_869e7240c7_8
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _roots.keep(_Vector([value_157], 1))
                            local_t2p_l1823_5641d3b67c_158 = _roots.bind(_Cell(value_158))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_160 = _roots.keep(local_t2p_l1823_5641d3b67c_158)
                        value_161 = value_160
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_149, value_151, value_153, value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = _Cell("")
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(0.0)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("()=>{disposed=true;observer.disconnect();if(raf!==null)cancelAnimationFrame(raf)}")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(False)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(True)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l1814_a6b4e07565_12
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l1815_54b1aa7ace_16
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l1817_f1d8fe27b6_24
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                def value_176(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_12005____bcafb3a5d8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_177 = capture0.get()
                        value_178 = _Cell(value_177)
                        value_179 = capture1.get()
                        value_180 = _Cell(value_179)
                        value_181 = capture2.get()
                        value_182 = _Cell(value_181)
                        return value_176(value_178, value_180, value_182)
                    return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_12005____bcafb3a5d8, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_12005____bcafb3a5d8), (state, capture0, capture1, capture2,))
                value_183 = _roots.keep(value_176(value_171, value_173, value_175))
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_165, value_166, value_167, value_168, value_169, value_184)
                _stmt_stack[-1].append(value_185)
                _roots.operands[0].append(value_185)
                return value_185
            except (_Return, _Thrown) as _stmt_error:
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
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_186)
                return value_186
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_14033____2b5abac976 = False
def fn_resource_0_mjs_t2p_call_14033____2b5abac976(state, local_t2p_l1858_9f52d502c9_0, local_t2p_l1859_4515f94886_1, local_t2p_l1860_88df748d5e_2, local_t2p_l1861_7f3083a11d_3, local_t2p_l1862_6ea945241b_4, local_t2p_l1863_e76151f006_5, local_t2p_l1864_a067946e3c_6, local_t2p_l1865_3054ec7dc7_7, local_t2p_l1866_e0aae943ee_8):
    "Generated function: fn_resource_0_mjs_t2p_call_14033____2b5abac976"
    global _linked_fn_resource_0_mjs_t2p_call_14033____2b5abac976, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_14033____2b5abac976:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_14033____2b5abac976 = True
    with state._heap.frame(state, (local_t2p_l1858_9f52d502c9_0, local_t2p_l1859_4515f94886_1, local_t2p_l1860_88df748d5e_2, local_t2p_l1861_7f3083a11d_3, local_t2p_l1862_6ea945241b_4, local_t2p_l1863_e76151f006_5, local_t2p_l1864_a067946e3c_6, local_t2p_l1865_3054ec7dc7_7, local_t2p_l1866_e0aae943ee_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1858_9f52d502c9_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1859_4515f94886_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1860_88df748d5e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1861_7f3083a11d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1862_6ea945241b_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1866_e0aae943ee_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1863_e76151f006_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1864_a067946e3c_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_14033____22df5cb34c(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_resource_0_mjs_t2p_fn_19531____d9df654dbf = False
def fn_resource_0_mjs_t2p_fn_19531____d9df654dbf(state, local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_19531____d9df654dbf"
    global _linked_fn_resource_0_mjs_t2p_fn_19531____d9df654dbf, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_19531____d9df654dbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_19531____d9df654dbf = True
    with state._heap.frame(state, (local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2406_fa14c38769_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("panelInfo")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("activePanelId")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_13, value_15)
                        value_17 = not (value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2408_d4fd08d81c_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2408_d4fd08d81c_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2408_d4fd08d81c_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_22)
                    if value_23:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l2407_7f7a6a023f_4.get()
                                local_t2p_l2409_3809eed3a7_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l2409_3809eed3a7_25)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2409_3809eed3a7_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = "includes"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_29,))
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_28, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l2410_073e2042a6_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l2410_073e2042a6_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l2409_3809eed3a7_25
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l2410_073e2042a6_32
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l2411_6b69dab564_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l2411_6b69dab564_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l2411_6b69dab564_38
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l2409_3809eed3a7_25
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l2410_073e2042a6_32
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l2406_fa14c38769_3.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("panelInfo")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("activePanelId")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _roots.keep(_Vector([value_53], 1))
                                    local_t2p_l2412_688feffcb4_54 = _roots.bind(_Cell(value_54))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_56 = _roots.keep(local_t2p_l2412_688feffcb4_54)
                                value_57 = value_56
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_41, value_43, value_45, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = value_59
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_61)
                        value_63 = not (value_62)
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_24 = value_65
                    else:
                        value_66 = local_t2p_l2408_d4fd08d81c_19
                        value_24 = value_66
                    value_67 = _roots.keep(value_24)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_68)
                if value_69:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l2406_fa14c38769_3.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell("panelInfo")
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_71, value_72)
                                _stmt_stack[-1].append(value_73)
                                local_t2p_l2413_9752f6d49a_73 = value_73
                                _roots.scopes[-1].append(local_t2p_l2413_9752f6d49a_73)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_75 = "activePanelId"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_75,))
                                local_t2p_l2414_3b0b36a685_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l2414_3b0b36a685_76)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                    local_t2p_l2415_94af04defd_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l2415_94af04defd_78)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l2413_9752f6d49a_73
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l2414_3b0b36a685_76
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l2415_94af04defd_78
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_81, value_83, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = local_t2p_l2415_94af04defd_78
                                value_89 = value_88
                            value_90 = _roots.keep(value_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_91)
                return value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_20245____2b398e8645 = False
def fn_resource_0_mjs_t2p_call_20245____2b398e8645(state, local_t2p_l2492_b9faeb7ac9_0, local_t2p_l2493_7c5d8d9b30_1, local_t2p_l2494_0722de456a_2, local_t2p_l2495_13b9f85965_3, local_t2p_l2496_cc2474c345_4, local_t2p_l2497_7055b39e26_5):
    "Generated function: fn_resource_0_mjs_t2p_call_20245____2b398e8645"
    global _linked_fn_resource_0_mjs_t2p_call_20245____2b398e8645, unit_05b0e11c6767, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_20245____2b398e8645:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_20245____2b398e8645 = True
    with state._heap.frame(state, (local_t2p_l2492_b9faeb7ac9_0, local_t2p_l2493_7c5d8d9b30_1, local_t2p_l2494_0722de456a_2, local_t2p_l2495_13b9f85965_3, local_t2p_l2496_cc2474c345_4, local_t2p_l2497_7055b39e26_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2492_b9faeb7ac9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2493_7c5d8d9b30_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2497_7055b39e26_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2494_0722de456a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2495_13b9f85965_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2497_7055b39e26_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2497_7055b39e26_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_20245____7eeac8921e(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_fn_26207____d05a86751e = False
def fn_resource_0_mjs_t2p_fn_26207____d05a86751e(state, local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1, local_t2p_l2711_8a6a3db1e7_2, local_t2p_l2712_173d379e21_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_26207____d05a86751e"
    global _linked_fn_resource_0_mjs_t2p_fn_26207____d05a86751e, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_fn_26207____d05a86751e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_fn_26207____d05a86751e = True
    with state._heap.frame(state, (local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1, local_t2p_l2711_8a6a3db1e7_2, local_t2p_l2712_173d379e21_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2709_eb56a9f3e5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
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

_linked_fn_resource_0_mjs_t2p_call_22220____fcaba274de = False
def fn_resource_0_mjs_t2p_call_22220____fcaba274de(state, local_t2p_l3183_acf21de5dd_0, local_t2p_l3184_c8889b45c8_1, local_t2p_l3185_a63379f993_2):
    "Generated function: fn_resource_0_mjs_t2p_call_22220____fcaba274de"
    global _linked_fn_resource_0_mjs_t2p_call_22220____fcaba274de, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_22220____fcaba274de:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_22220____fcaba274de = True
    with state._heap.frame(state, (local_t2p_l3183_acf21de5dd_0, local_t2p_l3184_c8889b45c8_1, local_t2p_l3185_a63379f993_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3183_acf21de5dd_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3184_c8889b45c8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_method_22220____3d1a1a937e(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_23553____8248d70cc7 = False
def fn_resource_0_mjs_t2p_fn_23553____8248d70cc7(state, local_t2p_l3240_5ba4a7421c_0, local_t2p_l3241_7e66dcc557_1, local_t2p_l3242_1bd6788164_2, local_t2p_l3243_a3f2d213e8_3, local_t2p_l3244_26532435f3_4, local_t2p_l3245_dbf40dde5a_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_23553____8248d70cc7"
    global _linked_fn_resource_0_mjs_t2p_fn_23553____8248d70cc7, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_23553____8248d70cc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_23553____8248d70cc7 = True
    with state._heap.frame(state, (local_t2p_l3240_5ba4a7421c_0, local_t2p_l3241_7e66dcc557_1, local_t2p_l3242_1bd6788164_2, local_t2p_l3243_a3f2d213e8_3, local_t2p_l3244_26532435f3_4, local_t2p_l3245_dbf40dde5a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3241_7e66dcc557_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l3245_dbf40dde5a_5.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("target")
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _roots.keep(_Vector([value_17], 1))
                                local_t2p_l3246_930081bc08_18 = _roots.bind(_Cell(value_18))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l3246_930081bc08_18)
                            value_21 = value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("isStyle")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(True)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_10, value_12, value_22, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3247_7657c92deb_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_27 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_27:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_28 = local_t2p_l3247_7657c92deb_25.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_29)
                                    value_31 = not (value_30)
                                    if value_31:
                                        def value_32():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_33 = local_t2p_l3245_dbf40dde5a_5.get()
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = _Cell(value_33)
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell("target")
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = _Cell("parentNode")
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_37, value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        local_t2p_l3248_bc24b03d78_39 = value_39
                                                        _roots.scopes[-1].append(local_t2p_l3248_bc24b03d78_39)
                                                    value_41 = local_t2p_l3248_bc24b03d78_39
                                                    value_42 = value_41.tag
                                                    value_43 = value_42 == 0
                                                    value_44 = value_43
                                                    if not value_43:
                                                        value_45 = local_t2p_l3248_bc24b03d78_39
                                                        value_46 = value_45.tag
                                                        value_47 = value_46 == 1
                                                        value_44 = value_47
                                                    if value_44:
                                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_49)
                                                        value_48 = value_49
                                                    else:
                                                        value_50 = local_t2p_l3248_bc24b03d78_39
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell("nodeName")
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_51, value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_48 = value_53
                                                    value_54 = _roots.keep(value_48)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = "STYLE"
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_55, value_58)
                                                value_60 = value_59
                                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_60,))
                                                _stmt_stack[-1].append(value_61)
                                                local_t2p_l3247_7657c92deb_25.value = value_61
                                        value_32()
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
                                with _roots.heap.statement_context:
                                    value_63 = local_t2p_l3247_7657c92deb_25.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_64)
                                    value_66 = not (value_65)
                                    if value_66:
                                        def value_67():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_68 = _Vector([], 0)
                                                                local_t2p_l3249_def8bdce5f_68 = _roots.bind(_Cell(value_68))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_70 = _roots.keep(local_t2p_l3249_def8bdce5f_68)
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = local_t2p_l3245_dbf40dde5a_5.get()
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = _Cell("addedNodes")
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_73, value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = _Cell(value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_71, value_76)
                                                            with _roots.heap.statement_context:
                                                                value_78 = _roots.keep(local_t2p_l3249_def8bdce5f_68)
                                                                value_79 = _Cell(value_78)
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = local_t2p_l3245_dbf40dde5a_5.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = _Cell(value_80)
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = _Cell("removedNodes")
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_79, value_84)
                                                            value_86 = _roots.keep(local_t2p_l3249_def8bdce5f_68)
                                                            value_87 = value_86
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        local_t2p_l3250_07b3ddc1e1_89 = value_89
                                                        _roots.scopes[-1].append(local_t2p_l3250_07b3ddc1e1_89)
                                                    with _roots.heap.statement_context:
                                                        value_91 = local_t2p_l3250_07b3ddc1e1_89
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = "some"
                                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_93,))
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_92, value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        local_t2p_l3251_10fe7ea290_96 = value_96
                                                        _roots.scopes[-1].append(local_t2p_l3251_10fe7ea290_96)
                                                    with _roots.heap.statement_context:
                                                        value_98 = local_t2p_l3250_07b3ddc1e1_89
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l3251_10fe7ea290_96
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_99, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        local_t2p_l3252_199b5cb9bc_102 = value_102
                                                        _roots.scopes[-1].append(local_t2p_l3252_199b5cb9bc_102)
                                                    value_104 = local_t2p_l3252_199b5cb9bc_102
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = local_t2p_l3250_07b3ddc1e1_89
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l3251_10fe7ea290_96
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_110 = local_t2p_l3241_7e66dcc557_1.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = _Cell(value_110)
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = _Cell(value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = _roots.keep(_Vector([value_113], 1))
                                                            local_t2p_l3253_937408518c_114 = _roots.bind(_Cell(value_114))
                                                        value_116 = _roots.keep(local_t2p_l3253_937408518c_114)
                                                        value_117 = value_116
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_105, value_107, value_109, value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = value_119
                                                local_t2p_l3247_7657c92deb_25.value = value_120
                                        value_67()
                                    else:
                                        def value_121():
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
                                        value_121()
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
                    value_122 = local_t2p_l3247_7657c92deb_25.get()
                    _stmt_stack[-1].append(value_122)
                    value_123 = value_122
                _roots.operands[0].append(value_123)
                return value_123
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_24873____e239c4b716 = False
def fn_resource_0_mjs_t2p_method_24873____e239c4b716(state, local_t2p_l3450_4d56c8ac06_0, local_t2p_l3451_d935fdf43f_1, local_t2p_l3452_c8393e8ce0_2, local_t2p_l3453_36e3b45c01_3, local_t2p_l3454_e1ee2b0f22_4, local_t2p_l3455_4a2a5aa69a_5):
    "Generated function: fn_resource_0_mjs_t2p_method_24873____e239c4b716"
    global _linked_fn_resource_0_mjs_t2p_method_24873____e239c4b716, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_24873____e239c4b716:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_24873____e239c4b716 = True
    with state._heap.frame(state, (local_t2p_l3450_4d56c8ac06_0, local_t2p_l3451_d935fdf43f_1, local_t2p_l3452_c8393e8ce0_2, local_t2p_l3453_36e3b45c01_3, local_t2p_l3454_e1ee2b0f22_4, local_t2p_l3455_4a2a5aa69a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("body")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3456_e2f22c3609_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l3455_4a2a5aa69a_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("styleObserver")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l3457_b763ec8194_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l3457_b763ec8194_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l3457_b763ec8194_14
                    value_17 = value_16.tag
                    value_18 = value_17 == 0
                    value_19 = value_18
                    if not value_18:
                        value_20 = local_t2p_l3457_b763ec8194_14
                        value_21 = value_20.tag
                        value_22 = value_21 == 1
                        value_19 = value_22
                    if value_19:
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_24)
                        value_23 = value_24
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l3457_b763ec8194_14
                                local_t2p_l3458_696b705923_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l3458_696b705923_25)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l3458_696b705923_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = "disconnect"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_29,))
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_28, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l3459_74a0134125_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l3459_74a0134125_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l3458_696b705923_25
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l3459_74a0134125_32
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l3460_6f95e04e75_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l3460_6f95e04e75_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l3460_6f95e04e75_38
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l3458_696b705923_25
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l3459_74a0134125_32
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                try:
                                    value_46 = _Vector([], 0)
                                    local_t2p_l3461_0318d228cb_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = _roots.keep(local_t2p_l3461_0318d228cb_46)
                                value_49 = value_48
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_41, value_43, value_45, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = value_51
                        value_23 = value_52
                    value_53 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_54 = local_t2p_l3455_4a2a5aa69a_5.get()
                        local_t2p_l3462_c8c926eca0_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l3462_c8c926eca0_54)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_56 = "styleObserver"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_56,))
                        local_t2p_l3463_1e9ec76b6c_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l3463_1e9ec76b6c_57)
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
                                    value_59 = 0.0
                                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_59,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61
                            local_t2p_l3464_8349e618b6_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l3464_8349e618b6_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l3462_c8c926eca0_54
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l3463_1e9ec76b6c_57
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l3464_8349e618b6_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_65, value_67, value_69, value_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l3464_8349e618b6_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_75 = _Cell("document")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(True)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("documentElement")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("style")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l3465_85793c6c64_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l3465_85793c6c64_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l3465_85793c6c64_83
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = "removeProperty"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_86, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l3466_787f682176_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l3466_787f682176_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l3465_85793c6c64_83
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l3466_787f682176_90
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_93, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l3467_f6af81faf5_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l3467_f6af81faf5_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = local_t2p_l3467_f6af81faf5_96
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l3465_85793c6c64_83
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l3466_787f682176_90
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    with _roots.heap.scope_context:
                        try:
                            value_104 = "color-scheme"
                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_104,))
                            value_106 = _Cell(value_105)
                            value_107 = _Vector([value_106], 1)
                            local_t2p_l3468_40c44088df_107 = _roots.bind(_Cell(value_107))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = _roots.keep(local_t2p_l3468_40c44088df_107)
                        value_110 = value_109
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_99, value_101, value_103, value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = value_112
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_114 = _Cell("document")
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(True)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_114, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("documentElement")
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_117, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l3469_9b2211ab75_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l3469_9b2211ab75_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l3469_9b2211ab75_119
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = "removeAttribute"
                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_123,))
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_122, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l3470_fcc3c1e2c8_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l3470_fcc3c1e2c8_126)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l3469_9b2211ab75_119
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l3470_fcc3c1e2c8_126
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_129, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l3471_cc85743ba9_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l3471_cc85743ba9_132)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = local_t2p_l3471_cc85743ba9_132
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = local_t2p_l3469_9b2211ab75_119
                    value_137 = _Cell(value_136)
                    _stmt_stack[-1].append(value_137)
                    value_138 = local_t2p_l3470_fcc3c1e2c8_126
                    value_139 = _Cell(value_138)
                    _stmt_stack[-1].append(value_139)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_140 = local_t2p_l3452_c8393e8ce0_2.get()
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _roots.keep(_Vector([value_143], 1))
                            local_t2p_l3472_a9e5dc2c64_144 = _roots.bind(_Cell(value_144))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_146 = _roots.keep(local_t2p_l3472_a9e5dc2c64_144)
                        value_147 = value_146
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_135, value_137, value_139, value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = value_149
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l3456_e2f22c3609_9.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("document")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(True)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("body")
                _stmt_stack[-1].append(value_157)
                value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_156, value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_152, value_159)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_161 = local_t2p_l3456_e2f22c3609_9.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l3473_7292f3eb38_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l3473_7292f3eb38_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l3473_7292f3eb38_163
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = "removeAttribute"
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_167,))
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_166, value_169)
                        _stmt_stack[-1].append(value_170)
                        local_t2p_l3474_a584154a04_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l3474_a584154a04_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l3473_7292f3eb38_163
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l3474_a584154a04_170
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_173, value_175)
                        _stmt_stack[-1].append(value_176)
                        local_t2p_l3475_2c9769854e_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l3475_2c9769854e_176)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_178 = local_t2p_l3475_2c9769854e_176
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = local_t2p_l3473_7292f3eb38_163
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = local_t2p_l3474_a584154a04_170
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_184 = local_t2p_l3451_d935fdf43f_1.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _roots.keep(_Vector([value_187], 1))
                            local_t2p_l3476_289290005a_188 = _roots.bind(_Cell(value_188))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_190 = _roots.keep(local_t2p_l3476_289290005a_188)
                        value_191 = value_190
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_179, value_181, value_183, value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = value_193
            except (_Return, _Thrown) as _stmt_error:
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
                                value_195 = _Cell("Object")
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(True)
                                _stmt_stack[-1].append(value_196)
                                value_197 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_195, value_196)
                                _stmt_stack[-1].append(value_197)
                                local_t2p_l3477_56ed6d0db1_197 = value_197
                                _roots.scopes[-1].append(local_t2p_l3477_56ed6d0db1_197)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_199 = local_t2p_l3477_56ed6d0db1_197
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = "values"
                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_201,))
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_200, value_203)
                                _stmt_stack[-1].append(value_204)
                                local_t2p_l3478_580a49d891_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l3478_580a49d891_204)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l3477_56ed6d0db1_197
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = local_t2p_l3478_580a49d891_204
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_207, value_209)
                                _stmt_stack[-1].append(value_210)
                                local_t2p_l3479_a63f242e84_210 = value_210
                                _roots.scopes[-1].append(local_t2p_l3479_a63f242e84_210)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_212 = local_t2p_l3479_a63f242e84_210
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = local_t2p_l3477_56ed6d0db1_197
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = local_t2p_l3478_580a49d891_204
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_218 = local_t2p_l3453_36e3b45c01_3.get()
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _roots.keep(_Vector([value_221], 1))
                                    local_t2p_l3480_6338e68385_222 = _roots.bind(_Cell(value_222))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_224 = _roots.keep(local_t2p_l3480_6338e68385_222)
                                value_225 = value_224
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_213, value_215, value_217, value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = value_227
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l3481_3b3fd71662_230 = _roots.bind(_Cell(value_230))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l3481_3b3fd71662_230.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(0.0)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_233, value_234)
                        local_t2p_l3482_dd2b0a5e65_235 = value_235
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_237 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_239 = local_t2p_l3482_dd2b0a5e65_235
                                            value_240 = value_239 >= 0.0
                                            value_241 = value_240
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_241:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l3482_dd2b0a5e65_235
                                                _stmt_stack.append([])
                                                try:
                                                    value_243 = local_t2p_l3481_3b3fd71662_230.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l3482_dd2b0a5e65_235
                                                    value_246 = _Cell(value_245)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_244, value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = _Cell(value_247)
                                                    _stmt_stack[-1].append(value_248)
                                                    value_249 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_248)
                                                    local_t2p_l3483_3c1bd7feed_249 = value_249
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_251 = local_t2p_l3456_e2f22c3609_9.get()
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = _Cell(value_251)
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = _Cell("style")
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_254, value_255)
                                                            _stmt_stack[-1].append(value_256)
                                                            local_t2p_l3484_e0dc724026_256 = value_256
                                                            _roots.scopes[-1].append(local_t2p_l3484_e0dc724026_256)
                                                        with _roots.heap.statement_context:
                                                            value_258 = local_t2p_l3484_e0dc724026_256
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = "removeProperty"
                                                            value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_260,))
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = _Cell(value_261)
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_259, value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            local_t2p_l3485_8a50f1b1b8_263 = value_263
                                                            _roots.scopes[-1].append(local_t2p_l3485_8a50f1b1b8_263)
                                                        with _roots.heap.statement_context:
                                                            value_265 = local_t2p_l3484_e0dc724026_256
                                                            value_266 = _Cell(value_265)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = local_t2p_l3485_8a50f1b1b8_263
                                                            value_268 = _Cell(value_267)
                                                            _stmt_stack[-1].append(value_268)
                                                            value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_266, value_268)
                                                            _stmt_stack[-1].append(value_269)
                                                            local_t2p_l3486_cfc5e0bb64_269 = value_269
                                                            _roots.scopes[-1].append(local_t2p_l3486_cfc5e0bb64_269)
                                                        value_271 = local_t2p_l3486_cfc5e0bb64_269
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = local_t2p_l3484_e0dc724026_256
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = local_t2p_l3485_8a50f1b1b8_263
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_277 = local_t2p_l3483_3c1bd7feed_249
                                                                value_278 = value_277
                                                                value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_278,))
                                                                value_280 = _Cell(value_279)
                                                                value_281 = _Vector([value_280], 1)
                                                                local_t2p_l3487_0ae059df84_281 = _roots.bind(_Cell(value_281))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_283 = _roots.keep(local_t2p_l3487_0ae059df84_281)
                                                            value_284 = value_283
                                                        value_285 = _Cell(value_284)
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_272, value_274, value_276, value_285)
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = value_286
                                            value_242()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_288():
                                                nonlocal local_t2p_l3482_dd2b0a5e65_235
                                                _stmt_stack.append([])
                                                try:
                                                    value_289 = local_t2p_l3481_3b3fd71662_230.get()
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell(value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = local_t2p_l3482_dd2b0a5e65_235
                                                    value_292 = value_291 + 1.0
                                                    value_293 = _Cell(value_292)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_290, value_293)
                                                    local_t2p_l3482_dd2b0a5e65_235 = value_294
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_288()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_238:
                                if value_238.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3488_9ce0153910_294 = _roots.bind(_Cell(value_238.value))
                                        with _roots.heap.statement_context:
                                            value_296 = None
                                            try:
                                                try:
                                                    def value_298():
                                                        nonlocal local_t2p_l3482_dd2b0a5e65_235
                                                        with _roots.heap.statement_context:
                                                            value_299 = local_t2p_l3481_3b3fd71662_230.get()
                                                            _stmt_stack[-1].append(value_299)
                                                            value_300 = _Cell(value_299)
                                                            _stmt_stack[-1].append(value_300)
                                                            value_301 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_300)
                                                    value_298()
                                                except _Thrown as value_297:
                                                    if value_297.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3489_24a0ce6706_301 = _roots.bind(_Cell(value_297.value))
                                                    else:
                                                        raise
                                            except BaseException as value_297:
                                                value_296 = value_297
                                            if not isinstance(value_296, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_296):
                                                        pass
                                                except BaseException as value_297:
                                                    value_296 = value_297
                                            if value_296 is not None:
                                                raise value_296
                                        _stmt_stack.append([])
                                        try:
                                            value_303 = local_t2p_l3488_9ce0153910_294.get()
                                            _stmt_stack[-1].append(value_303)
                                            raise _Thrown("_exception_1aae260824799b", value_303, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_238:
                            value_237 = value_238
                        if not isinstance(value_237, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_237):
                                    _stmt_stack.append([])
                                    try:
                                        value_304 = local_t2p_l3481_3b3fd71662_230.get()
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = _Cell(value_304)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_305)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_238:
                                value_237 = value_238
                        if value_237 is not None:
                            raise value_237
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_307 = _Cell("Object")
                                _stmt_stack[-1].append(value_307)
                                value_308 = _Cell(True)
                                _stmt_stack[-1].append(value_308)
                                value_309 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_307, value_308)
                                _stmt_stack[-1].append(value_309)
                                local_t2p_l3490_7f184011bf_309 = value_309
                                _roots.scopes[-1].append(local_t2p_l3490_7f184011bf_309)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_311 = local_t2p_l3490_7f184011bf_309
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = "values"
                                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_313,))
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_312, value_315)
                                _stmt_stack[-1].append(value_316)
                                local_t2p_l3491_9855b17314_316 = value_316
                                _roots.scopes[-1].append(local_t2p_l3491_9855b17314_316)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_318 = local_t2p_l3490_7f184011bf_309
                                value_319 = _Cell(value_318)
                                _stmt_stack[-1].append(value_319)
                                value_320 = local_t2p_l3491_9855b17314_316
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_319, value_321)
                                _stmt_stack[-1].append(value_322)
                                local_t2p_l3492_880fc14f88_322 = value_322
                                _roots.scopes[-1].append(local_t2p_l3492_880fc14f88_322)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_324 = local_t2p_l3492_880fc14f88_322
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = local_t2p_l3490_7f184011bf_309
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = local_t2p_l3491_9855b17314_316
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_330 = local_t2p_l3454_e1ee2b0f22_4.get()
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell(value_330)
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell(value_332)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _roots.keep(_Vector([value_333], 1))
                                    local_t2p_l3493_074340d6d2_334 = _roots.bind(_Cell(value_334))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_336 = _roots.keep(local_t2p_l3493_074340d6d2_334)
                                value_337 = value_336
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_325, value_327, value_329, value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = value_339
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_341)
                        _stmt_stack[-1].append(value_342)
                        local_t2p_l3494_afe5863b8a_342 = _roots.bind(_Cell(value_342))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l3494_afe5863b8a_342.get()
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell(0.0)
                        _stmt_stack[-1].append(value_346)
                        value_347 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_345, value_346)
                        local_t2p_l3495_dbe1d9045a_347 = value_347
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_349 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_351 = local_t2p_l3495_dbe1d9045a_347
                                            value_352 = value_351 >= 0.0
                                            value_353 = value_352
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_353:
                                            break
                                        try:
                                            def value_354():
                                                nonlocal local_t2p_l3495_dbe1d9045a_347
                                                _stmt_stack.append([])
                                                try:
                                                    value_355 = local_t2p_l3494_afe5863b8a_342.get()
                                                    _stmt_stack[-1].append(value_355)
                                                    value_356 = _Cell(value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = local_t2p_l3495_dbe1d9045a_347
                                                    value_358 = _Cell(value_357)
                                                    _stmt_stack[-1].append(value_358)
                                                    value_359 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_356, value_358)
                                                    _stmt_stack[-1].append(value_359)
                                                    value_360 = _Cell(value_359)
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_360)
                                                    local_t2p_l3496_5edcf3939f_361 = value_361
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_363 = local_t2p_l3456_e2f22c3609_9.get()
                                                            _stmt_stack[-1].append(value_363)
                                                            value_364 = _Cell(value_363)
                                                            _stmt_stack[-1].append(value_364)
                                                            value_365 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_364)
                                                            _stmt_stack[-1].append(value_365)
                                                            value_366 = _Cell(value_365)
                                                            _stmt_stack[-1].append(value_366)
                                                            value_367 = _Cell("style")
                                                            _stmt_stack[-1].append(value_367)
                                                            value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_366, value_367)
                                                            _stmt_stack[-1].append(value_368)
                                                            local_t2p_l3497_dbeb274dfe_368 = value_368
                                                            _roots.scopes[-1].append(local_t2p_l3497_dbeb274dfe_368)
                                                        with _roots.heap.statement_context:
                                                            value_370 = local_t2p_l3497_dbeb274dfe_368
                                                            value_371 = _Cell(value_370)
                                                            _stmt_stack[-1].append(value_371)
                                                            value_372 = "removeProperty"
                                                            value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_372,))
                                                            _stmt_stack[-1].append(value_373)
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_371, value_374)
                                                            _stmt_stack[-1].append(value_375)
                                                            local_t2p_l3498_c54e159bfa_375 = value_375
                                                            _roots.scopes[-1].append(local_t2p_l3498_c54e159bfa_375)
                                                        with _roots.heap.statement_context:
                                                            value_377 = local_t2p_l3497_dbeb274dfe_368
                                                            value_378 = _Cell(value_377)
                                                            _stmt_stack[-1].append(value_378)
                                                            value_379 = local_t2p_l3498_c54e159bfa_375
                                                            value_380 = _Cell(value_379)
                                                            _stmt_stack[-1].append(value_380)
                                                            value_381 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_378, value_380)
                                                            _stmt_stack[-1].append(value_381)
                                                            local_t2p_l3499_8388715c64_381 = value_381
                                                            _roots.scopes[-1].append(local_t2p_l3499_8388715c64_381)
                                                        value_383 = local_t2p_l3499_8388715c64_381
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = local_t2p_l3497_dbeb274dfe_368
                                                        value_386 = _Cell(value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = local_t2p_l3498_c54e159bfa_375
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_389 = local_t2p_l3496_5edcf3939f_361
                                                                value_390 = value_389
                                                                value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_390,))
                                                                value_392 = _Cell(value_391)
                                                                value_393 = _Vector([value_392], 1)
                                                                local_t2p_l3500_b6a3384e51_393 = _roots.bind(_Cell(value_393))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_395 = _roots.keep(local_t2p_l3500_b6a3384e51_393)
                                                            value_396 = value_395
                                                        value_397 = _Cell(value_396)
                                                        _stmt_stack[-1].append(value_397)
                                                        value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_384, value_386, value_388, value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = value_398
                                            value_354()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_400():
                                                nonlocal local_t2p_l3495_dbe1d9045a_347
                                                _stmt_stack.append([])
                                                try:
                                                    value_401 = local_t2p_l3494_afe5863b8a_342.get()
                                                    _stmt_stack[-1].append(value_401)
                                                    value_402 = _Cell(value_401)
                                                    _stmt_stack[-1].append(value_402)
                                                    value_403 = local_t2p_l3495_dbe1d9045a_347
                                                    value_404 = value_403 + 1.0
                                                    value_405 = _Cell(value_404)
                                                    _stmt_stack[-1].append(value_405)
                                                    value_406 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_402, value_405)
                                                    local_t2p_l3495_dbe1d9045a_347 = value_406
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_400()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_350:
                                if value_350.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3501_7d55688a56_406 = _roots.bind(_Cell(value_350.value))
                                        with _roots.heap.statement_context:
                                            value_408 = None
                                            try:
                                                try:
                                                    def value_410():
                                                        nonlocal local_t2p_l3495_dbe1d9045a_347
                                                        with _roots.heap.statement_context:
                                                            value_411 = local_t2p_l3494_afe5863b8a_342.get()
                                                            _stmt_stack[-1].append(value_411)
                                                            value_412 = _Cell(value_411)
                                                            _stmt_stack[-1].append(value_412)
                                                            value_413 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_412)
                                                    value_410()
                                                except _Thrown as value_409:
                                                    if value_409.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3502_b90e8677f0_413 = _roots.bind(_Cell(value_409.value))
                                                    else:
                                                        raise
                                            except BaseException as value_409:
                                                value_408 = value_409
                                            if not isinstance(value_408, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_408):
                                                        pass
                                                except BaseException as value_409:
                                                    value_408 = value_409
                                            if value_408 is not None:
                                                raise value_408
                                        _stmt_stack.append([])
                                        try:
                                            value_415 = local_t2p_l3501_7d55688a56_406.get()
                                            _stmt_stack[-1].append(value_415)
                                            raise _Thrown("_exception_1aae260824799b", value_415, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_350:
                            value_349 = value_350
                        if not isinstance(value_349, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_349):
                                    _stmt_stack.append([])
                                    try:
                                        value_416 = local_t2p_l3494_afe5863b8a_342.get()
                                        _stmt_stack[-1].append(value_416)
                                        value_417 = _Cell(value_416)
                                        _stmt_stack[-1].append(value_417)
                                        value_418 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_417)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_350:
                                value_349 = value_350
                        if value_349 is not None:
                            raise value_349
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_419 = local_t2p_l3455_4a2a5aa69a_5.get()
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell("appliedTokens")
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_420, value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_423)
                        _stmt_stack[-1].append(value_424)
                        local_t2p_l3503_b2e1ac67d3_424 = _roots.bind(_Cell(value_424))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_426 = local_t2p_l3503_b2e1ac67d3_424.get()
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell(0.0)
                        _stmt_stack[-1].append(value_428)
                        value_429 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_427, value_428)
                        local_t2p_l3504_3c974b26ad_429 = value_429
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_431 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_433 = local_t2p_l3504_3c974b26ad_429
                                            value_434 = value_433 >= 0.0
                                            value_435 = value_434
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_435:
                                            break
                                        try:
                                            def value_436():
                                                nonlocal local_t2p_l3504_3c974b26ad_429
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_437 = local_t2p_l3503_b2e1ac67d3_424.get()
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = _Cell(value_437)
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = local_t2p_l3504_3c974b26ad_429
                                                        value_440 = _Cell(value_439)
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_438, value_440)
                                                        _stmt_stack[-1].append(value_441)
                                                        local_t2p_l3505_0ef5cbbeff_441 = value_441
                                                        _roots.scopes[-1].append(local_t2p_l3505_0ef5cbbeff_441)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_443 = local_t2p_l3456_e2f22c3609_9.get()
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = _Cell(value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = _Cell(value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = _Cell("style")
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_446, value_447)
                                                                _stmt_stack[-1].append(value_448)
                                                                local_t2p_l3506_929d39f650_448 = value_448
                                                                _roots.scopes[-1].append(local_t2p_l3506_929d39f650_448)
                                                            with _roots.heap.statement_context:
                                                                value_450 = local_t2p_l3506_929d39f650_448
                                                                value_451 = _Cell(value_450)
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = "removeProperty"
                                                                value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_452,))
                                                                _stmt_stack[-1].append(value_453)
                                                                value_454 = _Cell(value_453)
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_451, value_454)
                                                                _stmt_stack[-1].append(value_455)
                                                                local_t2p_l3507_bf992c9323_455 = value_455
                                                                _roots.scopes[-1].append(local_t2p_l3507_bf992c9323_455)
                                                            with _roots.heap.statement_context:
                                                                value_457 = local_t2p_l3506_929d39f650_448
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = local_t2p_l3507_bf992c9323_455
                                                                value_460 = _Cell(value_459)
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_458, value_460)
                                                                _stmt_stack[-1].append(value_461)
                                                                local_t2p_l3508_14f6fda606_461 = value_461
                                                                _roots.scopes[-1].append(local_t2p_l3508_14f6fda606_461)
                                                            value_463 = local_t2p_l3508_14f6fda606_461
                                                            value_464 = _Cell(value_463)
                                                            _stmt_stack[-1].append(value_464)
                                                            value_465 = local_t2p_l3506_929d39f650_448
                                                            value_466 = _Cell(value_465)
                                                            _stmt_stack[-1].append(value_466)
                                                            value_467 = local_t2p_l3507_bf992c9323_455
                                                            value_468 = _Cell(value_467)
                                                            _stmt_stack[-1].append(value_468)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_469 = local_t2p_l3505_0ef5cbbeff_441
                                                                    value_470 = _Cell(value_469)
                                                                    value_471 = _Vector([value_470], 1)
                                                                    local_t2p_l3509_788933d7f7_471 = _roots.bind(_Cell(value_471))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_473 = _roots.keep(local_t2p_l3509_788933d7f7_471)
                                                                value_474 = value_473
                                                            value_475 = _Cell(value_474)
                                                            _stmt_stack[-1].append(value_475)
                                                            value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_464, value_466, value_468, value_475)
                                                            _stmt_stack[-1].append(value_476)
                                                            value_477 = value_476
                                            value_436()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_478():
                                                nonlocal local_t2p_l3504_3c974b26ad_429
                                                _stmt_stack.append([])
                                                try:
                                                    value_479 = local_t2p_l3503_b2e1ac67d3_424.get()
                                                    _stmt_stack[-1].append(value_479)
                                                    value_480 = _Cell(value_479)
                                                    _stmt_stack[-1].append(value_480)
                                                    value_481 = local_t2p_l3504_3c974b26ad_429
                                                    value_482 = value_481 + 1.0
                                                    value_483 = _Cell(value_482)
                                                    _stmt_stack[-1].append(value_483)
                                                    value_484 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_480, value_483)
                                                    local_t2p_l3504_3c974b26ad_429 = value_484
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_478()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_432:
                                if value_432.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3510_586e24daff_484 = _roots.bind(_Cell(value_432.value))
                                        with _roots.heap.statement_context:
                                            value_486 = None
                                            try:
                                                try:
                                                    def value_488():
                                                        nonlocal local_t2p_l3504_3c974b26ad_429
                                                        with _roots.heap.statement_context:
                                                            value_489 = local_t2p_l3503_b2e1ac67d3_424.get()
                                                            _stmt_stack[-1].append(value_489)
                                                            value_490 = _Cell(value_489)
                                                            _stmt_stack[-1].append(value_490)
                                                            value_491 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_490)
                                                    value_488()
                                                except _Thrown as value_487:
                                                    if value_487.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3511_9738c226ab_491 = _roots.bind(_Cell(value_487.value))
                                                    else:
                                                        raise
                                            except BaseException as value_487:
                                                value_486 = value_487
                                            if not isinstance(value_486, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_486):
                                                        pass
                                                except BaseException as value_487:
                                                    value_486 = value_487
                                            if value_486 is not None:
                                                raise value_486
                                        _stmt_stack.append([])
                                        try:
                                            value_493 = local_t2p_l3510_586e24daff_484.get()
                                            _stmt_stack[-1].append(value_493)
                                            raise _Thrown("_exception_1aae260824799b", value_493, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_432:
                            value_431 = value_432
                        if not isinstance(value_431, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_431):
                                    _stmt_stack.append([])
                                    try:
                                        value_494 = local_t2p_l3503_b2e1ac67d3_424.get()
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_495)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_432:
                                value_431 = value_432
                        if value_431 is not None:
                            raise value_431
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_497 = local_t2p_l3455_4a2a5aa69a_5.get()
                        local_t2p_l3512_a2e7c0e192_497 = value_497
                        _roots.scopes[-1].append(local_t2p_l3512_a2e7c0e192_497)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_499 = "appliedTokens"
                        value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_499,))
                        local_t2p_l3513_0910ba6052_500 = value_500
                        _roots.scopes[-1].append(local_t2p_l3513_0910ba6052_500)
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
                                    value_502 = _Vector([], 0)
                                    local_t2p_l3514_2caed95f5c_502 = _roots.bind(_Cell(value_502))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_504 = _roots.keep(local_t2p_l3514_2caed95f5c_502)
                                value_505 = value_504
                            value_506 = _Cell(value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_506)
                            _stmt_stack[-1].append(value_507)
                            local_t2p_l3515_b4677c6b58_507 = value_507
                            _roots.scopes[-1].append(local_t2p_l3515_b4677c6b58_507)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_509 = local_t2p_l3512_a2e7c0e192_497
                            value_510 = _Cell(value_509)
                            _stmt_stack[-1].append(value_510)
                            value_511 = local_t2p_l3513_0910ba6052_500
                            value_512 = _Cell(value_511)
                            _stmt_stack[-1].append(value_512)
                            value_513 = local_t2p_l3515_b4677c6b58_507
                            value_514 = _Cell(value_513)
                            _stmt_stack[-1].append(value_514)
                            value_515 = _Cell(True)
                            _stmt_stack[-1].append(value_515)
                            value_516 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_510, value_512, value_514, value_515)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_517 = local_t2p_l3515_b4677c6b58_507
                        value_518 = value_517
                    value_519 = _roots.keep(value_518)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_520 = local_t2p_l3455_4a2a5aa69a_5.get()
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = _Cell("themeColorMeta")
                        _stmt_stack[-1].append(value_522)
                        value_523 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_521, value_522)
                        _stmt_stack[-1].append(value_523)
                        local_t2p_l3516_e07b388e01_523 = value_523
                        _roots.scopes[-1].append(local_t2p_l3516_e07b388e01_523)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_525 = local_t2p_l3516_e07b388e01_523
                        value_526 = _Cell(value_525)
                        _stmt_stack[-1].append(value_526)
                        value_527 = "remove"
                        value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_527,))
                        _stmt_stack[-1].append(value_528)
                        value_529 = _Cell(value_528)
                        _stmt_stack[-1].append(value_529)
                        value_530 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_526, value_529)
                        _stmt_stack[-1].append(value_530)
                        local_t2p_l3517_1f7079b303_530 = value_530
                        _roots.scopes[-1].append(local_t2p_l3517_1f7079b303_530)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_532 = local_t2p_l3516_e07b388e01_523
                        value_533 = _Cell(value_532)
                        _stmt_stack[-1].append(value_533)
                        value_534 = local_t2p_l3517_1f7079b303_530
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        value_536 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_533, value_535)
                        _stmt_stack[-1].append(value_536)
                        local_t2p_l3518_28d777ea8c_536 = value_536
                        _roots.scopes[-1].append(local_t2p_l3518_28d777ea8c_536)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_538 = local_t2p_l3518_28d777ea8c_536
                    value_539 = _Cell(value_538)
                    _stmt_stack[-1].append(value_539)
                    value_540 = local_t2p_l3516_e07b388e01_523
                    value_541 = _Cell(value_540)
                    _stmt_stack[-1].append(value_541)
                    value_542 = local_t2p_l3517_1f7079b303_530
                    value_543 = _Cell(value_542)
                    _stmt_stack[-1].append(value_543)
                    with _roots.heap.scope_context:
                        try:
                            value_544 = _Vector([], 0)
                            local_t2p_l3519_dbdc835dd2_544 = _roots.bind(_Cell(value_544))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_546 = _roots.keep(local_t2p_l3519_dbdc835dd2_544)
                        value_547 = value_546
                    value_548 = _Cell(value_547)
                    _stmt_stack[-1].append(value_548)
                    value_549 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_539, value_541, value_543, value_548)
                    _stmt_stack[-1].append(value_549)
                    value_550 = value_549
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_551)
                raise _Return(value_551)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_ctor_23241____cc7f40e8db = False
def fn_resource_0_mjs_t2p_ctor_23241____cc7f40e8db(state, local_t2p_l3527_7d4eef1602_0, local_t2p_l3528_9cb06596b3_1, local_t2p_l3529_5a998bea3f_2, local_t2p_l3530_97c4372161_3, local_t2p_l3531_6901c8c4f6_4, local_t2p_l3532_2f2c2e7d45_5, local_t2p_l3533_c798d17733_6):
    "Generated function: fn_resource_0_mjs_t2p_ctor_23241____cc7f40e8db"
    global _linked_fn_resource_0_mjs_t2p_ctor_23241____cc7f40e8db, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_ctor_23241____cc7f40e8db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_ctor_23241____cc7f40e8db = True
    with state._heap.frame(state, (local_t2p_l3527_7d4eef1602_0, local_t2p_l3528_9cb06596b3_1, local_t2p_l3529_5a998bea3f_2, local_t2p_l3530_97c4372161_3, local_t2p_l3531_6901c8c4f6_4, local_t2p_l3532_2f2c2e7d45_5, local_t2p_l3533_c798d17733_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3532_2f2c2e7d45_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("appliedTokens")
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l3534_16c797a44f_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l3534_16c797a44f_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_9, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3532_2f2c2e7d45_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("themeColorMeta")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_20, value_21, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l3532_2f2c2e7d45_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("styleObserver")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_26, value_27, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_31 = local_t2p_l3532_2f2c2e7d45_5.get()
                        local_t2p_l3535_8cdb4e2d8a_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l3535_8cdb4e2d8a_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_33 = "themeColorMeta"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_33,))
                        local_t2p_l3536_e96ab14ec1_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l3536_e96ab14ec1_34)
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
                                    value_36 = _Cell("document")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l3537_4de6216c0f_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l3537_4de6216c0f_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l3537_4de6216c0f_38
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = "createElement"
                                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_42,))
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_41, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l3538_4638d073dd_45 = value_45
                                    _roots.scopes[-1].append(local_t2p_l3538_4638d073dd_45)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l3537_4de6216c0f_38
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l3538_4638d073dd_45
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_48, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    local_t2p_l3539_4b049d8197_51 = value_51
                                    _roots.scopes[-1].append(local_t2p_l3539_4b049d8197_51)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = local_t2p_l3539_4b049d8197_51
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l3537_4de6216c0f_38
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l3538_4638d073dd_45
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_59 = "meta"
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_59,))
                                        value_61 = _Cell(value_60)
                                        value_62 = _Vector([value_61], 1)
                                        local_t2p_l3540_d838e5a9ca_62 = _roots.bind(_Cell(value_62))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_64 = _roots.keep(local_t2p_l3540_d838e5a9ca_62)
                                    value_65 = value_64
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_54, value_56, value_58, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = value_67
                            local_t2p_l3541_d0822df176_68 = value_68
                            _roots.scopes[-1].append(local_t2p_l3541_d0822df176_68)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l3535_8cdb4e2d8a_31
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l3536_e96ab14ec1_34
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l3541_d0822df176_68
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(True)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_71, value_73, value_75, value_76)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = local_t2p_l3541_d0822df176_68
                        value_79 = value_78
                    value_80 = _roots.keep(value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_81 = local_t2p_l3532_2f2c2e7d45_5.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("themeColorMeta")
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_82, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l3542_fcfa1af462_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l3542_fcfa1af462_84)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_86 = "name"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_86,))
                        local_t2p_l3543_ede67e72dd_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l3543_ede67e72dd_87)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_89 = "theme-color"
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_89,))
                            local_t2p_l3544_2be246cb3f_90 = value_90
                            _roots.scopes[-1].append(local_t2p_l3544_2be246cb3f_90)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l3542_fcfa1af462_84
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l3543_ede67e72dd_87
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l3544_2be246cb3f_90
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_93, value_95, value_97, value_98)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_100 = local_t2p_l3544_2be246cb3f_90
                        value_101 = value_100
                    value_102 = _roots.keep(value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_103)
                return value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_35707____e344d34c27 = False
def fn_resource_0_mjs_t2p_call_35707____e344d34c27(state, local_t2p_l3688_073cd97c23_0, local_t2p_l3689_84e1075ce4_1, local_t2p_l3690_f85fe5c0f9_2, local_t2p_l3691_9acec7227e_3):
    "Generated function: fn_resource_0_mjs_t2p_call_35707____e344d34c27"
    global _linked_fn_resource_0_mjs_t2p_call_35707____e344d34c27, unit_891d62c5f64a, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_35707____e344d34c27:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_35707____e344d34c27 = True
    with state._heap.frame(state, (local_t2p_l3688_073cd97c23_0, local_t2p_l3689_84e1075ce4_1, local_t2p_l3690_f85fe5c0f9_2, local_t2p_l3691_9acec7227e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3691_9acec7227e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3688_073cd97c23_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3689_84e1075ce4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3691_9acec7227e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_35707____bcc16db222(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_construct_36593____9dcb7154c3 = False
def fn_resource_0_mjs_t2p_construct_36593____9dcb7154c3(state, local_t2p_l3807_27974be12e_0, local_t2p_l3808_832fb6602a_1, local_t2p_l3809_177c7c6a7e_2, local_t2p_l3810_4555cb7382_3, local_t2p_l3811_3d0f0b9db5_4):
    "Generated function: fn_resource_0_mjs_t2p_construct_36593____9dcb7154c3"
    global _linked_fn_resource_0_mjs_t2p_construct_36593____9dcb7154c3, unit_508c2b477129
    if not _linked_fn_resource_0_mjs_t2p_construct_36593____9dcb7154c3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        _linked_fn_resource_0_mjs_t2p_construct_36593____9dcb7154c3 = True
    with state._heap.frame(state, (local_t2p_l3807_27974be12e_0, local_t2p_l3808_832fb6602a_1, local_t2p_l3809_177c7c6a7e_2, local_t2p_l3810_4555cb7382_3, local_t2p_l3811_3d0f0b9db5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3807_27974be12e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3809_177c7c6a7e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3808_832fb6602a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3810_4555cb7382_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3811_3d0f0b9db5_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_508c2b477129.fn_resource_0_mjs_t2p_ctor_36593____e015f41bd3(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_resource_0_mjs_t2p_fn_40668____99dc852c2c = False
def fn_resource_0_mjs_t2p_fn_40668____99dc852c2c(state, local_t2p_l4144_a925c78a45_0, local_t2p_l4145_8b0ffa2aab_1, local_t2p_l4146_65b59192b6_2, local_t2p_l4147_15515b1cc0_3, local_t2p_l4148_e82a84fde1_4, local_t2p_l4149_999e790ad6_5, local_t2p_l4150_0ba721710f_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_40668____99dc852c2c"
    global _linked_fn_resource_0_mjs_t2p_fn_40668____99dc852c2c, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_40668____99dc852c2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_40668____99dc852c2c = True
    with state._heap.frame(state, (local_t2p_l4144_a925c78a45_0, local_t2p_l4145_8b0ffa2aab_1, local_t2p_l4146_65b59192b6_2, local_t2p_l4147_15515b1cc0_3, local_t2p_l4148_e82a84fde1_4, local_t2p_l4149_999e790ad6_5, local_t2p_l4150_0ba721710f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4150_0ba721710f_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("key")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l4145_8b0ffa2aab_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("key")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_15, value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4151_292d28aaaf_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4151_292d28aaaf_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l4151_292d28aaaf_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_26)
                    if value_27:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l4150_0ba721710f_6.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("options")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("priority")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l4152_1644e86969_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l4152_1644e86969_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l4152_1644e86969_35
                            value_38 = value_37.tag
                            value_39 = value_38 == 0
                            value_40 = value_39
                            if not value_39:
                                value_41 = local_t2p_l4152_1644e86969_35
                                value_42 = value_41.tag
                                value_43 = value_42 == 1
                                value_40 = value_43
                            if value_40:
                                value_45 = 0.0
                                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_45,))
                                _stmt_stack[-1].append(value_46)
                                value_44 = value_46
                            else:
                                value_47 = local_t2p_l4152_1644e86969_35
                                value_44 = value_47
                            value_48 = _roots.keep(value_44)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l4146_65b59192b6_2.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_49, value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_28 = value_56
                    else:
                        value_57 = local_t2p_l4151_292d28aaaf_23
                        value_28 = value_57
                    value_58 = _roots.keep(value_28)
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_43182____41b7fcd102 = False
def fn_resource_0_mjs_t2p_fn_43182____41b7fcd102(state, local_t2p_l4173_52b6423e01_0, local_t2p_l4174_f3975c7735_1, local_t2p_l4175_535f7753a5_2, local_t2p_l4176_2c010a75e2_3, local_t2p_l4177_5b6026507c_4, local_t2p_l4178_84265dcc3b_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_43182____41b7fcd102"
    global _linked_fn_resource_0_mjs_t2p_fn_43182____41b7fcd102, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_43182____41b7fcd102:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_43182____41b7fcd102 = True
    with state._heap.frame(state, (local_t2p_l4173_52b6423e01_0, local_t2p_l4174_f3975c7735_1, local_t2p_l4175_535f7753a5_2, local_t2p_l4176_2c010a75e2_3, local_t2p_l4177_5b6026507c_4, local_t2p_l4178_84265dcc3b_5,)) as _roots:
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
                                value_7 = local_t2p_l4177_5b6026507c_4.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell("options")
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("priority")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l4179_ded4bc8d5d_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l4179_ded4bc8d5d_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l4179_ded4bc8d5d_13
                            value_16 = value_15.tag
                            value_17 = value_16 == 0
                            value_18 = value_17
                            if not value_17:
                                value_19 = local_t2p_l4179_ded4bc8d5d_13
                                value_20 = value_19.tag
                                value_21 = value_20 == 1
                                value_18 = value_21
                            if value_18:
                                value_23 = 0.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_22 = value_24
                            else:
                                value_25 = local_t2p_l4179_ded4bc8d5d_13
                                value_22 = value_25
                            value_26 = _roots.keep(value_22)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l4178_84265dcc3b_5.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("options")
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_29, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("priority")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l4180_df8b8fd982_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l4180_df8b8fd982_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l4180_df8b8fd982_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l4180_df8b8fd982_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                value_44 = 0.0
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            else:
                                value_46 = local_t2p_l4180_df8b8fd982_34
                                value_43 = value_46
                            value_47 = _roots.keep(value_43)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSubtract_358634____b9960b8862(state, value_27, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l4181_a0673abf6f_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l4181_a0673abf6f_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l4181_a0673abf6f_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_52)
                    if value_53:
                        value_55 = local_t2p_l4181_a0673abf6f_49
                        value_54 = value_55
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l4177_5b6026507c_4.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("options")
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell("order")
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_60, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l4182_87862a8851_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l4182_87862a8851_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l4182_87862a8851_62
                            value_65 = value_64.tag
                            value_66 = value_65 == 0
                            value_67 = value_66
                            if not value_66:
                                value_68 = local_t2p_l4182_87862a8851_62
                                value_69 = value_68.tag
                                value_70 = value_69 == 1
                                value_67 = value_70
                            if value_67:
                                value_72 = 0.0
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_71 = value_73
                            else:
                                value_74 = local_t2p_l4182_87862a8851_62
                                value_71 = value_74
                            value_75 = _roots.keep(value_71)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l4178_84265dcc3b_5.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("options")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell("order")
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l4183_916ea17806_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l4183_916ea17806_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = local_t2p_l4183_916ea17806_83
                            value_86 = value_85.tag
                            value_87 = value_86 == 0
                            value_88 = value_87
                            if not value_87:
                                value_89 = local_t2p_l4183_916ea17806_83
                                value_90 = value_89.tag
                                value_91 = value_90 == 1
                                value_88 = value_91
                            if value_88:
                                value_93 = 0.0
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_92 = value_94
                            else:
                                value_95 = local_t2p_l4183_916ea17806_83
                                value_92 = value_95
                            value_96 = _roots.keep(value_92)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSubtract_358634____b9960b8862(state, value_76, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_54 = value_98
                    value_99 = _roots.keep(value_54)
                _roots.operands[0].append(value_99)
                return value_99
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_44773____e80d91778e = False
def fn_resource_0_mjs_t2p_call_44773____e80d91778e(state, local_t2p_l4886_e07747d034_0, local_t2p_l4887_27d478ec9a_1, local_t2p_l4888_7ca8987f92_2, local_t2p_l4889_63405aa59b_3, local_t2p_l4890_1644340970_4):
    "Generated function: fn_resource_0_mjs_t2p_call_44773____e80d91778e"
    global _linked_fn_resource_0_mjs_t2p_call_44773____e80d91778e, unit_f27a6b9cd6f7, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_44773____e80d91778e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_44773____e80d91778e = True
    with state._heap.frame(state, (local_t2p_l4886_e07747d034_0, local_t2p_l4887_27d478ec9a_1, local_t2p_l4888_7ca8987f92_2, local_t2p_l4889_63405aa59b_3, local_t2p_l4890_1644340970_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4886_e07747d034_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4887_27d478ec9a_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4888_7ca8987f92_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4889_63405aa59b_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4890_1644340970_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_method_44773____95df3151b6(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_46674____e6b8618e4f = False
def fn_resource_0_mjs_t2p_method_46674____e6b8618e4f(state, local_t2p_l4891_3cbce3f29a_0, local_t2p_l4892_4899669424_1, local_t2p_l4893_a11011b32d_2, local_t2p_l4894_ef1340cc76_3, local_t2p_l4895_49a31a919b_4):
    "Generated function: fn_resource_0_mjs_t2p_method_46674____e6b8618e4f"
    global _linked_fn_resource_0_mjs_t2p_method_46674____e6b8618e4f, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_46674____e6b8618e4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_46674____e6b8618e4f = True
    with state._heap.frame(state, (local_t2p_l4891_3cbce3f29a_0, local_t2p_l4892_4899669424_1, local_t2p_l4893_a11011b32d_2, local_t2p_l4894_ef1340cc76_3, local_t2p_l4895_49a31a919b_4,)) as _roots:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_6 = local_t2p_l4894_ef1340cc76_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("records")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l4896_41467340ac_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l4896_41467340ac_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l4896_41467340ac_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l4897_ff44e36c1f_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l4897_ff44e36c1f_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l4896_41467340ac_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l4897_ff44e36c1f_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l4898_f74b52ea0f_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l4898_f74b52ea0f_22)
                                    value_24 = local_t2p_l4898_f74b52ea0f_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l4896_41467340ac_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l4897_ff44e36c1f_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l4895_49a31a919b_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l4899_7bdbeac09d_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l4899_7bdbeac09d_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l4900_ab49ce3fc1_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l4900_ab49ce3fc1_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l4900_ab49ce3fc1_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l4900_ab49ce3fc1_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l4900_ab49ce3fc1_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("declarationEpoch")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l4901_addf4de9f4_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l4901_addf4de9f4_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l4901_addf4de9f4_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l4901_addf4de9f4_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = 0.0
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_62 = value_64
                    else:
                        value_65 = local_t2p_l4901_addf4de9f4_53
                        value_62 = value_65
                    value_66 = _roots.keep(value_62)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_46987____287d72503e = False
def fn_resource_0_mjs_t2p_call_46987____287d72503e(state, local_t2p_l4992_a54e8a09a6_0, local_t2p_l4993_c1ea911e88_1, local_t2p_l4994_f9fa0f8469_2, local_t2p_l4995_e2fd13509d_3, local_t2p_l4996_fe056ef140_4):
    "Generated function: fn_resource_0_mjs_t2p_call_46987____287d72503e"
    global _linked_fn_resource_0_mjs_t2p_call_46987____287d72503e, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_46987____287d72503e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_46987____287d72503e = True
    with state._heap.frame(state, (local_t2p_l4992_a54e8a09a6_0, local_t2p_l4993_c1ea911e88_1, local_t2p_l4994_f9fa0f8469_2, local_t2p_l4995_e2fd13509d_3, local_t2p_l4996_fe056ef140_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4992_a54e8a09a6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4993_c1ea911e88_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4994_f9fa0f8469_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4995_e2fd13509d_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4996_fe056ef140_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_method_46987____9a86d830ff(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_47044____73a4bdae4f = False
def fn_resource_0_mjs_t2p_method_47044____73a4bdae4f(state, local_t2p_l5014_604d5779ed_0, local_t2p_l5015_6a75d70318_1, local_t2p_l5016_3a297eb75b_2, local_t2p_l5017_923756c6e0_3, local_t2p_l5018_1419546973_4):
    "Generated function: fn_resource_0_mjs_t2p_method_47044____73a4bdae4f"
    global _linked_fn_resource_0_mjs_t2p_method_47044____73a4bdae4f, unit_232313f05355, unit_891d62c5f64a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_47044____73a4bdae4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_47044____73a4bdae4f = True
    with state._heap.frame(state, (local_t2p_l5014_604d5779ed_0, local_t2p_l5015_6a75d70318_1, local_t2p_l5016_3a297eb75b_2, local_t2p_l5017_923756c6e0_3, local_t2p_l5018_1419546973_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l5017_923756c6e0_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("mutateListeners")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l5019_387df45591_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l5019_387df45591_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l5019_387df45591_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "add"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l5020_62e908d2eb_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l5020_62e908d2eb_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5019_387df45591_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5020_62e908d2eb_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5021_f36dc9c2ca_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5021_f36dc9c2ca_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l5021_f36dc9c2ca_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l5019_387df45591_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l5020_62e908d2eb_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l5018_1419546973_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l5022_4a32c243d8_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l5022_4a32c243d8_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_25, value_27, value_29, value_36)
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
                value_44 = local_t2p_l5014_604d5779ed_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5017_923756c6e0_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l5018_1419546973_4.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_47092____347697d097(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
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
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_47092____347697d097, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_47092____347697d097), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_method_47130____c545fb05b3 = False
def fn_resource_0_mjs_t2p_method_47130____c545fb05b3(state, local_t2p_l5028_5d81010ed6_0, local_t2p_l5029_949841633e_1, local_t2p_l5030_5ecd157035_2, local_t2p_l5031_3c8d650d3a_3, local_t2p_l5032_f0e87d3d1b_4, local_t2p_l5033_b3990c8571_5, local_t2p_l5034_edf2a2c54a_6, local_t2p_l5035_1ccbef3d73_7):
    "Generated function: fn_resource_0_mjs_t2p_method_47130____c545fb05b3"
    global _linked_fn_resource_0_mjs_t2p_method_47130____c545fb05b3, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_47130____c545fb05b3:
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_47130____c545fb05b3 = True
    with state._heap.frame(state, (local_t2p_l5028_5d81010ed6_0, local_t2p_l5029_949841633e_1, local_t2p_l5030_5ecd157035_2, local_t2p_l5031_3c8d650d3a_3, local_t2p_l5032_f0e87d3d1b_4, local_t2p_l5033_b3990c8571_5, local_t2p_l5034_edf2a2c54a_6, local_t2p_l5035_1ccbef3d73_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5035_1ccbef3d73_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("abdicate")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_13)
                if value_14:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_15 = _Cell("rec")
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(False)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            local_t2p_l5036_d34e0a64ff_17 = _roots.bind(_Cell(value_17))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_19 = local_t2p_l5031_3c8d650d3a_3.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("abdicated")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    local_t2p_l5037_db2f8a59b8_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l5037_db2f8a59b8_22)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l5037_db2f8a59b8_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = "has"
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_25, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l5038_dccd5839aa_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l5038_dccd5839aa_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l5037_db2f8a59b8_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l5038_dccd5839aa_29
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l5039_8c85573b85_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l5039_8c85573b85_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l5039_8c85573b85_35
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l5037_db2f8a59b8_22
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l5038_dccd5839aa_29
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = local_t2p_l5033_b3990c8571_5.get()
                                        value_44 = _Cell(value_43)
                                        value_45 = _Vector([value_44], 1)
                                        local_t2p_l5040_b8807351f0_45 = _roots.bind(_Cell(value_45))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_47 = _roots.keep(local_t2p_l5040_b8807351f0_45)
                                    value_48 = value_47
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_38, value_40, value_42, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_52)
                            if value_53:
                                _stmt_stack.append([])
                                try:
                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_54)
                                    raise _Return(value_54)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_55 = local_t2p_l5031_3c8d650d3a_3.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("abdicated")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_56, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l5041_c2e912a596_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l5041_c2e912a596_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l5041_c2e912a596_58
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = "add"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l5042_c6fa46c8cc_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l5042_c6fa46c8cc_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l5041_c2e912a596_58
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l5042_c6fa46c8cc_65
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_68, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l5043_ee0e7f8d26_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l5043_ee0e7f8d26_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l5043_ee0e7f8d26_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l5041_c2e912a596_58
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l5042_c6fa46c8cc_65
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = local_t2p_l5033_b3990c8571_5.get()
                                        value_80 = _Cell(value_79)
                                        value_81 = _Vector([value_80], 1)
                                        local_t2p_l5044_bbc23d999e_81 = _roots.bind(_Cell(value_81))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_83 = _roots.keep(local_t2p_l5044_bbc23d999e_81)
                                    value_84 = value_83
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_74, value_76, value_78, value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = value_86
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l5036_d34e0a64ff_17.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l5031_3c8d650d3a_3.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("records")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l5045_074f275d3f_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l5045_074f275d3f_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l5045_074f275d3f_93
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "get"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l5046_022bff1df2_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l5046_022bff1df2_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l5045_074f275d3f_93
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l5046_022bff1df2_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_103, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l5047_9d5dd1035d_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l5047_9d5dd1035d_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l5047_9d5dd1035d_106
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l5045_074f275d3f_93
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l5046_022bff1df2_100
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = local_t2p_l5032_f0e87d3d1b_4.get()
                                        value_115 = _Cell(value_114)
                                        value_116 = _Vector([value_115], 1)
                                        local_t2p_l5048_21cd978113_116 = _roots.bind(_Cell(value_116))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_118 = _roots.keep(local_t2p_l5048_21cd978113_116)
                                    value_119 = value_118
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_109, value_111, value_113, value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = value_121
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_123)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_125 = local_t2p_l5036_d34e0a64ff_17.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            with _roots.heap.scope_context:
                                try:
                                    value_129 = 0.0
                                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_129,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_131)
                                value_132 = value_131
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_128, value_133)
                            value_135 = not (value_134)
                            value_136 = value_135
                            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_136,))
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_138)
                            if value_139:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_140 = local_t2p_l5031_3c8d650d3a_3.get()
                                            local_t2p_l5049_454e55d01d_140 = value_140
                                            _roots.scopes[-1].append(local_t2p_l5049_454e55d01d_140)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_142 = local_t2p_l5049_454e55d01d_140
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = "markDirty"
                                            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_144,))
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_143, value_146)
                                            _stmt_stack[-1].append(value_147)
                                            local_t2p_l5050_1b1cd98dec_147 = value_147
                                            _roots.scopes[-1].append(local_t2p_l5050_1b1cd98dec_147)
                                        with _roots.heap.statement_context:
                                            value_149 = local_t2p_l5049_454e55d01d_140
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = local_t2p_l5050_1b1cd98dec_147
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_150, value_152)
                                            _stmt_stack[-1].append(value_153)
                                            local_t2p_l5051_f4c33507dc_153 = value_153
                                            _roots.scopes[-1].append(local_t2p_l5051_f4c33507dc_153)
                                        value_155 = local_t2p_l5051_f4c33507dc_153
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = local_t2p_l5049_454e55d01d_140
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l5050_1b1cd98dec_147
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        def value_161():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_162 = local_t2p_l5032_f0e87d3d1b_4.get()
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = local_t2p_l5036_d34e0a64ff_17.get()
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _Cell(value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _roots.keep(_Vector([value_163, value_167], 2))
                                                    local_t2p_l5052_d84e772844_168 = _roots.bind(_Cell(value_168))
                                                value_170 = _roots.keep(local_t2p_l5052_d84e772844_168)
                                                value_171 = value_170
                                            return value_171
                                        value_172 = _roots.keep(value_161())
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_156, value_158, value_160, value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = value_174
                                except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_176 = _Vector([], 0)
                                local_t2p_l5053_ea8ae35086_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_178 = _roots.keep(local_t2p_l5053_ea8ae35086_176)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l5031_3c8d650d3a_3.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell("entryErrorListeners")
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_181, value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_179, value_184)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_186 = _roots.keep(local_t2p_l5053_ea8ae35086_176)
                            value_187 = value_186
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_190)
                        _stmt_stack[-1].append(value_191)
                        local_t2p_l5054_0f1669753c_191 = _roots.bind(_Cell(value_191))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_193 = local_t2p_l5054_0f1669753c_191.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(0.0)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_194, value_195)
                        local_t2p_l5055_b3e592f4ce_196 = value_196
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_198 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_200 = local_t2p_l5055_b3e592f4ce_196
                                            value_201 = value_200 >= 0.0
                                            value_202 = value_201
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_202:
                                            break
                                        try:
                                            def value_203():
                                                nonlocal local_t2p_l5055_b3e592f4ce_196
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_204 = local_t2p_l5054_0f1669753c_191.get()
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = local_t2p_l5055_b3e592f4ce_196
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_205, value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        local_t2p_l5056_302f570620_208 = value_208
                                                        _roots.scopes[-1].append(local_t2p_l5056_302f570620_208)
                                                    with _roots.heap.statement_context:
                                                        value_210 = local_t2p_l5056_302f570620_208
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_214 = local_t2p_l5032_f0e87d3d1b_4.get()
                                                                _stmt_stack[-1].append(value_214)
                                                                value_215 = _Cell(value_214)
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = local_t2p_l5033_b3990c8571_5.get()
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = _Cell(value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                value_218 = local_t2p_l5034_edf2a2c54a_6.get()
                                                                _stmt_stack[-1].append(value_218)
                                                                value_219 = _Cell(value_218)
                                                                _stmt_stack[-1].append(value_219)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_220 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                        _stmt_stack[-1].append(value_220)
                                                                        local_t2p_l5057_a5b6d10dc4_220 = value_220
                                                                        _roots.scopes[-1].append(local_t2p_l5057_a5b6d10dc4_220)
                                                                    with _roots.heap.statement_context:
                                                                        value_222 = local_t2p_l5057_a5b6d10dc4_220
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = _Cell("abdicated")
                                                                        _stmt_stack[-1].append(value_224)
                                                                        value_225 = local_t2p_l5035_1ccbef3d73_7.get()
                                                                        _stmt_stack[-1].append(value_225)
                                                                        value_226 = _Cell(value_225)
                                                                        _stmt_stack[-1].append(value_226)
                                                                        value_227 = _Cell("abdicate")
                                                                        _stmt_stack[-1].append(value_227)
                                                                        value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_226, value_227)
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = _Cell(value_228)
                                                                        _stmt_stack[-1].append(value_229)
                                                                        value_230 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_223, value_224, value_229)
                                                                    value_231 = local_t2p_l5057_a5b6d10dc4_220
                                                                    value_232 = value_231
                                                                value_233 = _Cell(value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                value_234 = _roots.keep(_Vector([value_215, value_217, value_219, value_233], 4))
                                                                local_t2p_l5058_ebdb7a4bc4_234 = _roots.bind(_Cell(value_234))
                                                            value_236 = _roots.keep(local_t2p_l5058_ebdb7a4bc4_234)
                                                            value_237 = value_236
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = _Cell(True)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_211, value_213, value_238, value_239, value_240)
                                                        _stmt_stack[-1].append(value_241)
                                            value_203()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l5055_b3e592f4ce_196
                                                _stmt_stack.append([])
                                                try:
                                                    value_243 = local_t2p_l5054_0f1669753c_191.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l5055_b3e592f4ce_196
                                                    value_246 = value_245 + 1.0
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_244, value_247)
                                                    local_t2p_l5055_b3e592f4ce_196 = value_248
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_242()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_199:
                                if value_199.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l5059_3ecfa92a99_248 = _roots.bind(_Cell(value_199.value))
                                        with _roots.heap.statement_context:
                                            value_250 = None
                                            try:
                                                try:
                                                    def value_252():
                                                        nonlocal local_t2p_l5055_b3e592f4ce_196
                                                        with _roots.heap.statement_context:
                                                            value_253 = local_t2p_l5054_0f1669753c_191.get()
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_254)
                                                    value_252()
                                                except _Thrown as value_251:
                                                    if value_251.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l5060_5defea8beb_255 = _roots.bind(_Cell(value_251.value))
                                                    else:
                                                        raise
                                            except BaseException as value_251:
                                                value_250 = value_251
                                            if not isinstance(value_250, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_250):
                                                        pass
                                                except BaseException as value_251:
                                                    value_250 = value_251
                                            if value_250 is not None:
                                                raise value_250
                                        _stmt_stack.append([])
                                        try:
                                            value_257 = local_t2p_l5059_3ecfa92a99_248.get()
                                            _stmt_stack[-1].append(value_257)
                                            raise _Thrown("_exception_1aae260824799b", value_257, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_199:
                            value_198 = value_199
                        if not isinstance(value_198, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_198):
                                    _stmt_stack.append([])
                                    try:
                                        value_258 = local_t2p_l5054_0f1669753c_191.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_259)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_199:
                                value_198 = value_199
                        if value_198 is not None:
                            raise value_198
            _stmt_stack.append([])
            try:
                value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_261)
                raise _Return(value_261)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_47130____593b91a40d = False
def fn_resource_0_mjs_t2p_call_47130____593b91a40d(state, local_t2p_l5061_2873bc95e7_0, local_t2p_l5062_4b22123e14_1, local_t2p_l5063_32fa383298_2, local_t2p_l5064_f760c6919f_3, local_t2p_l5065_81ea81d4a1_4):
    "Generated function: fn_resource_0_mjs_t2p_call_47130____593b91a40d"
    global _linked_fn_resource_0_mjs_t2p_call_47130____593b91a40d, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_47130____593b91a40d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_47130____593b91a40d = True
    with state._heap.frame(state, (local_t2p_l5061_2873bc95e7_0, local_t2p_l5062_4b22123e14_1, local_t2p_l5063_32fa383298_2, local_t2p_l5064_f760c6919f_3, local_t2p_l5065_81ea81d4a1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5061_2873bc95e7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5062_4b22123e14_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5063_32fa383298_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5064_f760c6919f_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5065_81ea81d4a1_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5065_81ea81d4a1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5065_81ea81d4a1_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5065_81ea81d4a1_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(3.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = fn_resource_0_mjs_t2p_method_47130____c545fb05b3(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_49045____f807509d92 = False
def fn_resource_0_mjs_t2p_method_49045____f807509d92(state, local_t2p_l5327_4d1ae57109_0, local_t2p_l5328_e586eb5758_1, local_t2p_l5329_47af0fc7df_2, local_t2p_l5330_0ea2cd5bfd_3, local_t2p_l5331_015244dc99_4):
    "Generated function: fn_resource_0_mjs_t2p_method_49045____f807509d92"
    global _linked_fn_resource_0_mjs_t2p_method_49045____f807509d92, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_49045____f807509d92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_49045____f807509d92 = True
    with state._heap.frame(state, (local_t2p_l5327_4d1ae57109_0, local_t2p_l5328_e586eb5758_1, local_t2p_l5329_47af0fc7df_2, local_t2p_l5330_0ea2cd5bfd_3, local_t2p_l5331_015244dc99_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l5332_9e82840412_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l5332_9e82840412_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l5331_015244dc99_4.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("declarationListeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l5332_9e82840412_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l5333_768fa0fcb4_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l5333_768fa0fcb4_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_24, value_25)
                        local_t2p_l5334_4fda45fcc7_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l5334_4fda45fcc7_26
                                            value_31 = value_30 >= 0.0
                                            value_32 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_32:
                                            break
                                        try:
                                            def value_33():
                                                nonlocal local_t2p_l5334_4fda45fcc7_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l5333_768fa0fcb4_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l5334_4fda45fcc7_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l5335_5b7661fcfd_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l5335_5b7661fcfd_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l5335_5b7661fcfd_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l5336_3490a734fc_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l5336_3490a734fc_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l5334_4fda45fcc7_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l5333_768fa0fcb4_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l5334_4fda45fcc7_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_54, value_57)
                                                    local_t2p_l5334_4fda45fcc7_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l5337_efac68b55a_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l5334_4fda45fcc7_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l5333_768fa0fcb4_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l5338_58d95f9bbe_65 = _roots.bind(_Cell(value_61.value))
                                                    else:
                                                        raise
                                            except BaseException as value_61:
                                                value_60 = value_61
                                            if not isinstance(value_60, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_60):
                                                        pass
                                                except BaseException as value_61:
                                                    value_60 = value_61
                                            if value_60 is not None:
                                                raise value_60
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l5337_efac68b55a_58.get()
                                            _stmt_stack[-1].append(value_67)
                                            raise _Thrown("_exception_1aae260824799b", value_67, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l5333_768fa0fcb4_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_49045____ddb3b25cda = False
def fn_resource_0_mjs_t2p_call_49045____ddb3b25cda(state, local_t2p_l5339_96571e3a84_0, local_t2p_l5340_7f4817c973_1, local_t2p_l5341_3ce3d297d7_2, local_t2p_l5342_f2ef910e83_3, local_t2p_l5343_cb69975c3c_4):
    "Generated function: fn_resource_0_mjs_t2p_call_49045____ddb3b25cda"
    global _linked_fn_resource_0_mjs_t2p_call_49045____ddb3b25cda, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_49045____ddb3b25cda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_49045____ddb3b25cda = True
    with state._heap.frame(state, (local_t2p_l5339_96571e3a84_0, local_t2p_l5340_7f4817c973_1, local_t2p_l5341_3ce3d297d7_2, local_t2p_l5342_f2ef910e83_3, local_t2p_l5343_cb69975c3c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5339_96571e3a84_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5340_7f4817c973_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5341_3ce3d297d7_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5342_f2ef910e83_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5343_cb69975c3c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_resource_0_mjs_t2p_method_49045____f807509d92(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_construct_36827____81a8ed057e = False
def fn_resource_0_mjs_t2p_construct_36827____81a8ed057e(state, local_t2p_l5401_7dca04b3ea_0, local_t2p_l5402_5a0717fd74_1, local_t2p_l5403_0e5704b1fc_2, local_t2p_l5404_0330b41095_3, local_t2p_l5405_f35f4adf76_4, local_t2p_l5406_cfa1b8bb64_5):
    "Generated function: fn_resource_0_mjs_t2p_construct_36827____81a8ed057e"
    global _linked_fn_resource_0_mjs_t2p_construct_36827____81a8ed057e, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_construct_36827____81a8ed057e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_construct_36827____81a8ed057e = True
    with state._heap.frame(state, (local_t2p_l5401_7dca04b3ea_0, local_t2p_l5402_5a0717fd74_1, local_t2p_l5403_0e5704b1fc_2, local_t2p_l5404_0330b41095_3, local_t2p_l5405_f35f4adf76_4, local_t2p_l5406_cfa1b8bb64_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l5401_7dca04b3ea_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5402_5a0717fd74_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5403_0e5704b1fc_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5404_0330b41095_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5406_cfa1b8bb64_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_ctor_36827____45d43704a6(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_fn_69527____23523d7a5f = False
def fn_resource_0_mjs_t2p_fn_69527____23523d7a5f(state, local_t2p_l6758_40b1ca6a92_0, local_t2p_l6759_350185bcb7_1, local_t2p_l6760_c6cb547553_2, local_t2p_l6761_541eeaee07_3, local_t2p_l6762_8059187218_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_69527____23523d7a5f"
    global _linked_fn_resource_0_mjs_t2p_fn_69527____23523d7a5f, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_69527____23523d7a5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_69527____23523d7a5f = True
    with state._heap.frame(state, (local_t2p_l6758_40b1ca6a92_0, local_t2p_l6759_350185bcb7_1, local_t2p_l6760_c6cb547553_2, local_t2p_l6761_541eeaee07_3, local_t2p_l6762_8059187218_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l6758_40b1ca6a92_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l6763_dcf42ce335_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l6763_dcf42ce335_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6763_dcf42ce335_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "subscribe"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l6764_3a1f07900f_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l6764_3a1f07900f_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l6763_dcf42ce335_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l6764_3a1f07900f_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l6765_aaa1a3e27d_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l6765_aaa1a3e27d_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l6765_aaa1a3e27d_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l6763_dcf42ce335_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l6764_3a1f07900f_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l6762_8059187218_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l6766_d26d83382d_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l6766_d26d83382d_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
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

_linked_fn_resource_0_mjs_t2p_fn_69589____5d5af64f0a = False
def fn_resource_0_mjs_t2p_fn_69589____5d5af64f0a(state, local_t2p_l6785_c8540cd477_0, local_t2p_l6786_37456cbd10_1, local_t2p_l6787_aa661f5638_2, local_t2p_l6788_8d1a899eb0_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_69589____5d5af64f0a"
    global _linked_fn_resource_0_mjs_t2p_fn_69589____5d5af64f0a, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_69589____5d5af64f0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_69589____5d5af64f0a = True
    with state._heap.frame(state, (local_t2p_l6785_c8540cd477_0, local_t2p_l6786_37456cbd10_1, local_t2p_l6787_aa661f5638_2, local_t2p_l6788_8d1a899eb0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l6785_c8540cd477_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l6789_c6459b6493_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l6789_c6459b6493_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l6789_c6459b6493_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "getSnapshot"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l6790_b871c60107_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l6790_b871c60107_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l6789_c6459b6493_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l6790_b871c60107_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l6791_26c51cb836_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l6791_26c51cb836_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l6791_26c51cb836_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l6789_c6459b6493_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6790_b871c60107_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l6792_0ed0ad922a_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l6792_0ed0ad922a_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_70592____b55524a03a = False
def fn_resource_0_mjs_t2p_fn_70592____b55524a03a(state, local_t2p_l6875_56b59789bc_0, local_t2p_l6876_a18496cc25_1, local_t2p_l6877_0dfc253d02_2, local_t2p_l6878_83334cf74f_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_70592____b55524a03a"
    global _linked_fn_resource_0_mjs_t2p_fn_70592____b55524a03a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_70592____b55524a03a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_70592____b55524a03a = True
    with state._heap.frame(state, (local_t2p_l6875_56b59789bc_0, local_t2p_l6876_a18496cc25_1, local_t2p_l6877_0dfc253d02_2, local_t2p_l6878_83334cf74f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6878_83334cf74f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("kind")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "chain"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_9, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_71558____e69e0e4942 = False
def fn_resource_0_mjs_t2p_call_71558____e69e0e4942(state, local_t2p_l7057_52460ac236_0, local_t2p_l7058_084a31372a_1, local_t2p_l7059_9bfca27e89_2, local_t2p_l7060_058051c4f6_3, local_t2p_l7061_f5adcade20_4, local_t2p_l7062_ccc372905c_5):
    "Generated function: fn_resource_0_mjs_t2p_call_71558____e69e0e4942"
    global _linked_fn_resource_0_mjs_t2p_call_71558____e69e0e4942, unit_508c2b477129, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_71558____e69e0e4942:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_71558____e69e0e4942 = True
    with state._heap.frame(state, (local_t2p_l7057_52460ac236_0, local_t2p_l7058_084a31372a_1, local_t2p_l7059_9bfca27e89_2, local_t2p_l7060_058051c4f6_3, local_t2p_l7061_f5adcade20_4, local_t2p_l7062_ccc372905c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7057_52460ac236_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7058_084a31372a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7059_9bfca27e89_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7060_058051c4f6_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7061_f5adcade20_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(3.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(4.0)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(5.0)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(6.0)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(7.0)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(8.0)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l7062_ccc372905c_5.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(9.0)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_71558____49d3507377(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33, value_38, value_43, value_48, value_53, value_58, value_63, value_68)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_82259____94b6d4d38a = False
def fn_resource_0_mjs_t2p_call_82259____94b6d4d38a(state, local_t2p_l7950_8049cf60d5_0, local_t2p_l7951_e51704fb56_1, local_t2p_l7952_cacfc82b09_2, local_t2p_l7953_4564c29450_3, local_t2p_l7954_fe5a82550a_4, local_t2p_l7955_8aedf30841_5, local_t2p_l7956_577e4246f6_6, local_t2p_l7957_bfd9246e2c_7, local_t2p_l7958_3080726ecd_8, local_t2p_l7959_ec2f6063ae_9):
    "Generated function: fn_resource_0_mjs_t2p_call_82259____94b6d4d38a"
    global _linked_fn_resource_0_mjs_t2p_call_82259____94b6d4d38a, unit_48257737a064, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_82259____94b6d4d38a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_82259____94b6d4d38a = True
    with state._heap.frame(state, (local_t2p_l7950_8049cf60d5_0, local_t2p_l7951_e51704fb56_1, local_t2p_l7952_cacfc82b09_2, local_t2p_l7953_4564c29450_3, local_t2p_l7954_fe5a82550a_4, local_t2p_l7955_8aedf30841_5, local_t2p_l7956_577e4246f6_6, local_t2p_l7957_bfd9246e2c_7, local_t2p_l7958_3080726ecd_8, local_t2p_l7959_ec2f6063ae_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7950_8049cf60d5_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7951_e51704fb56_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7952_cacfc82b09_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7953_4564c29450_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7954_fe5a82550a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7955_8aedf30841_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7959_ec2f6063ae_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7956_577e4246f6_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7957_bfd9246e2c_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7958_3080726ecd_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7959_ec2f6063ae_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_82259____269c0d2e62(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_83418____de58ba357b = False
def fn_resource_0_mjs_t2p_fn_83418____de58ba357b(state, local_t2p_l8020_f537b73b8c_0, local_t2p_l8021_190f22b7ec_1, local_t2p_l8022_b361a5dfb3_2, local_t2p_l8023_7a5a665339_3, local_t2p_l8024_85b9e5c6cf_4, local_t2p_l8025_d5185f4699_5, local_t2p_l8026_16c53be827_6, local_t2p_l8027_effbc7f02f_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_83418____de58ba357b"
    global _linked_fn_resource_0_mjs_t2p_fn_83418____de58ba357b, unit_2d3b924127bd, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_83418____de58ba357b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_83418____de58ba357b = True
    with state._heap.frame(state, (local_t2p_l8020_f537b73b8c_0, local_t2p_l8021_190f22b7ec_1, local_t2p_l8022_b361a5dfb3_2, local_t2p_l8023_7a5a665339_3, local_t2p_l8024_85b9e5c6cf_4, local_t2p_l8025_d5185f4699_5, local_t2p_l8026_16c53be827_6, local_t2p_l8027_effbc7f02f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_9,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l8020_f537b73b8c_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell("useCallback")
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(1.0)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("error=>{host.reportEntryError(slotKey,entry,error,{abdicate:false})}")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(True)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8025_d5185f4699_5.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l8026_16c53be827_6.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l8027_effbc7f02f_7.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_83492____1f45fe1e9e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _storage._copy_1aae260824799b(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture1.get()
                                value_37 = _storage._copy_1aae260824799b(value_36, True)
                                value_38 = _Cell(value_37)
                                value_39 = capture2.get()
                                value_40 = _storage._copy_1aae260824799b(value_39, True)
                                value_41 = _Cell(value_40)
                                return value_32(value_35, value_38, value_41)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_83492____1f45fe1e9e, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_83492____1f45fe1e9e), (state, capture0, capture1, capture2,))
                        value_42 = _roots.keep(value_32(value_27, value_29, value_31))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_21, value_22, value_23, value_24, value_25, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = local_t2p_l8027_effbc7f02f_7.get()
                                value_47 = _Cell(value_46)
                                value_48 = local_t2p_l8025_d5185f4699_5.get()
                                value_49 = _Cell(value_48)
                                value_50 = local_t2p_l8026_16c53be827_6.get()
                                value_51 = _Cell(value_50)
                                value_52 = _Vector([value_47, value_49, value_51], 3)
                                local_t2p_l8028_c01bcf3527_52 = _roots.bind(_Cell(value_52))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = _roots.keep(local_t2p_l8028_c01bcf3527_52)
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _roots.keep(_Vector([value_45, value_58], 2))
                        local_t2p_l8029_102766c9fe_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l8029_102766c9fe_59)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(False)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_18, value_20, value_63, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_85287____ff0c098228 = False
def fn_resource_0_mjs_t2p_call_85287____ff0c098228(state, local_t2p_l8226_0d2bd2c82c_0, local_t2p_l8227_fe6fb0eaec_1, local_t2p_l8228_4c9bf988ac_2, local_t2p_l8229_b4ec925d88_3):
    "Generated function: fn_resource_0_mjs_t2p_call_85287____ff0c098228"
    global _linked_fn_resource_0_mjs_t2p_call_85287____ff0c098228, unit_0f7ae018257e, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_85287____ff0c098228:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_85287____ff0c098228 = True
    with state._heap.frame(state, (local_t2p_l8226_0d2bd2c82c_0, local_t2p_l8227_fe6fb0eaec_1, local_t2p_l8228_4c9bf988ac_2, local_t2p_l8229_b4ec925d88_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8229_b4ec925d88_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l8226_0d2bd2c82c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8227_fe6fb0eaec_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8229_b4ec925d88_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8229_b4ec925d88_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_85287____6600a25e71(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_resource_0_mjs_t2p_call_85545____ecc510e37c = False
def fn_resource_0_mjs_t2p_call_85545____ecc510e37c(state, local_t2p_l8277_89e88540da_0, local_t2p_l8278_9b2d7b0963_1, local_t2p_l8279_53b707878f_2, local_t2p_l8280_f1f7e67034_3, local_t2p_l8281_5eeef29081_4, local_t2p_l8282_89c7d79e81_5, local_t2p_l8283_0f840fac32_6, local_t2p_l8284_7ebb15881a_7, local_t2p_l8285_a4008fbf36_8, local_t2p_l8286_d980418465_9, local_t2p_l8287_05b8884359_10):
    "Generated function: fn_resource_0_mjs_t2p_call_85545____ecc510e37c"
    global _linked_fn_resource_0_mjs_t2p_call_85545____ecc510e37c, unit_2a4ff9200202, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_85545____ecc510e37c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_85545____ecc510e37c = True
    with state._heap.frame(state, (local_t2p_l8277_89e88540da_0, local_t2p_l8278_9b2d7b0963_1, local_t2p_l8279_53b707878f_2, local_t2p_l8280_f1f7e67034_3, local_t2p_l8281_5eeef29081_4, local_t2p_l8282_89c7d79e81_5, local_t2p_l8283_0f840fac32_6, local_t2p_l8284_7ebb15881a_7, local_t2p_l8285_a4008fbf36_8, local_t2p_l8286_d980418465_9, local_t2p_l8287_05b8884359_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8277_89e88540da_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8278_9b2d7b0963_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8279_53b707878f_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8280_f1f7e67034_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8281_5eeef29081_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8282_89c7d79e81_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8283_0f840fac32_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8287_05b8884359_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8284_7ebb15881a_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l8285_a4008fbf36_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8287_05b8884359_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8287_05b8884359_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_85545____810e15fbb7(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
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

_linked_fn_resource_0_mjs_t2p_call_85337____63a782df50 = False
def fn_resource_0_mjs_t2p_call_85337____63a782df50(state, local_t2p_l8331_145f498106_0, local_t2p_l8332_f69c03bba3_1, local_t2p_l8333_cab675d962_2, local_t2p_l8334_f317212472_3, local_t2p_l8335_1966417e4e_4, local_t2p_l8336_59c0c9c4c9_5, local_t2p_l8337_23e0a4a90e_6, local_t2p_l8338_c47464cb9a_7):
    "Generated function: fn_resource_0_mjs_t2p_call_85337____63a782df50"
    global _linked_fn_resource_0_mjs_t2p_call_85337____63a782df50, unit_48257737a064, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_85337____63a782df50:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_85337____63a782df50 = True
    with state._heap.frame(state, (local_t2p_l8331_145f498106_0, local_t2p_l8332_f69c03bba3_1, local_t2p_l8333_cab675d962_2, local_t2p_l8334_f317212472_3, local_t2p_l8335_1966417e4e_4, local_t2p_l8336_59c0c9c4c9_5, local_t2p_l8337_23e0a4a90e_6, local_t2p_l8338_c47464cb9a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8331_145f498106_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8332_f69c03bba3_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8333_cab675d962_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8334_f317212472_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l8338_c47464cb9a_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l8335_1966417e4e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8336_59c0c9c4c9_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l8337_23e0a4a90e_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l8338_c47464cb9a_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l8338_c47464cb9a_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8338_c47464cb9a_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(2.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l8338_c47464cb9a_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(3.0)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_85337____3c6d344394(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29, value_34, value_39, value_44)
                _stmt_stack[-1].append(value_45)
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

_linked_fn_resource_0_mjs_t2p_fn_87052____d57474d1ad = False
def fn_resource_0_mjs_t2p_fn_87052____d57474d1ad(state, local_t2p_l8471_658c7ebe61_0, local_t2p_l8472_2c9f4f64ba_1, local_t2p_l8473_4c57588af4_2, local_t2p_l8474_6870e16d1b_3, local_t2p_l8475_b3c04cb184_4, local_t2p_l8476_657c73fe76_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_87052____d57474d1ad"
    global _linked_fn_resource_0_mjs_t2p_fn_87052____d57474d1ad, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_87052____d57474d1ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_87052____d57474d1ad = True
    with state._heap.frame(state, (local_t2p_l8471_658c7ebe61_0, local_t2p_l8472_2c9f4f64ba_1, local_t2p_l8473_4c57588af4_2, local_t2p_l8474_6870e16d1b_3, local_t2p_l8475_b3c04cb184_4, local_t2p_l8476_657c73fe76_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l8472_2c9f4f64ba_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l8477_5a453b852b_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l8477_5a453b852b_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l8477_5a453b852b_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "subscribe"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l8478_ea71bd7024_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l8478_ea71bd7024_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l8477_5a453b852b_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l8478_ea71bd7024_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l8479_6e6445ce55_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l8479_6e6445ce55_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l8479_6e6445ce55_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l8477_5a453b852b_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l8478_ea71bd7024_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l8471_658c7ebe61_0.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l8476_657c73fe76_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l8480_233b54863c_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l8480_233b54863c_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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

_linked_fn_resource_0_mjs_t2p_fn_93008____8b45978aa3 = False
def fn_resource_0_mjs_t2p_fn_93008____8b45978aa3(state, local_t2p_l9132_c52e9f3f56_0, local_t2p_l9133_04aafaba7f_1, local_t2p_l9134_4c0550ff26_2, local_t2p_l9135_991b13b38f_3, local_t2p_l9136_bb6fcc0737_4, local_t2p_l9137_7af054f0f1_5, local_t2p_l9138_0521af2003_6, local_t2p_l9139_1dd5cedf2a_7, local_t2p_l9140_cd4eb2b2ce_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_93008____8b45978aa3"
    global _linked_fn_resource_0_mjs_t2p_fn_93008____8b45978aa3, unit_48257737a064, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_93008____8b45978aa3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_93008____8b45978aa3 = True
    with state._heap.frame(state, (local_t2p_l9132_c52e9f3f56_0, local_t2p_l9133_04aafaba7f_1, local_t2p_l9134_4c0550ff26_2, local_t2p_l9135_991b13b38f_3, local_t2p_l9136_bb6fcc0737_4, local_t2p_l9137_7af054f0f1_5, local_t2p_l9138_0521af2003_6, local_t2p_l9139_1dd5cedf2a_7, local_t2p_l9140_cd4eb2b2ce_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l9141_6e4d0bd1e1_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l9141_6e4d0bd1e1_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l9141_6e4d0bd1e1_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("renderRoot")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("renderRoot")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(2.0)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("renderRoot(host,ownerProps){return(0,react_jsx_runtime.jsx)(HostContext.Provider,{value:host,children:(0,react_jsx_runtime.jsx)(RootStandardProvider,{children:(0,react_jsx_runtime.jsx)(ScopeProvider,{scope:`session-maybe`,children:(0,react_jsx_runtime.jsx)(RootOutlet,{ownerProps})})})})}")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l9132_c52e9f3f56_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l9133_04aafaba7f_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l9134_4c0550ff26_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l9135_991b13b38f_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l9136_bb6fcc0737_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        def value_30(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5, argument6, argument7, argument8):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_93045____0884517814(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                            def clone():
                                value_31 = capture0.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture1.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture2.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture3.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture4.get()
                                value_40 = _Cell(value_39)
                                return value_30(value_32, value_34, value_36, value_38, value_40)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_93045____0884517814, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_93045____0884517814), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_41 = _roots.keep(value_30(value_21, value_23, value_25, value_27, value_29))
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_15, value_16, value_17, value_18, value_19, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_13, value_14, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l9141_6e4d0bd1e1_10
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_105334____3ed74bf61d = False
def fn_resource_0_mjs_t2p_fn_105334____3ed74bf61d(state, local_t2p_l9277_1ed97fe23b_0, local_t2p_l9278_b4db989dd9_1, local_t2p_l9279_b851c0a56c_2, local_t2p_l9280_1dc7cad8f0_3, local_t2p_l9281_503d2dd323_4, local_t2p_l9282_5ba6447dbd_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_105334____3ed74bf61d"
    global _linked_fn_resource_0_mjs_t2p_fn_105334____3ed74bf61d, unit_232313f05355, unit_2d3b924127bd, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_105334____3ed74bf61d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_105334____3ed74bf61d = True
    with state._heap.frame(state, (local_t2p_l9277_1ed97fe23b_0, local_t2p_l9278_b4db989dd9_1, local_t2p_l9279_b851c0a56c_2, local_t2p_l9280_1dc7cad8f0_3, local_t2p_l9281_503d2dd323_4, local_t2p_l9282_5ba6447dbd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("listen")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l9283_1d27d917ae_9 = value_9
                _roots.scopes[-1].append(local_t2p_l9283_1d27d917ae_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l9278_b4db989dd9_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_17)
                if value_18:
                    try:
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_19)
                        return value_19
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
                value_20 = local_t2p_l9283_1d27d917ae_9
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("listen")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("event=>{handler(event)}")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9278_b4db989dd9_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_105371____91763658c0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _storage._copy_1aae260824799b(value_30, True)
                        value_32 = _Cell(value_31)
                        return value_29(value_32)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_105371____91763658c0, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_105371____91763658c0), (state, capture0,))
                value_33 = _roots.keep(value_29(value_28))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_22, value_23, value_24, value_25, value_26, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_38 = local_t2p_l9277_1ed97fe23b_0.get()
                        local_t2p_l9284_d0593e1fc9_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l9284_d0593e1fc9_38)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l9284_d0593e1fc9_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = "addEventListener"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l9285_8c79dfc167_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l9285_8c79dfc167_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l9284_d0593e1fc9_38
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l9285_8c79dfc167_45
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l9286_11346070f3_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l9286_11346070f3_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l9286_11346070f3_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l9284_d0593e1fc9_38
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l9285_8c79dfc167_45
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_59 = "keydown"
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_59,))
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l9283_1d27d917ae_9
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l9279_b851c0a56c_2.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _roots.keep(_Vector([value_61, value_65, value_67], 3))
                            local_t2p_l9287_853e6e5306_68 = _roots.bind(_Cell(value_68))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_70 = _roots.keep(local_t2p_l9287_853e6e5306_68)
                        value_71 = value_70
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_54, value_56, value_58, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = _Cell("")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(0.0)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("()=>{doc.removeEventListener(`keydown`,listen,capture)}")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(False)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l9277_1ed97fe23b_0.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l9279_b851c0a56c_2.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l9283_1d27d917ae_9
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_105448____6ccc927bec(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _storage._copy_1aae260824799b(value_87, True)
                        value_89 = _Cell(value_88)
                        value_90 = capture1.get()
                        value_91 = _storage._copy_1aae260824799b(value_90, True)
                        value_92 = _Cell(value_91)
                        value_93 = capture2.get()
                        value_94 = _Cell(value_93)
                        return value_86(value_89, value_92, value_94)
                    return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_105448____6ccc927bec, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_105448____6ccc927bec), (state, capture0, capture1, capture2,))
                value_95 = _roots.keep(value_86(value_81, value_83, value_85))
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_75, value_76, value_77, value_78, value_79, value_96)
                _stmt_stack[-1].append(value_97)
                _roots.operands[0].append(value_97)
                return value_97
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_98)
                return value_98
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_105890____d9804b056a = False
def fn_resource_0_mjs_t2p_fn_105890____d9804b056a(state, local_t2p_l9331_d0abc7ef93_0, local_t2p_l9332_3ebe42585f_1, local_t2p_l9333_21ab36bba2_2, local_t2p_l9334_28629a63b6_3, local_t2p_l9335_a36d7aefd6_4, local_t2p_l9336_1afba73ba2_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_105890____d9804b056a"
    global _linked_fn_resource_0_mjs_t2p_fn_105890____d9804b056a, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_105890____d9804b056a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_105890____d9804b056a = True
    with state._heap.frame(state, (local_t2p_l9331_d0abc7ef93_0, local_t2p_l9332_3ebe42585f_1, local_t2p_l9333_21ab36bba2_2, local_t2p_l9334_28629a63b6_3, local_t2p_l9335_a36d7aefd6_4, local_t2p_l9336_1afba73ba2_5,)) as _roots:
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
                local_t2p_l9337_10177eb7ce_9 = value_9
                _roots.scopes[-1].append(local_t2p_l9337_10177eb7ce_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l9336_1afba73ba2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_12, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_18)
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
                value_21 = local_t2p_l9337_10177eb7ce_9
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
                                        value_23 = local_t2p_l9336_1afba73ba2_5.get()
                                        local_t2p_l9338_ba94e39e4e_23 = value_23
                                        _roots.scopes[-1].append(local_t2p_l9338_ba94e39e4e_23)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_25 = local_t2p_l9338_ba94e39e4e_23
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = "closest"
                                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_26, value_29)
                                        _stmt_stack[-1].append(value_30)
                                        local_t2p_l9339_f9f72921d9_30 = value_30
                                        _roots.scopes[-1].append(local_t2p_l9339_f9f72921d9_30)
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l9338_ba94e39e4e_23
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l9339_f9f72921d9_30
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_33, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        local_t2p_l9340_0cb725e9bf_36 = value_36
                                        _roots.scopes[-1].append(local_t2p_l9340_0cb725e9bf_36)
                                    value_38 = local_t2p_l9340_0cb725e9bf_36
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l9338_ba94e39e4e_23
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l9339_f9f72921d9_30
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = "[data-plugin]"
                                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_44,))
                                            value_46 = _Cell(value_45)
                                            value_47 = _Vector([value_46], 1)
                                            local_t2p_l9341_b8872be853_47 = _roots.bind(_Cell(value_47))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_49 = _roots.keep(local_t2p_l9341_b8872be853_47)
                                        value_50 = value_49
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_39, value_41, value_43, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = value_52
                                local_t2p_l9342_2e2895979d_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l9342_2e2895979d_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = local_t2p_l9342_2e2895979d_53
                            value_56 = value_55.tag
                            value_57 = value_56 == 0
                            value_58 = value_57
                            if not value_57:
                                value_59 = local_t2p_l9342_2e2895979d_53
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
                                        value_64 = local_t2p_l9342_2e2895979d_53
                                        local_t2p_l9343_6d2a56c4c7_64 = value_64
                                        _roots.scopes[-1].append(local_t2p_l9343_6d2a56c4c7_64)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l9343_6d2a56c4c7_64
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = "getAttribute"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_67, value_70)
                                        _stmt_stack[-1].append(value_71)
                                        local_t2p_l9344_c283ec7c2b_71 = value_71
                                        _roots.scopes[-1].append(local_t2p_l9344_c283ec7c2b_71)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_73 = local_t2p_l9343_6d2a56c4c7_64
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l9344_c283ec7c2b_71
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_74, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l9345_86437bda7f_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l9345_86437bda7f_77)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_79 = local_t2p_l9345_86437bda7f_77
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l9343_6d2a56c4c7_64
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l9344_c283ec7c2b_71
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_85 = "data-plugin"
                                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_85,))
                                            value_87 = _Cell(value_86)
                                            value_88 = _Vector([value_87], 1)
                                            local_t2p_l9346_730ce153c9_88 = _roots.bind(_Cell(value_88))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_90 = _roots.keep(local_t2p_l9346_730ce153c9_88)
                                        value_91 = value_90
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_80, value_82, value_84, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = value_93
                                value_62 = value_94
                            value_95 = _roots.keep(value_62)
                        local_t2p_l9347_08f796977e_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l9347_08f796977e_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l9347_08f796977e_95
                    value_98 = value_97.tag
                    value_99 = value_98 == 0
                    value_100 = value_99
                    if not value_99:
                        value_101 = local_t2p_l9347_08f796977e_95
                        value_102 = value_101.tag
                        value_103 = value_102 == 1
                        value_100 = value_103
                    if value_100:
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_105)
                        value_104 = value_105
                    else:
                        value_106 = local_t2p_l9347_08f796977e_95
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
                value_110 = local_t2p_l9337_10177eb7ce_9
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
                value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_113, value_115)
                value_117 = value_116
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_117,))
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_119)
                if value_120:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l9332_3ebe42585f_1.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                _stmt_stack[-1].append(value_123)
                                local_t2p_l9348_f171b4551f_123 = value_123
                                _roots.scopes[-1].append(local_t2p_l9348_f171b4551f_123)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_125 = local_t2p_l9348_f171b4551f_123
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = "removeAttribute"
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_127,))
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_126, value_129)
                                _stmt_stack[-1].append(value_130)
                                local_t2p_l9349_cb3103f01b_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l9349_cb3103f01b_130)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_132 = local_t2p_l9348_f171b4551f_123
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = local_t2p_l9349_cb3103f01b_130
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_133, value_135)
                                _stmt_stack[-1].append(value_136)
                                local_t2p_l9350_6576b5f3dc_136 = value_136
                                _roots.scopes[-1].append(local_t2p_l9350_6576b5f3dc_136)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = local_t2p_l9350_6576b5f3dc_136
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l9348_f171b4551f_123
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l9349_cb3103f01b_130
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            with _roots.heap.scope_context:
                                try:
                                    value_144 = "data-plugin"
                                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_144,))
                                    value_146 = _Cell(value_145)
                                    value_147 = _Vector([value_146], 1)
                                    local_t2p_l9351_b1c3a84e69_147 = _roots.bind(_Cell(value_147))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_149 = _roots.keep(local_t2p_l9351_b1c3a84e69_147)
                                value_150 = value_149
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_139, value_141, value_143, value_151)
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
                                value_154 = local_t2p_l9332_3ebe42585f_1.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                _stmt_stack[-1].append(value_156)
                                local_t2p_l9352_8658ee23c7_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l9352_8658ee23c7_156)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_158 = local_t2p_l9352_8658ee23c7_156
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = "setAttribute"
                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_160,))
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_159, value_162)
                                _stmt_stack[-1].append(value_163)
                                local_t2p_l9353_e00b0c981a_163 = value_163
                                _roots.scopes[-1].append(local_t2p_l9353_e00b0c981a_163)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_165 = local_t2p_l9352_8658ee23c7_156
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l9353_e00b0c981a_163
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_166, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l9354_c2138e0eed_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l9354_c2138e0eed_169)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_171 = local_t2p_l9354_c2138e0eed_169
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = local_t2p_l9352_8658ee23c7_156
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l9353_e00b0c981a_163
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
                                    value_180 = local_t2p_l9337_10177eb7ce_9
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _roots.keep(_Vector([value_179, value_183], 2))
                                    local_t2p_l9355_116729bf56_184 = _roots.bind(_Cell(value_184))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_186 = _roots.keep(local_t2p_l9355_116729bf56_184)
                                value_187 = value_186
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_172, value_174, value_176, value_188)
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
                value_191 = local_t2p_l9332_3ebe42585f_1.get()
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
                value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_197)
                value_199 = not (value_198)
                value_200 = value_199
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_200,))
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_202)
                if value_203:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_204 = local_t2p_l9331_d0abc7ef93_0.get()
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell("body")
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_205, value_206)
                                _stmt_stack[-1].append(value_207)
                                local_t2p_l9356_5bd1d9da74_207 = value_207
                                _roots.scopes[-1].append(local_t2p_l9356_5bd1d9da74_207)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_209 = local_t2p_l9356_5bd1d9da74_207
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = "append"
                                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_211,))
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_210, value_213)
                                _stmt_stack[-1].append(value_214)
                                local_t2p_l9357_4a8383c31b_214 = value_214
                                _roots.scopes[-1].append(local_t2p_l9357_4a8383c31b_214)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_216 = local_t2p_l9356_5bd1d9da74_207
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = local_t2p_l9357_4a8383c31b_214
                                value_219 = _Cell(value_218)
                                _stmt_stack[-1].append(value_219)
                                value_220 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_217, value_219)
                                _stmt_stack[-1].append(value_220)
                                local_t2p_l9358_0f865eaa63_220 = value_220
                                _roots.scopes[-1].append(local_t2p_l9358_0f865eaa63_220)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_222 = local_t2p_l9358_0f865eaa63_220
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = local_t2p_l9356_5bd1d9da74_207
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l9357_4a8383c31b_214
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_228 = local_t2p_l9332_3ebe42585f_1.get()
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _roots.keep(_Vector([value_231], 1))
                                    local_t2p_l9359_14b86dae3a_232 = _roots.bind(_Cell(value_232))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_234 = _roots.keep(local_t2p_l9359_14b86dae3a_232)
                                value_235 = value_234
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_223, value_225, value_227, value_236)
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

_linked_fn_resource_0_mjs_t2p_call_106467____a22d852f86 = False
def fn_resource_0_mjs_t2p_call_106467____a22d852f86(state, local_t2p_l9478_f547fdc96f_0, local_t2p_l9479_be1f83c591_1, local_t2p_l9480_684a1ad1bf_2, local_t2p_l9481_4aa293631b_3, local_t2p_l9482_782e24c13b_4, local_t2p_l9483_3e949f7756_5, local_t2p_l9484_4112133a3a_6):
    "Generated function: fn_resource_0_mjs_t2p_call_106467____a22d852f86"
    global _linked_fn_resource_0_mjs_t2p_call_106467____a22d852f86, unit_e8a5ae1c6959, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_106467____a22d852f86:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_106467____a22d852f86 = True
    with state._heap.frame(state, (local_t2p_l9478_f547fdc96f_0, local_t2p_l9479_be1f83c591_1, local_t2p_l9480_684a1ad1bf_2, local_t2p_l9481_4aa293631b_3, local_t2p_l9482_782e24c13b_4, local_t2p_l9483_3e949f7756_5, local_t2p_l9484_4112133a3a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l9478_f547fdc96f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9479_be1f83c591_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9480_684a1ad1bf_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9484_4112133a3a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9481_4aa293631b_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9482_782e24c13b_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9483_3e949f7756_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9484_4112133a3a_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_106467____92ab79b44e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_fn_106963____0a225025bf = False
def fn_resource_0_mjs_t2p_fn_106963____0a225025bf(state, local_t2p_l9504_6c085b3fbf_0, local_t2p_l9505_c0b136df02_1, local_t2p_l9506_e119c943aa_2, local_t2p_l9507_5df003c22c_3, local_t2p_l9508_3b708f8514_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_106963____0a225025bf"
    global _linked_fn_resource_0_mjs_t2p_fn_106963____0a225025bf, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_106963____0a225025bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_106963____0a225025bf = True
    with state._heap.frame(state, (local_t2p_l9504_6c085b3fbf_0, local_t2p_l9505_c0b136df02_1, local_t2p_l9506_e119c943aa_2, local_t2p_l9507_5df003c22c_3, local_t2p_l9508_3b708f8514_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l9505_c0b136df02_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l9509_0de0e29da7_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l9509_0de0e29da7_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l9509_0de0e29da7_8
                    value_11 = value_10.tag
                    value_12 = value_11 == 0
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l9509_0de0e29da7_8
                        value_15 = value_14.tag
                        value_16 = value_15 == 1
                        value_13 = value_16
                    if value_13:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_17 = value_18
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l9509_0de0e29da7_8
                                local_t2p_l9510_24237ae127_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l9510_24237ae127_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l9510_24237ae127_19
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = "removeEventListener"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_22, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l9511_5b7bc94e02_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l9511_5b7bc94e02_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l9510_24237ae127_19
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l9511_5b7bc94e02_26
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_29, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l9512_695ec753ad_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l9512_695ec753ad_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = local_t2p_l9512_695ec753ad_32
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l9510_24237ae127_19
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l9511_5b7bc94e02_26
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            with _roots.heap.scope_context:
                                try:
                                    value_40 = "resize"
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_40,))
                                    value_42 = _Cell(value_41)
                                    value_43 = local_t2p_l9504_6c085b3fbf_0.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = _Vector([value_42, value_44], 2)
                                    local_t2p_l9513_7617645372_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = _roots.keep(local_t2p_l9513_7617645372_45)
                                value_48 = value_47
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_35, value_37, value_39, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = value_50
                        value_17 = value_51
                    value_52 = _roots.keep(value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_113827____b44bde14e0 = False
def fn_resource_0_mjs_t2p_call_113827____b44bde14e0(state, local_t2p_l9698_d01a0ed497_0, local_t2p_l9699_8ba86a4020_1, local_t2p_l9700_988d5850b9_2, local_t2p_l9701_7a8a13fd93_3, local_t2p_l9702_1da37b5e07_4, local_t2p_l9703_d251da7b5e_5):
    "Generated function: fn_resource_0_mjs_t2p_call_113827____b44bde14e0"
    global _linked_fn_resource_0_mjs_t2p_call_113827____b44bde14e0, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_113827____b44bde14e0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_113827____b44bde14e0 = True
    with state._heap.frame(state, (local_t2p_l9698_d01a0ed497_0, local_t2p_l9699_8ba86a4020_1, local_t2p_l9700_988d5850b9_2, local_t2p_l9701_7a8a13fd93_3, local_t2p_l9702_1da37b5e07_4, local_t2p_l9703_d251da7b5e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9698_d01a0ed497_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9699_8ba86a4020_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9703_d251da7b5e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9700_988d5850b9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9701_7a8a13fd93_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_113827____bc44d66193(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_115843____9bf3fe8ea6 = False
def fn_resource_0_mjs_t2p_call_115843____9bf3fe8ea6(state, local_t2p_l9807_7b129187da_0, local_t2p_l9808_c8212d25d1_1, local_t2p_l9809_e5ff7c2c6e_2, local_t2p_l9810_a544ece10c_3, local_t2p_l9811_72303f29ef_4):
    "Generated function: fn_resource_0_mjs_t2p_call_115843____9bf3fe8ea6"
    global _linked_fn_resource_0_mjs_t2p_call_115843____9bf3fe8ea6, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_call_115843____9bf3fe8ea6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_call_115843____9bf3fe8ea6 = True
    with state._heap.frame(state, (local_t2p_l9807_7b129187da_0, local_t2p_l9808_c8212d25d1_1, local_t2p_l9809_e5ff7c2c6e_2, local_t2p_l9810_a544ece10c_3, local_t2p_l9811_72303f29ef_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9807_7b129187da_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9811_72303f29ef_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9808_c8212d25d1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9809_e5ff7c2c6e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_115843____c88b27ec44(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955 = False
def fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955(state, local_t2p_l9819_ee619ff95e_0, local_t2p_l9820_0b1b4f9b31_1, local_t2p_l9821_38939b8f45_2) -> None:
    "Generated function: fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955"
    global _linked_fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955, unit_891d62c5f64a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955 = True
    with state._heap.frame(state, (local_t2p_l9819_ee619ff95e_0, local_t2p_l9820_0b1b4f9b31_1, local_t2p_l9821_38939b8f45_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9821_38939b8f45_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9819_ee619ff95e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9820_0b1b4f9b31_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_generator_115814_1158_118ca25dd0(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_1aae260824799b(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _Cell(value_14)
                        return value_10(value_13, value_15)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_generator_115814_1158_118ca25dd0, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_generator_115814_1158_118ca25dd0), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_50962____0450be1e89 = False
def fn_resource_0_mjs_t2p_call_50962____0450be1e89(state, local_t2p_l9913_31ab5b9167_0, local_t2p_l9914_3eea7f97fd_1, local_t2p_l9915_70e011af05_2, local_t2p_l9916_1925f2ffe2_3, local_t2p_l9917_f2bfdec191_4, local_t2p_l9918_3b8488f2ac_5, local_t2p_l9919_47b5ae2679_6, local_t2p_l9920_73cd8338e8_7, local_t2p_l9921_42100aecd1_8):
    "Generated function: fn_resource_0_mjs_t2p_call_50962____0450be1e89"
    global _linked_fn_resource_0_mjs_t2p_call_50962____0450be1e89, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_50962____0450be1e89:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_50962____0450be1e89 = True
    with state._heap.frame(state, (local_t2p_l9913_31ab5b9167_0, local_t2p_l9914_3eea7f97fd_1, local_t2p_l9915_70e011af05_2, local_t2p_l9916_1925f2ffe2_3, local_t2p_l9917_f2bfdec191_4, local_t2p_l9918_3b8488f2ac_5, local_t2p_l9919_47b5ae2679_6, local_t2p_l9920_73cd8338e8_7, local_t2p_l9921_42100aecd1_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9913_31ab5b9167_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9914_3eea7f97fd_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9915_70e011af05_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9916_1925f2ffe2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9917_f2bfdec191_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9921_42100aecd1_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9918_3b8488f2ac_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9919_47b5ae2679_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9920_73cd8338e8_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_50962____fcf6c85bdd(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27)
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

_linked_fn_resource_0_mjs_t2p_fn_93935____7605809982 = False
def fn_resource_0_mjs_t2p_fn_93935____7605809982(state, local_t2p_l10642_23d186a5d5_0, local_t2p_l10643_fae4560459_1, local_t2p_l10644_21ae4197ef_2, local_t2p_l10645_77103a62f2_3, local_t2p_l10646_049085c9a3_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_93935____7605809982"
    global _linked_fn_resource_0_mjs_t2p_fn_93935____7605809982, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_93935____7605809982:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_93935____7605809982 = True
    with state._heap.frame(state, (local_t2p_l10642_23d186a5d5_0, local_t2p_l10643_fae4560459_1, local_t2p_l10644_21ae4197ef_2, local_t2p_l10645_77103a62f2_3, local_t2p_l10646_049085c9a3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10643_fae4560459_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("_rootBinding")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_94240____2aa230e99a = False
def fn_resource_0_mjs_t2p_fn_94240____2aa230e99a(state, local_t2p_l10697_c492f8c835_0, local_t2p_l10698_94800eb19a_1, local_t2p_l10699_1c48fd631c_2, local_t2p_l10700_81d6a7465f_3, local_t2p_l10701_06954157d2_4, local_t2p_l10702_02c9ba91ae_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_94240____2aa230e99a"
    global _linked_fn_resource_0_mjs_t2p_fn_94240____2aa230e99a, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_94240____2aa230e99a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_94240____2aa230e99a = True
    with state._heap.frame(state, (local_t2p_l10697_c492f8c835_0, local_t2p_l10698_94800eb19a_1, local_t2p_l10699_1c48fd631c_2, local_t2p_l10700_81d6a7465f_3, local_t2p_l10701_06954157d2_4, local_t2p_l10702_02c9ba91ae_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l10698_94800eb19a_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_scopeListeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l10703_c336940f6f_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l10703_c336940f6f_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l10703_c336940f6f_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l10704_7a708b69ef_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l10704_7a708b69ef_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l10703_c336940f6f_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l10704_7a708b69ef_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l10705_422ae8797a_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l10705_422ae8797a_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l10705_422ae8797a_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l10703_c336940f6f_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l10704_7a708b69ef_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l10699_1c48fd631c_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l10706_ff96dc537e_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l10706_ff96dc537e_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_95630____25b231084b = False
def fn_resource_0_mjs_t2p_call_95630____25b231084b(state, local_t2p_l10944_0772d5d5ba_0, local_t2p_l10945_406778face_1, local_t2p_l10946_76a60fbfc2_2, local_t2p_l10947_3f12a48df0_3, local_t2p_l10948_f72282cabf_4, local_t2p_l10949_1ba10183fb_5, local_t2p_l10950_a73436e632_6):
    "Generated function: fn_resource_0_mjs_t2p_call_95630____25b231084b"
    global _linked_fn_resource_0_mjs_t2p_call_95630____25b231084b, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_95630____25b231084b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_95630____25b231084b = True
    with state._heap.frame(state, (local_t2p_l10944_0772d5d5ba_0, local_t2p_l10945_406778face_1, local_t2p_l10946_76a60fbfc2_2, local_t2p_l10947_3f12a48df0_3, local_t2p_l10948_f72282cabf_4, local_t2p_l10949_1ba10183fb_5, local_t2p_l10950_a73436e632_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10944_0772d5d5ba_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10945_406778face_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10946_76a60fbfc2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10950_a73436e632_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10947_3f12a48df0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10948_f72282cabf_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_95630____9215ec6057(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_95848____ca7c8b584e = False
def fn_resource_0_mjs_t2p_call_95848____ca7c8b584e(state, local_t2p_l11019_df498a28db_0, local_t2p_l11020_1017808586_1, local_t2p_l11021_18da7ada2a_2, local_t2p_l11022_5d6ecfea38_3, local_t2p_l11023_f992822062_4, local_t2p_l11024_579286a1d7_5, local_t2p_l11025_7c541a90cc_6):
    "Generated function: fn_resource_0_mjs_t2p_call_95848____ca7c8b584e"
    global _linked_fn_resource_0_mjs_t2p_call_95848____ca7c8b584e, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_95848____ca7c8b584e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_95848____ca7c8b584e = True
    with state._heap.frame(state, (local_t2p_l11019_df498a28db_0, local_t2p_l11020_1017808586_1, local_t2p_l11021_18da7ada2a_2, local_t2p_l11022_5d6ecfea38_3, local_t2p_l11023_f992822062_4, local_t2p_l11024_579286a1d7_5, local_t2p_l11025_7c541a90cc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11019_df498a28db_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11020_1017808586_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11021_18da7ada2a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11025_7c541a90cc_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11022_5d6ecfea38_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11023_f992822062_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_95848____ccddeb22db(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_fn_96008____df3bf7df32 = False
def fn_resource_0_mjs_t2p_fn_96008____df3bf7df32(state, local_t2p_l11079_085adc1639_0, local_t2p_l11080_25cb45869c_1, local_t2p_l11081_be37285e1b_2, local_t2p_l11082_c2afec0379_3, local_t2p_l11083_cc0b753c61_4, local_t2p_l11084_3f233e93fe_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_96008____df3bf7df32"
    global _linked_fn_resource_0_mjs_t2p_fn_96008____df3bf7df32, unit_232313f05355, unit_2a4ff9200202, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_96008____df3bf7df32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_96008____df3bf7df32 = True
    with state._heap.frame(state, (local_t2p_l11079_085adc1639_0, local_t2p_l11080_25cb45869c_1, local_t2p_l11081_be37285e1b_2, local_t2p_l11082_c2afec0379_3, local_t2p_l11083_cc0b753c61_4, local_t2p_l11084_3f233e93fe_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l11080_25cb45869c_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_rootContributions")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l11085_9a77cf42d7_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l11085_9a77cf42d7_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l11085_9a77cf42d7_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "push"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l11086_b91753d4ae_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l11086_b91753d4ae_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l11085_9a77cf42d7_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11086_b91753d4ae_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l11087_1b9ee65861_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l11087_1b9ee65861_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l11087_1b9ee65861_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l11085_9a77cf42d7_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l11086_b91753d4ae_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l11081_be37285e1b_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l11088_b0ef432f45_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l11088_b0ef432f45_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l11080_25cb45869c_1.get()
                                    local_t2p_l11089_c120bb55a6_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l11089_c120bb55a6_42)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l11089_c120bb55a6_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = "rebuildRootBinding"
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_45, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l11090_ecf1779b1c_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l11090_ecf1779b1c_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l11089_c120bb55a6_42
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l11090_ecf1779b1c_49
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_52, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l11091_a317524c89_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l11091_a317524c89_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = local_t2p_l11091_a317524c89_55
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l11089_c120bb55a6_42
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l11090_ecf1779b1c_49
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                with _roots.heap.scope_context:
                                    try:
                                        value_63 = _Vector([], 0)
                                        local_t2p_l11092_f743e1d3e2_63 = _roots.bind(_Cell(value_63))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_65 = _roots.keep(local_t2p_l11092_f743e1d3e2_63)
                                    value_66 = value_65
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_58, value_60, value_62, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = value_68
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_41:
                        if value_41.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l11093_f06afa1a29_69 = _roots.bind(_Cell(value_41.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_71 = local_t2p_l11080_25cb45869c_1.get()
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell("_rootContributions")
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_72, value_73)
                                            _stmt_stack[-1].append(value_74)
                                            local_t2p_l11094_3bba2d1d31_74 = value_74
                                            _roots.scopes[-1].append(local_t2p_l11094_3bba2d1d31_74)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_76 = local_t2p_l11094_3bba2d1d31_74
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = "pop"
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_77, value_80)
                                            _stmt_stack[-1].append(value_81)
                                            local_t2p_l11095_0652172ced_81 = value_81
                                            _roots.scopes[-1].append(local_t2p_l11095_0652172ced_81)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_83 = local_t2p_l11094_3bba2d1d31_74
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = local_t2p_l11095_0652172ced_81
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_84, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            local_t2p_l11096_2fcbd066b8_87 = value_87
                                            _roots.scopes[-1].append(local_t2p_l11096_2fcbd066b8_87)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_89 = local_t2p_l11096_2fcbd066b8_87
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = local_t2p_l11094_3bba2d1d31_74
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = local_t2p_l11095_0652172ced_81
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        def value_95():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_96 = _Vector([], 0)
                                                    local_t2p_l11097_9369f87c4c_96 = _roots.bind(_Cell(value_96))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_98 = _roots.keep(local_t2p_l11097_9369f87c4c_96)
                                                value_99 = value_98
                                            return value_99
                                        value_100 = _roots.keep(value_95())
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_90, value_92, value_94, value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = value_102
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l11093_f06afa1a29_69.get()
                                    _stmt_stack[-1].append(value_104)
                                    raise _Thrown("_exception_1aae260824799b", value_104, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_41:
                    value_40 = value_41
                if not isinstance(value_40, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_40):
                            pass
                    except BaseException as value_41:
                        value_40 = value_41
                if value_40 is not None:
                    raise value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = _Cell("")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(0.0)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("()=>{const index=this._rootContributions.indexOf(contribution);if(index===-1)return;this._rootContributions.splice(index,1);this.rebuildRootBinding()}")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(False)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(True)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l11079_085adc1639_0.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l11080_25cb45869c_1.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l11081_be37285e1b_2.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                def value_116(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_96147____da4ccfd4f9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_117 = capture0.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture1.get()
                        value_120 = _storage._copy_1aae260824799b(value_119, True)
                        value_121 = _Cell(value_120)
                        value_122 = capture2.get()
                        value_123 = _storage._copy_1aae260824799b(value_122, True)
                        value_124 = _Cell(value_123)
                        return value_116(value_118, value_121, value_124)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_96147____da4ccfd4f9, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_96147____da4ccfd4f9), (state, capture0, capture1, capture2,))
                value_125 = _roots.keep(value_116(value_111, value_113, value_115))
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_105, value_106, value_107, value_108, value_109, value_126)
                _stmt_stack[-1].append(value_127)
                raise _Return(value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_96940____25d6d2c8f5 = False
def fn_resource_0_mjs_t2p_fn_96940____25d6d2c8f5(state, local_t2p_l11230_04b4c98b4e_0, local_t2p_l11231_c533f3058c_1, local_t2p_l11232_6cf8540aa9_2, local_t2p_l11233_c5964b24ec_3, local_t2p_l11234_f5d42100fa_4, local_t2p_l11235_ae01d340dc_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_96940____25d6d2c8f5"
    global _linked_fn_resource_0_mjs_t2p_fn_96940____25d6d2c8f5, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_96940____25d6d2c8f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_96940____25d6d2c8f5 = True
    with state._heap.frame(state, (local_t2p_l11230_04b4c98b4e_0, local_t2p_l11231_c533f3058c_1, local_t2p_l11232_6cf8540aa9_2, local_t2p_l11233_c5964b24ec_3, local_t2p_l11234_f5d42100fa_4, local_t2p_l11235_ae01d340dc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l11231_c533f3058c_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_storeScopeOwners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l11236_740cb51544_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l11236_740cb51544_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l11236_740cb51544_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "get"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l11237_50dae9f5d5_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l11237_50dae9f5d5_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l11236_740cb51544_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11237_50dae9f5d5_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l11238_a4860ed5b4_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l11238_a4860ed5b4_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l11238_a4860ed5b4_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l11236_740cb51544_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l11237_50dae9f5d5_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l11232_6cf8540aa9_2.get()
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
                            local_t2p_l11239_1876e26a67_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l11239_1876e26a67_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l11232_6cf8540aa9_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("ctx")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_43, value_48)
                value_50 = not (value_49)
                value_51 = value_50
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_51,))
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_53)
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
                        value_56 = local_t2p_l11231_c533f3058c_1.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("_storeScopeOwners")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l11240_69d4f114ed_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l11240_69d4f114ed_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l11240_69d4f114ed_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "delete"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l11241_ce56b1f3dc_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l11241_ce56b1f3dc_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l11240_69d4f114ed_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l11241_ce56b1f3dc_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l11242_8c38a144ba_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l11242_8c38a144ba_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l11242_8c38a144ba_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l11240_69d4f114ed_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l11241_ce56b1f3dc_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l11232_6cf8540aa9_2.get()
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
                            local_t2p_l11243_8c3a80f04e_85 = _roots.bind(_Cell(value_85))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_87 = _roots.keep(local_t2p_l11243_8c3a80f04e_85)
                        value_88 = value_87
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_75, value_77, value_79, value_89)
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
                        value_92 = local_t2p_l11231_c533f3058c_1.get()
                        local_t2p_l11244_34002c261c_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l11244_34002c261c_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l11244_34002c261c_92
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = "releaseStoreScope"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l11245_528671b705_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l11245_528671b705_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l11244_34002c261c_92
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l11245_528671b705_99
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_102, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l11246_c00cb5d2d0_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l11246_c00cb5d2d0_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l11246_c00cb5d2d0_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l11244_34002c261c_92
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = local_t2p_l11245_528671b705_99
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l11232_6cf8540aa9_2.get()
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
                            local_t2p_l11247_d80a1fc36a_118 = _roots.bind(_Cell(value_118))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_120 = _roots.keep(local_t2p_l11247_d80a1fc36a_118)
                        value_121 = value_120
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_108, value_110, value_112, value_122)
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

_linked_fn_resource_0_mjs_t2p_call_97903____5232bd27b1 = False
def fn_resource_0_mjs_t2p_call_97903____5232bd27b1(state, local_t2p_l11491_f012ebacef_0, local_t2p_l11492_9d7d9392e1_1, local_t2p_l11493_936679b4aa_2, local_t2p_l11494_36bb51a357_3, local_t2p_l11495_c5aea79bce_4, local_t2p_l11496_e4ad104f1f_5, local_t2p_l11497_42155b7132_6, local_t2p_l11498_3c32d1a1a0_7, local_t2p_l11499_f2bb780495_8, local_t2p_l11500_5406cdd827_9, local_t2p_l11501_4ed10aa6af_10):
    "Generated function: fn_resource_0_mjs_t2p_call_97903____5232bd27b1"
    global _linked_fn_resource_0_mjs_t2p_call_97903____5232bd27b1, unit_508c2b477129, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_97903____5232bd27b1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_97903____5232bd27b1 = True
    with state._heap.frame(state, (local_t2p_l11491_f012ebacef_0, local_t2p_l11492_9d7d9392e1_1, local_t2p_l11493_936679b4aa_2, local_t2p_l11494_36bb51a357_3, local_t2p_l11495_c5aea79bce_4, local_t2p_l11496_e4ad104f1f_5, local_t2p_l11497_42155b7132_6, local_t2p_l11498_3c32d1a1a0_7, local_t2p_l11499_f2bb780495_8, local_t2p_l11500_5406cdd827_9, local_t2p_l11501_4ed10aa6af_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l11491_f012ebacef_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11492_9d7d9392e1_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11493_936679b4aa_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11494_36bb51a357_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11495_c5aea79bce_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11496_e4ad104f1f_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11497_42155b7132_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11498_3c32d1a1a0_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l11500_5406cdd827_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l11499_f2bb780495_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l11501_4ed10aa6af_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11501_4ed10aa6af_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_508c2b477129.fn_resource_0_mjs_t2p_method_97903____df3fe92a3f(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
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

_linked_fn_resource_0_mjs_t2p_call_98007____cd21b5ce8e = False
def fn_resource_0_mjs_t2p_call_98007____cd21b5ce8e(state, local_t2p_l11593_fd3017cd41_0, local_t2p_l11594_4bcd150dbe_1, local_t2p_l11595_6d5ae59638_2, local_t2p_l11596_3dcda3a6a6_3, local_t2p_l11597_4b6afee4b5_4, local_t2p_l11598_df3ece8490_5, local_t2p_l11599_f7aee8739b_6, local_t2p_l11600_e9f8bfd370_7, local_t2p_l11601_25d35540ed_8, local_t2p_l11602_8155efdee5_9, local_t2p_l11603_3d341bdf7e_10):
    "Generated function: fn_resource_0_mjs_t2p_call_98007____cd21b5ce8e"
    global _linked_fn_resource_0_mjs_t2p_call_98007____cd21b5ce8e, unit_4c2ce7d21b60, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_98007____cd21b5ce8e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_98007____cd21b5ce8e = True
    with state._heap.frame(state, (local_t2p_l11593_fd3017cd41_0, local_t2p_l11594_4bcd150dbe_1, local_t2p_l11595_6d5ae59638_2, local_t2p_l11596_3dcda3a6a6_3, local_t2p_l11597_4b6afee4b5_4, local_t2p_l11598_df3ece8490_5, local_t2p_l11599_f7aee8739b_6, local_t2p_l11600_e9f8bfd370_7, local_t2p_l11601_25d35540ed_8, local_t2p_l11602_8155efdee5_9, local_t2p_l11603_3d341bdf7e_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l11593_fd3017cd41_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11594_4bcd150dbe_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11595_6d5ae59638_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11596_3dcda3a6a6_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11597_4b6afee4b5_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11598_df3ece8490_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11599_f7aee8739b_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11600_e9f8bfd370_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l11602_8155efdee5_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l11601_25d35540ed_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l11603_3d341bdf7e_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11603_3d341bdf7e_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_98007____98cc6fe272(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41)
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

_linked_fn_resource_0_mjs_t2p_method_98557____f2c8e119ea = False
def fn_resource_0_mjs_t2p_method_98557____f2c8e119ea(state, local_t2p_l11632_304c837cfb_0, local_t2p_l11633_6462232d71_1, local_t2p_l11634_206c650709_2, local_t2p_l11635_dfb0edf86f_3, local_t2p_l11636_b3458686d7_4, local_t2p_l11637_7bc588b758_5, local_t2p_l11638_5994f0d689_6, local_t2p_l11639_66602fb582_7, local_t2p_l11640_85adfd9c0c_8, local_t2p_l11641_f9647ba7bc_9, local_t2p_l11642_91436f38b5_10, local_t2p_l11643_075a57004c_11):
    "Generated function: fn_resource_0_mjs_t2p_method_98557____f2c8e119ea"
    global _linked_fn_resource_0_mjs_t2p_method_98557____f2c8e119ea, unit_232313f05355, unit_2d3b924127bd, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_98557____f2c8e119ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_98557____f2c8e119ea = True
    with state._heap.frame(state, (local_t2p_l11632_304c837cfb_0, local_t2p_l11633_6462232d71_1, local_t2p_l11634_206c650709_2, local_t2p_l11635_dfb0edf86f_3, local_t2p_l11636_b3458686d7_4, local_t2p_l11637_7bc588b758_5, local_t2p_l11638_5994f0d689_6, local_t2p_l11639_66602fb582_7, local_t2p_l11640_85adfd9c0c_8, local_t2p_l11641_f9647ba7bc_9, local_t2p_l11642_91436f38b5_10, local_t2p_l11643_075a57004c_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("registrant")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l11644_1917bc1c8b_15 = value_15
                _roots.scopes[-1].append(local_t2p_l11644_1917bc1c8b_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("erased")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l11645_ee8c143193_19 = value_19
                _roots.scopes[-1].append(local_t2p_l11645_ee8c143193_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("dispose")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l11646_8c4d11ca39_23 = value_23
                _roots.scopes[-1].append(local_t2p_l11646_8c4d11ca39_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("definition")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l11647_4009841871_27 = value_27
                _roots.scopes[-1].append(local_t2p_l11647_4009841871_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("disposed")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l11648_a693c855d8_31 = value_31
                _roots.scopes[-1].append(local_t2p_l11648_a693c855d8_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l11644_1917bc1c8b_15
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l11640_85adfd9c0c_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("ctx")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("fiber")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l11649_cf51a7bf44_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l11649_cf51a7bf44_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l11649_cf51a7bf44_41
                    value_44 = value_43.tag
                    value_45 = value_44 == 0
                    value_46 = value_45
                    if not value_45:
                        value_47 = local_t2p_l11649_cf51a7bf44_41
                        value_48 = value_47.tag
                        value_49 = value_48 == 1
                        value_46 = value_49
                    if value_46:
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_51)
                        value_50 = value_51
                    else:
                        value_52 = local_t2p_l11649_cf51a7bf44_41
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("name")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_50 = value_55
                    value_56 = _roots.keep(value_50)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l11645_ee8c143193_19
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l11650_65086253f8_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l11650_65086253f8_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l11650_65086253f8_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l11642_91436f38b5_10.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCopyDataProperties_3801_59c5324736(state, value_64, value_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l11650_65086253f8_61
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l11644_1917bc1c8b_15
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        with _roots.heap.scope_context:
                            try:
                                value_74 = 0.0
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_74,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_76)
                            value_77 = value_76
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_73, value_78)
                        value_80 = value_79
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_82)
                        if value_83:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l11651_96affc3718_85 = value_85
                                    _roots.scopes[-1].append(local_t2p_l11651_96affc3718_85)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_87 = local_t2p_l11651_96affc3718_85
                                value_88 = value_87
                            value_84 = value_88
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l11652_e4abfa2dcc_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l11652_e4abfa2dcc_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l11652_e4abfa2dcc_89
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l11644_1917bc1c8b_15
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_92, value_93, value_97)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_99 = local_t2p_l11652_e4abfa2dcc_89
                                value_100 = value_99
                            value_84 = value_100
                        value_101 = _Cell(value_84)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCopyDataProperties_3801_59c5324736(state, value_69, value_101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l11650_65086253f8_61
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("module")
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l11637_7bc588b758_5.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l11640_85adfd9c0c_8.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell("ctx")
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_113, value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _roots.keep(_Vector([value_116], 1))
                                local_t2p_l11653_77046b753d_117 = _roots.bind(_Cell(value_117))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_119 = _roots.keep(local_t2p_l11653_77046b753d_117)
                            value_120 = value_119
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("entryName")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(True)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_109, value_111, value_121, value_122, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_104, value_105, value_125)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = local_t2p_l11650_65086253f8_61
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_131 = local_t2p_l11646_8c4d11ca39_23
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l11640_85adfd9c0c_8.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("_core")
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_134, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l11654_28d05c33f6_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l11654_28d05c33f6_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l11654_28d05c33f6_136
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = "registerFactory"
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_139, value_142)
                        _stmt_stack[-1].append(value_143)
                        local_t2p_l11655_40bc67873e_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l11655_40bc67873e_143)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_145 = local_t2p_l11654_28d05c33f6_136
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l11655_40bc67873e_143
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_146, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l11656_f762a27577_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l11656_f762a27577_149)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = local_t2p_l11656_f762a27577_149
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = local_t2p_l11654_28d05c33f6_136
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l11655_40bc67873e_143
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_157 = local_t2p_l11645_ee8c143193_19
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l11643_075a57004c_11.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _roots.keep(_Vector([value_160, value_162], 2))
                            local_t2p_l11657_0894eaa519_163 = _roots.bind(_Cell(value_163))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_165 = _roots.keep(local_t2p_l11657_0894eaa519_163)
                        value_166 = value_165
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_152, value_154, value_156, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = value_168
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = local_t2p_l11647_4009841871_27
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l11640_85adfd9c0c_8.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("_core")
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_175, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l11658_d8d03b72e2_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l11658_d8d03b72e2_177)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_179 = local_t2p_l11658_d8d03b72e2_177
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = "factory"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_181,))
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_180, value_183)
                        _stmt_stack[-1].append(value_184)
                        local_t2p_l11659_dd1bead2de_184 = value_184
                        _roots.scopes[-1].append(local_t2p_l11659_dd1bead2de_184)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_186 = local_t2p_l11658_d8d03b72e2_177
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l11659_dd1bead2de_184
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_187, value_189)
                        _stmt_stack[-1].append(value_190)
                        local_t2p_l11660_62cba2c2f9_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l11660_62cba2c2f9_190)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_192 = local_t2p_l11660_62cba2c2f9_190
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l11658_d8d03b72e2_177
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = local_t2p_l11659_dd1bead2de_184
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_198 = local_t2p_l11642_91436f38b5_10.get()
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell("name")
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_199, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _roots.keep(_Vector([value_202], 1))
                            local_t2p_l11661_6268d295bd_203 = _roots.bind(_Cell(value_203))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_205 = _roots.keep(local_t2p_l11661_6268d295bd_203)
                        value_206 = value_205
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_193, value_195, value_197, value_207)
                    _stmt_stack[-1].append(value_208)
                    value_209 = value_208
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_210)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l11647_4009841871_27
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                with _roots.heap.scope_context:
                    try:
                        value_216 = 0.0
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_216,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_218)
                    value_219 = value_218
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_215, value_220)
                value_222 = value_221
                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_222,))
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_224)
                if value_225:
                    _stmt_stack.append([])
                    try:
                        value_226 = _Cell("Error")
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(True)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_226, value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_230 = local_t2p_l11642_91436f38b5_10.get()
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell("name")
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_231, value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_135159____e704ec50b0(state, value_234)
                                value_236 = value_235 + "\" disappeared during registration"
                                value_237 = "slot factory \"" + value_236
                                value_238 = value_237
                                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_238,))
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = _roots.keep(_Vector([value_240], 1))
                                local_t2p_l11662_cd76885d86_241 = _roots.bind(_Cell(value_241))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l11662_cd76885d86_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_229, value_245)
                        _stmt_stack[-1].append(value_246)
                        raise _Thrown("_exception_1aae260824799b", value_246, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_247 = local_t2p_l11647_4009841871_27
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("store")
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        with _roots.heap.scope_context:
                            try:
                                value_254 = 0.0
                                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_254,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_256)
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_253, value_258)
                        value_260 = not (value_259)
                        value_261 = value_260
                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_261,))
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l11663_2bbb5c4e9a_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l11663_2bbb5c4e9a_262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = local_t2p_l11663_2bbb5c4e9a_262
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_265)
                    if value_266:
                        value_268 = local_t2p_l11647_4009841871_27
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("store")
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_271, value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_131328____619f0807b1(state, value_274)
                        value_276 = value_275
                        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_276,))
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = "function"
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_279,))
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_278, value_281)
                        value_283 = not (value_282)
                        value_284 = value_283
                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_284,))
                        _stmt_stack[-1].append(value_285)
                        value_267 = value_285
                    else:
                        value_286 = local_t2p_l11663_2bbb5c4e9a_262
                        value_267 = value_286
                    value_287 = _roots.keep(value_267)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_288)
                if value_289:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_290 = local_t2p_l11640_85adfd9c0c_8.get()
                                local_t2p_l11664_648783ac06_290 = value_290
                                _roots.scopes[-1].append(local_t2p_l11664_648783ac06_290)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_292 = local_t2p_l11664_648783ac06_290
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = "_acquire"
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_294,))
                                _stmt_stack[-1].append(value_295)
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_293, value_296)
                                _stmt_stack[-1].append(value_297)
                                local_t2p_l11665_e1ab64f747_297 = value_297
                                _roots.scopes[-1].append(local_t2p_l11665_e1ab64f747_297)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_299 = local_t2p_l11664_648783ac06_290
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = local_t2p_l11665_e1ab64f747_297
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_300, value_302)
                                _stmt_stack[-1].append(value_303)
                                local_t2p_l11666_c145cac4b9_303 = value_303
                                _roots.scopes[-1].append(local_t2p_l11666_c145cac4b9_303)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_305 = local_t2p_l11666_c145cac4b9_303
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = local_t2p_l11664_648783ac06_290
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = local_t2p_l11665_e1ab64f747_297
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_311 = local_t2p_l11647_4009841871_27
                                    value_312 = _Cell(value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell("store")
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_314, value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = local_t2p_l11647_4009841871_27
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_319)
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell("scope")
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_321, value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _roots.keep(_Vector([value_317, value_324], 2))
                                    local_t2p_l11667_41458bb826_325 = _roots.bind(_Cell(value_325))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_327 = _roots.keep(local_t2p_l11667_41458bb826_325)
                                value_328 = value_327
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_306, value_308, value_310, value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = value_330
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_332 = local_t2p_l11647_4009841871_27
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell("store")
                        _stmt_stack[-1].append(value_336)
                        value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_335, value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_131328____619f0807b1(state, value_338)
                        value_340 = value_339
                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_340,))
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = "function"
                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_343,))
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_342, value_345)
                        value_347 = value_346
                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_347,))
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_349)
                        if value_350:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_351 = local_t2p_l11640_85adfd9c0c_8.get()
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell("_factoryStores")
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_352, value_353)
                                        _stmt_stack[-1].append(value_354)
                                        local_t2p_l11668_71d3fb8b2b_354 = value_354
                                        _roots.scopes[-1].append(local_t2p_l11668_71d3fb8b2b_354)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_356 = local_t2p_l11668_71d3fb8b2b_354
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = "set"
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_358,))
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell(value_359)
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_357, value_360)
                                        _stmt_stack[-1].append(value_361)
                                        local_t2p_l11669_a73e1dbb9d_361 = value_361
                                        _roots.scopes[-1].append(local_t2p_l11669_a73e1dbb9d_361)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_363 = local_t2p_l11668_71d3fb8b2b_354
                                        value_364 = _Cell(value_363)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = local_t2p_l11669_a73e1dbb9d_361
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_364, value_366)
                                        _stmt_stack[-1].append(value_367)
                                        local_t2p_l11670_bb552fd2e1_367 = value_367
                                        _roots.scopes[-1].append(local_t2p_l11670_bb552fd2e1_367)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_369 = local_t2p_l11670_bb552fd2e1_367
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = local_t2p_l11668_71d3fb8b2b_354
                                    value_372 = _Cell(value_371)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = local_t2p_l11669_a73e1dbb9d_361
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_375 = local_t2p_l11647_4009841871_27
                                            value_376 = _Cell(value_375)
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = _Cell(value_377)
                                            _stmt_stack[-1].append(value_378)
                                            def value_379():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_380 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_380)
                                                        local_t2p_l11671_78b9370918_380 = value_380
                                                        _roots.scopes[-1].append(local_t2p_l11671_78b9370918_380)
                                                    with _roots.heap.statement_context:
                                                        value_382 = local_t2p_l11671_78b9370918_380
                                                        value_383 = _Cell(value_382)
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell("occurrences")
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = _Cell("WeakMap")
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = _Cell(True)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_385, value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_389 = _Vector([], 0)
                                                                local_t2p_l11672_f339cfdc2c_389 = _roots.bind(_Cell(value_389))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_391 = _roots.keep(local_t2p_l11672_f339cfdc2c_389)
                                                            value_392 = value_391
                                                        value_393 = _Cell(value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_388, value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = _Cell(value_394)
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_383, value_384, value_395)
                                                    with _roots.heap.statement_context:
                                                        value_397 = local_t2p_l11671_78b9370918_380
                                                        value_398 = _Cell(value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = _Cell("mounted")
                                                        _stmt_stack[-1].append(value_399)
                                                        value_400 = _Cell("Map")
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = _Cell(True)
                                                        _stmt_stack[-1].append(value_401)
                                                        value_402 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_400, value_401)
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = _Cell(value_402)
                                                        _stmt_stack[-1].append(value_403)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_404 = _Vector([], 0)
                                                                local_t2p_l11673_74783aead4_404 = _roots.bind(_Cell(value_404))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_406 = _roots.keep(local_t2p_l11673_74783aead4_404)
                                                            value_407 = value_406
                                                        value_408 = _Cell(value_407)
                                                        _stmt_stack[-1].append(value_408)
                                                        value_409 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_403, value_408)
                                                        _stmt_stack[-1].append(value_409)
                                                        value_410 = _Cell(value_409)
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_398, value_399, value_410)
                                                    value_412 = local_t2p_l11671_78b9370918_380
                                                    value_413 = value_412
                                                return value_413
                                            value_414 = _roots.keep(value_379())
                                            value_415 = _Cell(value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = _roots.keep(_Vector([value_378, value_415], 2))
                                            local_t2p_l11674_dc37814d5f_416 = _roots.bind(_Cell(value_416))
                                        value_418 = _roots.keep(local_t2p_l11674_dc37814d5f_416)
                                        value_419 = value_418
                                    value_420 = _Cell(value_419)
                                    _stmt_stack[-1].append(value_420)
                                    value_421 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_370, value_372, value_374, value_420)
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = value_421
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_423 = local_t2p_l11648_a693c855d8_31
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = False
                value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_425,))
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_424, value_427)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_429 = _Cell("")
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell(0.0)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell("()=>{if(disposed)return;disposed=true;dispose();this._factoryStores.delete(definition);if(definition.store!==void 0&&typeof definition.store!==`function`)this._release(definition.store)}")
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(False)
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell(True)
                _stmt_stack[-1].append(value_433)
                value_434 = local_t2p_l11632_304c837cfb_0.get()
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = local_t2p_l11640_85adfd9c0c_8.get()
                _stmt_stack[-1].append(value_436)
                value_437 = _Cell(value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = local_t2p_l11646_8c4d11ca39_23
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = local_t2p_l11647_4009841871_27
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = local_t2p_l11648_a693c855d8_31
                value_443 = _Cell(value_442)
                _stmt_stack[-1].append(value_443)
                def value_444(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_99201____dbf20b7ffb(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_445 = capture0.get()
                        value_446 = _Cell(value_445)
                        value_447 = capture1.get()
                        value_448 = _storage._copy_1aae260824799b(value_447, True)
                        value_449 = _Cell(value_448)
                        value_450 = capture2.get()
                        value_451 = _Cell(value_450)
                        value_452 = capture3.get()
                        value_453 = _Cell(value_452)
                        value_454 = capture4.get()
                        value_455 = _Cell(value_454)
                        return value_444(value_446, value_449, value_451, value_453, value_455)
                    return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_99201____dbf20b7ffb, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_99201____dbf20b7ffb), (state, capture0, capture1, capture2, capture3, capture4,))
                value_456 = _roots.keep(value_444(value_435, value_437, value_439, value_441, value_443))
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_429, value_430, value_431, value_432, value_433, value_457)
                _stmt_stack[-1].append(value_458)
                raise _Return(value_458)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_459)
                raise _Return(value_459)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_99573____354eb20a0b = False
def fn_resource_0_mjs_t2p_fn_99573____354eb20a0b(state, local_t2p_l11719_9a2a9e8b33_0, local_t2p_l11720_13c6f5315d_1, local_t2p_l11721_06b231b1a7_2, local_t2p_l11722_b2d86d8b87_3, local_t2p_l11723_1d3e6ddc8a_4, local_t2p_l11724_9b41cf308d_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_99573____354eb20a0b"
    global _linked_fn_resource_0_mjs_t2p_fn_99573____354eb20a0b, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_99573____354eb20a0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_99573____354eb20a0b = True
    with state._heap.frame(state, (local_t2p_l11719_9a2a9e8b33_0, local_t2p_l11720_13c6f5315d_1, local_t2p_l11721_06b231b1a7_2, local_t2p_l11722_b2d86d8b87_3, local_t2p_l11723_1d3e6ddc8a_4, local_t2p_l11724_9b41cf308d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l11720_13c6f5315d_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_core")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l11725_06ad813773_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l11725_06ad813773_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l11725_06ad813773_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "entries"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l11726_4dd9ccccfb_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l11726_4dd9ccccfb_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l11725_06ad813773_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11726_4dd9ccccfb_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l11727_f41c8909a4_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l11727_f41c8909a4_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l11727_f41c8909a4_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l11725_06ad813773_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l11726_4dd9ccccfb_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l11724_9b41cf308d_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l11728_7e00c6aec0_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l11728_7e00c6aec0_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_100166____10680fc8d5 = False
def fn_resource_0_mjs_t2p_call_100166____10680fc8d5(state, local_t2p_l11866_aea5511f25_0, local_t2p_l11867_26611e205b_1, local_t2p_l11868_3733262958_2, local_t2p_l11869_881735ef23_3, local_t2p_l11870_a2ee4cfb30_4, local_t2p_l11871_4e5845c15a_5):
    "Generated function: fn_resource_0_mjs_t2p_call_100166____10680fc8d5"
    global _linked_fn_resource_0_mjs_t2p_call_100166____10680fc8d5, unit_f27a6b9cd6f7, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_100166____10680fc8d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_100166____10680fc8d5 = True
    with state._heap.frame(state, (local_t2p_l11866_aea5511f25_0, local_t2p_l11867_26611e205b_1, local_t2p_l11868_3733262958_2, local_t2p_l11869_881735ef23_3, local_t2p_l11870_a2ee4cfb30_4, local_t2p_l11871_4e5845c15a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11866_aea5511f25_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11867_26611e205b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11871_4e5845c15a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11868_3733262958_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l11869_881735ef23_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11871_4e5845c15a_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11871_4e5845c15a_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_fn_94342____579a6376ff = False
def fn_resource_0_mjs_t2p_fn_94342____579a6376ff(state, local_t2p_l12446_202e5cef86_0, local_t2p_l12447_ca7dc6d30a_1, local_t2p_l12448_8e60ccfc2d_2, local_t2p_l12449_10abb15668_3, local_t2p_l12450_64a7577c1c_4, local_t2p_l12451_acd2783ec8_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_94342____579a6376ff"
    global _linked_fn_resource_0_mjs_t2p_fn_94342____579a6376ff, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_94342____579a6376ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_94342____579a6376ff = True
    with state._heap.frame(state, (local_t2p_l12446_202e5cef86_0, local_t2p_l12447_ca7dc6d30a_1, local_t2p_l12448_8e60ccfc2d_2, local_t2p_l12449_10abb15668_3, local_t2p_l12450_64a7577c1c_4, local_t2p_l12451_acd2783ec8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l12447_ca7dc6d30a_1.get()
                        local_t2p_l12452_e3d8452cc6_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l12452_e3d8452cc6_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l12452_e3d8452cc6_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "emit"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l12453_d23b288a76_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l12453_d23b288a76_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l12452_e3d8452cc6_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l12453_d23b288a76_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l12454_d2e4b90061_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l12454_d2e4b90061_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l12454_d2e4b90061_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l12452_e3d8452cc6_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l12453_d23b288a76_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = "slots/changed"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                            value_30 = _Cell(value_29)
                            value_31 = local_t2p_l12451_acd2783ec8_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_30, value_32], 2)
                            local_t2p_l12455_61dfa71413_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l12455_61dfa71413_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_23, value_25, value_27, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_110172____a91dbde2f7 = False
def fn_resource_0_mjs_t2p_fn_110172____a91dbde2f7(state, local_t2p_l12736_3bfecb9774_0, local_t2p_l12737_dda369fd1b_1, local_t2p_l12738_04854f4aed_2, local_t2p_l12739_137912313e_3, local_t2p_l12740_5649c1d33d_4, local_t2p_l12741_8908c33302_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_110172____a91dbde2f7"
    global _linked_fn_resource_0_mjs_t2p_fn_110172____a91dbde2f7, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_110172____a91dbde2f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_110172____a91dbde2f7 = True
    with state._heap.frame(state, (local_t2p_l12736_3bfecb9774_0, local_t2p_l12737_dda369fd1b_1, local_t2p_l12738_04854f4aed_2, local_t2p_l12739_137912313e_3, local_t2p_l12740_5649c1d33d_4, local_t2p_l12741_8908c33302_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l12737_dda369fd1b_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("modules")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l12742_dfa25a18b8_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l12742_dfa25a18b8_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l12742_dfa25a18b8_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "resolveAsset"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l12743_a8c5bd522a_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l12743_a8c5bd522a_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l12742_dfa25a18b8_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l12743_a8c5bd522a_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l12744_f04503f9b6_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l12744_f04503f9b6_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l12744_f04503f9b6_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l12742_dfa25a18b8_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l12743_a8c5bd522a_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l12741_8908c33302_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l12745_6a41c44651_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l12745_6a41c44651_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_109689____da847e47ef = False
def fn_resource_0_mjs_t2p_call_109689____da847e47ef(state, local_t2p_l12829_1bca7fce82_0, local_t2p_l12830_1e332dfe3d_1, local_t2p_l12831_56fbb3777a_2, local_t2p_l12832_5971d8d7a8_3, local_t2p_l12833_7ff50a78cb_4, local_t2p_l12834_46fda77aae_5):
    "Generated function: fn_resource_0_mjs_t2p_call_109689____da847e47ef"
    global _linked_fn_resource_0_mjs_t2p_call_109689____da847e47ef, unit_2d3b924127bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_109689____da847e47ef:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_109689____da847e47ef = True
    with state._heap.frame(state, (local_t2p_l12829_1bca7fce82_0, local_t2p_l12830_1e332dfe3d_1, local_t2p_l12831_56fbb3777a_2, local_t2p_l12832_5971d8d7a8_3, local_t2p_l12833_7ff50a78cb_4, local_t2p_l12834_46fda77aae_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l12829_1bca7fce82_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l12830_1e332dfe3d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l12831_56fbb3777a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l12832_5971d8d7a8_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l12833_7ff50a78cb_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l12834_46fda77aae_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_109689____56d6104117(state, value_8, value_10, value_12, value_14, value_16, value_21)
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
