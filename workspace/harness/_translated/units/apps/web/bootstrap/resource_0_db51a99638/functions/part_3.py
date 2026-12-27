# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c = False
def fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c"
    global _linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c, unit_5f1acd6a945c, unit_a129759e5133, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap import resource_0_db51a99638 as unit_a129759e5133
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c = True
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
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_10524____89df33aa00 = False
def fn_resource_0_mjs_t2p_method_10524____89df33aa00(state, local_t2p_l1198_5d4ea10ee2_0, local_t2p_l1199_490996e109_1, local_t2p_l1200_450631a926_2, local_t2p_l1201_bfcf2f5176_3, local_t2p_l1202_1dbed34ea7_4, local_t2p_l1203_39f90e2dc3_5):
    "Generated function: fn_resource_0_mjs_t2p_method_10524____89df33aa00"
    global _linked_fn_resource_0_mjs_t2p_method_10524____89df33aa00, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_10524____89df33aa00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_10524____89df33aa00 = True
    with state._heap.frame(state, (local_t2p_l1198_5d4ea10ee2_0, local_t2p_l1199_490996e109_1, local_t2p_l1200_450631a926_2, local_t2p_l1201_bfcf2f5176_3, local_t2p_l1202_1dbed34ea7_4, local_t2p_l1203_39f90e2dc3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("rec")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1204_5d71d4aaad_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1204_5d71d4aaad_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1204_5d71d4aaad_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l1201_bfcf2f5176_3.get()
                        local_t2p_l1205_51ff5ca962_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1205_51ff5ca962_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1205_51ff5ca962_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "record"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1206_497353d60a_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1206_497353d60a_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1205_51ff5ca962_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1206_497353d60a_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l1207_58134b0d4f_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l1207_58134b0d4f_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1205_51ff5ca962_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1206_497353d60a_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l1202_1dbed34ea7_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l1208_bb5100fe78_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l1208_bb5100fe78_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_45 = local_t2p_l1204_5d71d4aaad_9
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("listeners")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l1209_2e2e786e38_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1209_2e2e786e38_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l1209_2e2e786e38_50
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = "add"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_53, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l1210_f2562269ef_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l1210_f2562269ef_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l1209_2e2e786e38_50
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l1210_f2562269ef_57
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l1211_2004cbb1f3_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l1211_2004cbb1f3_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = local_t2p_l1211_2004cbb1f3_63
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l1209_2e2e786e38_50
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l1210_f2562269ef_57
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        try:
                            value_71 = local_t2p_l1203_39f90e2dc3_5.get()
                            value_72 = _Cell(value_71)
                            value_73 = _Vector([value_72], 1)
                            local_t2p_l1212_1a9f128058_73 = _roots.bind(_Cell(value_73))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l1212_1a9f128058_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_66, value_68, value_70, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = _Cell("")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(0.0)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("()=>{rec.listeners.delete(fn)}")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l1198_5d4ea10ee2_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l1203_39f90e2dc3_5.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l1204_5d71d4aaad_9
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                def value_91(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_a75de213592d.fn_resource_0_mjs_t2p_call_10597____efeacb1427(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_92 = capture0.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture1.get()
                        value_95 = _storage._copy_1aae260824799b(value_94, True)
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        return value_91(value_93, value_96, value_98)
                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_10597____efeacb1427, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_10597____efeacb1427), (state, capture0, capture1, capture2,))
                value_99 = _roots.keep(value_91(value_86, value_88, value_90))
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_80, value_81, value_82, value_83, value_84, value_100)
                _stmt_stack[-1].append(value_101)
                _roots.operands[0].append(value_101)
                return value_101
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_10765____9e241e6e3c = False
def fn_resource_0_mjs_t2p_method_10765____9e241e6e3c(state, local_t2p_l1255_7c2e749da2_0, local_t2p_l1256_db7b8302ba_1, local_t2p_l1257_e4bec27cc2_2, local_t2p_l1258_ee2b8dadb8_3, local_t2p_l1259_a8d27df13c_4):
    "Generated function: fn_resource_0_mjs_t2p_method_10765____9e241e6e3c"
    global _linked_fn_resource_0_mjs_t2p_method_10765____9e241e6e3c, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_10765____9e241e6e3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_10765____9e241e6e3c = True
    with state._heap.frame(state, (local_t2p_l1255_7c2e749da2_0, local_t2p_l1256_db7b8302ba_1, local_t2p_l1257_e4bec27cc2_2, local_t2p_l1258_ee2b8dadb8_3, local_t2p_l1259_a8d27df13c_4,)) as _roots:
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
                                        value_6 = local_t2p_l1258_ee2b8dadb8_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("records")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l1260_54ede439a7_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l1260_54ede439a7_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l1260_54ede439a7_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l1261_b8de300dd3_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l1261_b8de300dd3_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l1260_54ede439a7_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l1261_b8de300dd3_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l1262_54f2257155_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l1262_54f2257155_22)
                                    value_24 = local_t2p_l1262_54f2257155_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l1260_54ede439a7_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l1261_b8de300dd3_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l1259_a8d27df13c_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l1263_ded13b6c2a_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l1263_ded13b6c2a_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l1264_205ab2dc4c_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l1264_205ab2dc4c_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l1264_205ab2dc4c_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l1264_205ab2dc4c_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l1264_205ab2dc4c_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("version")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l1265_ed8f8ec145_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1265_ed8f8ec145_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l1265_ed8f8ec145_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l1265_ed8f8ec145_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = 0.0
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_62 = value_64
                    else:
                        value_65 = local_t2p_l1265_ed8f8ec145_53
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

_linked_fn_resource_0_mjs_t2p_method_10908____c9c31c6d75 = False
def fn_resource_0_mjs_t2p_method_10908____c9c31c6d75(state, local_t2p_l1302_fa0bc6be84_0, local_t2p_l1303_885e366366_1, local_t2p_l1304_72c49bd72d_2, local_t2p_l1305_e2e8581b30_3, local_t2p_l1306_3a991e7162_4, local_t2p_l1307_19d812566a_5, local_t2p_l1308_189a6aafe6_6, local_t2p_l1309_270e541cf8_7):
    "Generated function: fn_resource_0_mjs_t2p_method_10908____c9c31c6d75"
    global _linked_fn_resource_0_mjs_t2p_method_10908____c9c31c6d75, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_10908____c9c31c6d75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_10908____c9c31c6d75 = True
    with state._heap.frame(state, (local_t2p_l1302_fa0bc6be84_0, local_t2p_l1303_885e366366_1, local_t2p_l1304_72c49bd72d_2, local_t2p_l1305_e2e8581b30_3, local_t2p_l1306_3a991e7162_4, local_t2p_l1307_19d812566a_5, local_t2p_l1308_189a6aafe6_6, local_t2p_l1309_270e541cf8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1309_270e541cf8_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("abdicate")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_13)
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
                            local_t2p_l1310_3613d8cd44_17 = _roots.bind(_Cell(value_17))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_19 = local_t2p_l1305_e2e8581b30_3.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("abdicated")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    local_t2p_l1311_97e8d11cca_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l1311_97e8d11cca_22)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l1311_97e8d11cca_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = "has"
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_25, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l1312_27ee713011_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l1312_27ee713011_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l1311_97e8d11cca_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l1312_27ee713011_29
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l1313_2e9ecc8816_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l1313_2e9ecc8816_35
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l1311_97e8d11cca_22
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l1312_27ee713011_29
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = local_t2p_l1307_19d812566a_5.get()
                                        value_44 = _Cell(value_43)
                                        value_45 = _Vector([value_44], 1)
                                        local_t2p_l1314_037bf3f312_45 = _roots.bind(_Cell(value_45))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_47 = _roots.keep(local_t2p_l1314_037bf3f312_45)
                                    value_48 = value_47
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_38, value_40, value_42, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_52)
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
                                    value_55 = local_t2p_l1305_e2e8581b30_3.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("abdicated")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_56, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l1315_6d85839cc5_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l1315_6d85839cc5_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l1315_6d85839cc5_58
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = "add"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l1316_94b83c0777_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l1316_94b83c0777_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l1315_6d85839cc5_58
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l1316_94b83c0777_65
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_68, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l1317_65ba9e4b78_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l1317_65ba9e4b78_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l1317_65ba9e4b78_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l1315_6d85839cc5_58
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l1316_94b83c0777_65
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = local_t2p_l1307_19d812566a_5.get()
                                        value_80 = _Cell(value_79)
                                        value_81 = _Vector([value_80], 1)
                                        local_t2p_l1318_7602cd944c_81 = _roots.bind(_Cell(value_81))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_83 = _roots.keep(local_t2p_l1318_7602cd944c_81)
                                    value_84 = value_83
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_74, value_76, value_78, value_85)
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
                            value_88 = local_t2p_l1310_3613d8cd44_17.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l1305_e2e8581b30_3.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("records")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l1319_8e6c12d567_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l1319_8e6c12d567_93
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "get"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l1320_0e63055124_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l1320_0e63055124_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1319_8e6c12d567_93
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l1320_0e63055124_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_103, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l1321_25514f801d_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l1321_25514f801d_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l1321_25514f801d_106
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l1319_8e6c12d567_93
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l1320_0e63055124_100
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = local_t2p_l1306_3a991e7162_4.get()
                                        value_115 = _Cell(value_114)
                                        value_116 = _Vector([value_115], 1)
                                        local_t2p_l1322_756a391089_116 = _roots.bind(_Cell(value_116))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_118 = _roots.keep(local_t2p_l1322_756a391089_116)
                                    value_119 = value_118
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_109, value_111, value_113, value_120)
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
                            value_125 = local_t2p_l1310_3613d8cd44_17.get()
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
                            value_134 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_128, value_133)
                            value_135 = not (value_134)
                            value_136 = value_135
                            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_136,))
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_138)
                            if value_139:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_140 = local_t2p_l1305_e2e8581b30_3.get()
                                            local_t2p_l1323_d093f98300_140 = value_140
                                            _roots.scopes[-1].append(local_t2p_l1323_d093f98300_140)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_142 = local_t2p_l1323_d093f98300_140
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = "markDirty"
                                            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_144,))
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_143, value_146)
                                            _stmt_stack[-1].append(value_147)
                                            local_t2p_l1324_4e4b2a8f03_147 = value_147
                                            _roots.scopes[-1].append(local_t2p_l1324_4e4b2a8f03_147)
                                        with _roots.heap.statement_context:
                                            value_149 = local_t2p_l1323_d093f98300_140
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = local_t2p_l1324_4e4b2a8f03_147
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_150, value_152)
                                            _stmt_stack[-1].append(value_153)
                                            local_t2p_l1325_1b71715160_153 = value_153
                                            _roots.scopes[-1].append(local_t2p_l1325_1b71715160_153)
                                        value_155 = local_t2p_l1325_1b71715160_153
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = local_t2p_l1323_d093f98300_140
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l1324_4e4b2a8f03_147
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        def value_161():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_162 = local_t2p_l1306_3a991e7162_4.get()
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = local_t2p_l1310_3613d8cd44_17.get()
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _Cell(value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _roots.keep(_Vector([value_163, value_167], 2))
                                                    local_t2p_l1326_d8536add1b_168 = _roots.bind(_Cell(value_168))
                                                value_170 = _roots.keep(local_t2p_l1326_d8536add1b_168)
                                                value_171 = value_170
                                            return value_171
                                        value_172 = _roots.keep(value_161())
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_156, value_158, value_160, value_173)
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
                                local_t2p_l1327_535037eea0_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_178 = _roots.keep(local_t2p_l1327_535037eea0_176)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l1305_e2e8581b30_3.get()
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell("entryErrorListeners")
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_181, value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_179, value_184)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_186 = _roots.keep(local_t2p_l1327_535037eea0_176)
                            value_187 = value_186
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_190)
                        _stmt_stack[-1].append(value_191)
                        local_t2p_l1328_df27689e03_191 = _roots.bind(_Cell(value_191))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_193 = local_t2p_l1328_df27689e03_191.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(0.0)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_194, value_195)
                        local_t2p_l1329_27b9b079a7_196 = value_196
                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_200 = local_t2p_l1329_27b9b079a7_196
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
                                                nonlocal local_t2p_l1329_27b9b079a7_196
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_204 = local_t2p_l1328_df27689e03_191.get()
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = local_t2p_l1329_27b9b079a7_196
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_205, value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        local_t2p_l1330_c9453930cf_208 = value_208
                                                        _roots.scopes[-1].append(local_t2p_l1330_c9453930cf_208)
                                                    with _roots.heap.statement_context:
                                                        value_210 = local_t2p_l1330_c9453930cf_208
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_214 = local_t2p_l1306_3a991e7162_4.get()
                                                                _stmt_stack[-1].append(value_214)
                                                                value_215 = _Cell(value_214)
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = local_t2p_l1307_19d812566a_5.get()
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = _Cell(value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                value_218 = local_t2p_l1308_189a6aafe6_6.get()
                                                                _stmt_stack[-1].append(value_218)
                                                                value_219 = _Cell(value_218)
                                                                _stmt_stack[-1].append(value_219)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_220 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                        _stmt_stack[-1].append(value_220)
                                                                        local_t2p_l1331_4485f46601_220 = value_220
                                                                        _roots.scopes[-1].append(local_t2p_l1331_4485f46601_220)
                                                                    with _roots.heap.statement_context:
                                                                        value_222 = local_t2p_l1331_4485f46601_220
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = _Cell("abdicated")
                                                                        _stmt_stack[-1].append(value_224)
                                                                        value_225 = local_t2p_l1309_270e541cf8_7.get()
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
                                                                    value_231 = local_t2p_l1331_4485f46601_220
                                                                    value_232 = value_231
                                                                value_233 = _Cell(value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                value_234 = _roots.keep(_Vector([value_215, value_217, value_219, value_233], 4))
                                                                local_t2p_l1332_d3a753b02b_234 = _roots.bind(_Cell(value_234))
                                                            value_236 = _roots.keep(local_t2p_l1332_d3a753b02b_234)
                                                            value_237 = value_236
                                                        value_238 = _Cell(value_237)
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = _Cell(True)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_211, value_213, value_238, value_239, value_240)
                                                        _stmt_stack[-1].append(value_241)
                                            value_203()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l1329_27b9b079a7_196
                                                _stmt_stack.append([])
                                                try:
                                                    value_243 = local_t2p_l1328_df27689e03_191.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = local_t2p_l1329_27b9b079a7_196
                                                    value_246 = value_245 + 1.0
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_244, value_247)
                                                    local_t2p_l1329_27b9b079a7_196 = value_248
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l1333_9295fcca58_248 = _roots.bind(_Cell(value_199.value))
                                        with _roots.heap.statement_context:
                                            value_250 = None
                                            try:
                                                try:
                                                    def value_252():
                                                        nonlocal local_t2p_l1329_27b9b079a7_196
                                                        with _roots.heap.statement_context:
                                                            value_253 = local_t2p_l1328_df27689e03_191.get()
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_254)
                                                    value_252()
                                                except _Thrown as value_251:
                                                    if value_251.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1334_c303ee934b_255 = _roots.bind(_Cell(value_251.value))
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
                                            value_257 = local_t2p_l1333_9295fcca58_248.get()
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
                                        value_258 = local_t2p_l1328_df27689e03_191.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_259)
                                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_11667____11e5223666 = False
def fn_resource_0_mjs_t2p_call_11667____11e5223666(state, local_t2p_l1473_33b15d7068_0, local_t2p_l1474_7692a397d6_1, local_t2p_l1475_3ec11760ae_2, local_t2p_l1476_18da7eec56_3, local_t2p_l1477_e6f7eae089_4):
    "Generated function: fn_resource_0_mjs_t2p_call_11667____11e5223666"
    global _linked_fn_resource_0_mjs_t2p_call_11667____11e5223666, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_11667____11e5223666:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_11667____11e5223666 = True
    with state._heap.frame(state, (local_t2p_l1473_33b15d7068_0, local_t2p_l1474_7692a397d6_1, local_t2p_l1475_3ec11760ae_2, local_t2p_l1476_18da7eec56_3, local_t2p_l1477_e6f7eae089_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1473_33b15d7068_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1474_7692a397d6_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1475_3ec11760ae_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1476_18da7eec56_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1477_e6f7eae089_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_method_11667____6bdd2d2f83(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_12105____5557163d8f = False
def fn_resource_0_mjs_t2p_method_12105____5557163d8f(state, local_t2p_l1478_9de4f182bf_0, local_t2p_l1479_a540d97b25_1, local_t2p_l1480_981f205935_2, local_t2p_l1481_4fb054f1df_3, local_t2p_l1482_aa6db7a8dd_4):
    "Generated function: fn_resource_0_mjs_t2p_method_12105____5557163d8f"
    global _linked_fn_resource_0_mjs_t2p_method_12105____5557163d8f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_12105____5557163d8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_12105____5557163d8f = True
    with state._heap.frame(state, (local_t2p_l1478_9de4f182bf_0, local_t2p_l1479_a540d97b25_1, local_t2p_l1480_981f205935_2, local_t2p_l1481_4fb054f1df_3, local_t2p_l1482_aa6db7a8dd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("rec")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1483_6c868bb847_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1483_6c868bb847_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1483_6c868bb847_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1481_4fb054f1df_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("records")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1484_3f2dd37de8_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1484_3f2dd37de8_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1484_3f2dd37de8_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "get"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1485_573a8904c7_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1485_573a8904c7_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1484_3f2dd37de8_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1485_573a8904c7_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1486_be99b795f5_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1486_be99b795f5_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l1486_be99b795f5_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1484_3f2dd37de8_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1485_573a8904c7_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l1482_aa6db7a8dd_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l1487_b1015d86fd_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l1487_b1015d86fd_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_31, value_33, value_35, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l1483_6c868bb847_8
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_50)
                value_52 = not (value_51)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_55)
                if value_56:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_57)
                                            local_t2p_l1488_22110936e9_57 = value_57
                                            _roots.scopes[-1].append(local_t2p_l1488_22110936e9_57)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_59 = local_t2p_l1488_22110936e9_57
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell("spec")
                                            _stmt_stack[-1].append(value_61)
                                            def value_62():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_63 = 0.0
                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = value_65
                                                return value_66
                                            value_67 = _roots.keep(value_62())
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_60, value_61, value_68)
                                        with _roots.heap.statement_context:
                                            value_70 = local_t2p_l1488_22110936e9_57
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("declaredBy")
                                            _stmt_stack[-1].append(value_72)
                                            def value_73():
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
                                                return value_77
                                            value_78 = _roots.keep(value_73())
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_71, value_72, value_79)
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l1488_22110936e9_57
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell("parent")
                                            _stmt_stack[-1].append(value_83)
                                            def value_84():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_85 = 0.0
                                                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_85,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = value_87
                                                return value_88
                                            value_89 = _roots.keep(value_84())
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_82, value_83, value_90)
                                        _stmt_stack.append([])
                                        try:
                                            value_92 = local_t2p_l1488_22110936e9_57
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = _Cell("declarationEpoch")
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = 0.0
                                            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_95,))
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_93, value_94, value_97)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_99 = local_t2p_l1488_22110936e9_57
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell("entries")
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = local_t2p_l1479_a540d97b25_1.get()
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_100, value_101, value_105)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_107 = local_t2p_l1488_22110936e9_57
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell("version")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = 0.0
                                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_110,))
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_108, value_109, value_112)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_114 = local_t2p_l1488_22110936e9_57
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell("listeners")
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _Cell("Set")
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(True)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_117, value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            def value_121():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_122 = _Vector([], 0)
                                                        local_t2p_l1489_0387b22330_122 = _roots.bind(_Cell(value_122))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_124 = _roots.keep(local_t2p_l1489_0387b22330_122)
                                                    value_125 = value_124
                                                return value_125
                                            value_126 = _roots.keep(value_121())
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_120, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_115, value_116, value_129)
                                        with _roots.heap.statement_context:
                                            value_131 = local_t2p_l1488_22110936e9_57
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _Cell("declarationListeners")
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell("Set")
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(True)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_134, value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            def value_138():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_139 = _Vector([], 0)
                                                        local_t2p_l1490_39ba8a5477_139 = _roots.bind(_Cell(value_139))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_141 = _roots.keep(local_t2p_l1490_39ba8a5477_139)
                                                    value_142 = value_141
                                                return value_142
                                            value_143 = _roots.keep(value_138())
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_137, value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_132, value_133, value_146)
                                        value_148 = local_t2p_l1488_22110936e9_57
                                        value_149 = value_148
                                    local_t2p_l1491_dd7adf9f24_149 = value_149
                                    _roots.scopes[-1].append(local_t2p_l1491_dd7adf9f24_149)
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l1483_6c868bb847_8
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = local_t2p_l1491_dd7adf9f24_149
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_152, value_154)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_156 = local_t2p_l1491_dd7adf9f24_149
                                value_157 = value_156
                            value_158 = _roots.keep(value_157)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l1481_4fb054f1df_3.get()
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell("records")
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_160, value_161)
                                _stmt_stack[-1].append(value_162)
                                local_t2p_l1492_348720cefc_162 = value_162
                                _roots.scopes[-1].append(local_t2p_l1492_348720cefc_162)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l1492_348720cefc_162
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = "set"
                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_166,))
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_165, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l1493_3e03d262cd_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l1493_3e03d262cd_169)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_171 = local_t2p_l1492_348720cefc_162
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = local_t2p_l1493_3e03d262cd_169
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_172, value_174)
                                _stmt_stack[-1].append(value_175)
                                local_t2p_l1494_94e871ed7a_175 = value_175
                                _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_175)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_177 = local_t2p_l1494_94e871ed7a_175
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l1492_348720cefc_162
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l1493_3e03d262cd_169
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_183 = local_t2p_l1482_aa6db7a8dd_4.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = local_t2p_l1483_6c868bb847_8
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _roots.keep(_Vector([value_184, value_188], 2))
                                    local_t2p_l1495_4f1b626b35_189 = _roots.bind(_Cell(value_189))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_191 = _roots.keep(local_t2p_l1495_4f1b626b35_189)
                                value_192 = value_191
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_178, value_180, value_182, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = value_194
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_196 = local_t2p_l1483_6c868bb847_8
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                _stmt_stack[-1].append(value_198)
                _roots.operands[0].append(value_198)
                return value_198
            except (_Return, _Thrown) as _stmt_error:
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
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_199)
                return value_199
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_12338____58eaadc0c4 = False
def fn_resource_0_mjs_t2p_method_12338____58eaadc0c4(state, local_t2p_l1501_29f929da22_0, local_t2p_l1502_4282b984c5_1, local_t2p_l1503_c15165fe78_2, local_t2p_l1504_5bcf5dec1c_3, local_t2p_l1505_d5ef840ef8_4):
    "Generated function: fn_resource_0_mjs_t2p_method_12338____58eaadc0c4"
    global _linked_fn_resource_0_mjs_t2p_method_12338____58eaadc0c4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_12338____58eaadc0c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_12338____58eaadc0c4 = True
    with state._heap.frame(state, (local_t2p_l1501_29f929da22_0, local_t2p_l1502_4282b984c5_1, local_t2p_l1503_c15165fe78_2, local_t2p_l1504_5bcf5dec1c_3, local_t2p_l1505_d5ef840ef8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("record")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1506_64be332e84_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1506_64be332e84_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1506_64be332e84_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1504_5bcf5dec1c_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("factories")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1507_9728d5a870_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1507_9728d5a870_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1507_9728d5a870_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "get"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1508_b6b480bde9_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1508_b6b480bde9_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1507_9728d5a870_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1508_b6b480bde9_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1509_b53483743d_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1509_b53483743d_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l1509_b53483743d_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1507_9728d5a870_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1508_b6b480bde9_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l1505_d5ef840ef8_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l1510_6138a3bfe8_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l1510_6138a3bfe8_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_31, value_33, value_35, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l1506_64be332e84_8
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = 0.0
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_51,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_53)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_50, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_59)
                if value_60:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_61)
                                            local_t2p_l1511_ccf4a2c3c8_61 = value_61
                                            _roots.scopes[-1].append(local_t2p_l1511_ccf4a2c3c8_61)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_63 = local_t2p_l1511_ccf4a2c3c8_61
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell("definition")
                                            _stmt_stack[-1].append(value_65)
                                            def value_66():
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
                                                return value_70
                                            value_71 = _roots.keep(value_66())
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_64, value_65, value_72)
                                        _stmt_stack.append([])
                                        try:
                                            value_74 = local_t2p_l1511_ccf4a2c3c8_61
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell("version")
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = 0.0
                                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_77,))
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_75, value_76, value_79)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_81 = local_t2p_l1511_ccf4a2c3c8_61
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell("listeners")
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("Set")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell(True)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_84, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            def value_88():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_89 = _Vector([], 0)
                                                        local_t2p_l1512_9bdb08a4b7_89 = _roots.bind(_Cell(value_89))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_91 = _roots.keep(local_t2p_l1512_9bdb08a4b7_89)
                                                    value_92 = value_91
                                                return value_92
                                            value_93 = _roots.keep(value_88())
                                            value_94 = _Cell(value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_87, value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_82, value_83, value_96)
                                        value_98 = local_t2p_l1511_ccf4a2c3c8_61
                                        value_99 = value_98
                                    local_t2p_l1513_dfad8940a9_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l1513_dfad8940a9_99)
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l1506_64be332e84_8
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l1513_dfad8940a9_99
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_106 = local_t2p_l1513_dfad8940a9_99
                                value_107 = value_106
                            value_108 = _roots.keep(value_107)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l1504_5bcf5dec1c_3.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell("factories")
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_110, value_111)
                                _stmt_stack[-1].append(value_112)
                                local_t2p_l1514_fb6db232c5_112 = value_112
                                _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_112)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l1514_fb6db232c5_112
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = "set"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_115, value_118)
                                _stmt_stack[-1].append(value_119)
                                local_t2p_l1515_03dadc0f6a_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_119)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l1514_fb6db232c5_112
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l1515_03dadc0f6a_119
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_122, value_124)
                                _stmt_stack[-1].append(value_125)
                                local_t2p_l1516_06f61a9aa2_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = local_t2p_l1516_06f61a9aa2_125
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l1514_fb6db232c5_112
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l1515_03dadc0f6a_119
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l1505_d5ef840ef8_4.get()
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l1506_64be332e84_8
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _roots.keep(_Vector([value_134, value_138], 2))
                                    local_t2p_l1517_e1e7112b94_139 = _roots.bind(_Cell(value_139))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_141 = _roots.keep(local_t2p_l1517_e1e7112b94_139)
                                value_142 = value_141
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_128, value_130, value_132, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = value_144
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l1506_64be332e84_8
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                _stmt_stack[-1].append(value_148)
                _roots.operands[0].append(value_148)
                return value_148
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_149)
                return value_149
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_12515____0a0d70e080 = False
def fn_resource_0_mjs_t2p_method_12515____0a0d70e080(state, local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2, local_t2p_l1544_fd520a9449_3, local_t2p_l1545_5900c977cb_4):
    "Generated function: fn_resource_0_mjs_t2p_method_12515____0a0d70e080"
    global _linked_fn_resource_0_mjs_t2p_method_12515____0a0d70e080, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_method_12515____0a0d70e080:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_method_12515____0a0d70e080 = True
    with state._heap.frame(state, (local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2, local_t2p_l1544_fd520a9449_3, local_t2p_l1545_5900c977cb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l1545_5900c977cb_4.get()
                        local_t2p_l1546_4e29da307b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1546_4e29da307b_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "version"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_8,))
                        local_t2p_l1547_fc82b9e6d7_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1547_fc82b9e6d7_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1546_4e29da307b_6
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l1547_fc82b9e6d7_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_12, value_14)
                            _stmt_stack[-1].append(value_15)
                            local_t2p_l1548_6a253081ef_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1548_6a253081ef_15)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_17 = local_t2p_l1548_6a253081ef_15
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = 1.0
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_18, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l1549_3e30524fd5_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1549_3e30524fd5_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l1546_4e29da307b_6
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l1547_fc82b9e6d7_9
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l1549_3e30524fd5_22
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(True)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_25, value_27, value_29, value_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l1549_3e30524fd5_22
                            value_33 = value_32
                        value_34 = _roots.keep(value_33)
                    value_35 = _roots.keep(value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("queueMicrotask")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(0.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("()=>{for(const listener of[...record.listeners])listener()}")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(True)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l1541_ba1e5be0e1_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l1545_5900c977cb_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_12573____2b6ddeb833(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture1.get()
                                value_55 = _storage._copy_1aae260824799b(value_54, True)
                                value_56 = _Cell(value_55)
                                return value_51(value_53, value_56)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_12573____2b6ddeb833, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_12573____2b6ddeb833), (state, capture0, capture1,))
                        value_57 = _roots.keep(value_51(value_48, value_50))
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_42, value_43, value_44, value_45, value_46, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _roots.keep(_Vector([value_60], 1))
                        local_t2p_l1550_3ce6083f5f_61 = _roots.bind(_Cell(value_61))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l1550_3ce6083f5f_61)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("queueMicrotask")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_39, value_41, value_65, value_66, value_67)
                _stmt_stack[-1].append(value_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_12823____95d6aff2a1 = False
def fn_resource_0_mjs_t2p_method_12823____95d6aff2a1(state, local_t2p_l1601_90253dd017_0, local_t2p_l1602_96c3d7e989_1, local_t2p_l1603_f1dcd035a8_2, local_t2p_l1604_f70011fe1b_3, local_t2p_l1605_60750d9a57_4):
    "Generated function: fn_resource_0_mjs_t2p_method_12823____95d6aff2a1"
    global _linked_fn_resource_0_mjs_t2p_method_12823____95d6aff2a1, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_12823____95d6aff2a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_12823____95d6aff2a1 = True
    with state._heap.frame(state, (local_t2p_l1601_90253dd017_0, local_t2p_l1602_96c3d7e989_1, local_t2p_l1603_f1dcd035a8_2, local_t2p_l1604_f70011fe1b_3, local_t2p_l1605_60750d9a57_4,)) as _roots:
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
                                local_t2p_l1606_9baef8b129_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l1606_9baef8b129_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l1605_60750d9a57_4.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("declarationListeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l1606_9baef8b129_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1607_c66fa577de_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1607_c66fa577de_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_24, value_25)
                        local_t2p_l1608_e83a8139ff_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_30 = local_t2p_l1608_e83a8139ff_26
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
                                                nonlocal local_t2p_l1608_e83a8139ff_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l1607_c66fa577de_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l1608_e83a8139ff_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l1609_1393d963e2_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l1609_1393d963e2_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l1609_1393d963e2_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l1610_c5bb484954_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l1610_c5bb484954_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l1608_e83a8139ff_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l1607_c66fa577de_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l1608_e83a8139ff_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_57)
                                                    local_t2p_l1608_e83a8139ff_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l1611_a7bad2e2da_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l1608_e83a8139ff_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l1607_c66fa577de_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1612_1332455529_65 = _roots.bind(_Cell(value_61.value))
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
                                            value_67 = local_t2p_l1611_a7bad2e2da_58.get()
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
                                        value_68 = local_t2p_l1607_c66fa577de_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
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
