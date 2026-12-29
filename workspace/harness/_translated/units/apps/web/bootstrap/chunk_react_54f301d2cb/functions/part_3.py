# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_module_evaluate____b2255881ba = False
def fn_chunk_react_mjs_t2p_module_evaluate____b2255881ba(state) -> None:
    "Generated function: fn_chunk_react_mjs_t2p_module_evaluate____b2255881ba"
    global _linked_fn_chunk_react_mjs_t2p_module_evaluate____b2255881ba, unit_2224c8218ad9, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_module_evaluate____b2255881ba:
        from harness._translated.units.apps.web.bootstrap import chunk_react_54f301d2cb as unit_2224c8218ad9
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_module_evaluate____b2255881ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.get()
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
                value_4 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.get()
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
                value_7 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.get()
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

_linked_fn_chunk_react_mjs_t2p_fn_1260____408f92b380 = False
def fn_chunk_react_mjs_t2p_fn_1260____408f92b380(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_1260____408f92b380"
    global _linked_fn_chunk_react_mjs_t2p_fn_1260____408f92b380, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_1260____408f92b380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_1260____408f92b380 = True
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l17_abcbcd630c_5.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_8, value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l18_8601e4b9fd_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l18_8601e4b9fd_13
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    if value_17:
                        value_19 = local_t2p_l18_8601e4b9fd_13
                        value_18 = value_19
                    else:
                        value_20 = "object"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l17_abcbcd630c_5.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_22, value_28)
                        value_30 = not (value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_18 = value_32
                    value_33 = _roots.keep(value_18)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                if value_35:
                    try:
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_36)
                        return value_36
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_37 = local_t2p_l12_ce5cecb714_0.get()
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            local_t2p_l19_4c1a73dcb3_39 = value_39
                                            _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_39)
                                        value_41 = local_t2p_l19_4c1a73dcb3_39
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                                        if value_43:
                                            value_45 = local_t2p_l17_abcbcd630c_5.get()
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l12_ce5cecb714_0.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_46, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_44 = value_51
                                        else:
                                            value_52 = local_t2p_l19_4c1a73dcb3_39
                                            value_44 = value_52
                                        value_53 = _roots.keep(value_44)
                                    local_t2p_l20_414de710bd_53 = value_53
                                    _roots.scopes[-1].append(local_t2p_l20_414de710bd_53)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_55 = local_t2p_l20_414de710bd_53
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                                if value_57:
                                    value_59 = local_t2p_l20_414de710bd_53
                                    value_58 = value_59
                                else:
                                    value_60 = local_t2p_l17_abcbcd630c_5.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = "@@iterator"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_58 = value_65
                                value_66 = _roots.keep(value_58)
                            local_t2p_l21_5df930dc86_66 = value_66
                            _roots.scopes[-1].append(local_t2p_l21_5df930dc86_66)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_68 = local_t2p_l21_5df930dc86_66
                            local_t2p_l17_abcbcd630c_5.value = value_68
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = local_t2p_l21_5df930dc86_66
                        value_70 = value_69
                    value_71 = _roots.keep(value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = "function"
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l17_abcbcd630c_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_76)
                value_78 = value_77
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_74, value_80)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                if value_85:
                    value_87 = local_t2p_l17_abcbcd630c_5.get()
                    _stmt_stack[-1].append(value_87)
                    value_86 = value_87
                else:
                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_88)
                    value_86 = value_88
                _roots.operands[0].append(value_86)
                return value_86
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_3396____5428638350 = False
def fn_chunk_react_mjs_t2p_call_3396____5428638350(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_3396____5428638350"
    global _linked_fn_chunk_react_mjs_t2p_call_3396____5428638350, unit_18aded78191e, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_3396____5428638350:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_1 as unit_18aded78191e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_3396____5428638350 = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l149_a3697c3e83_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l147_f90dc91665_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l148_6d4368a803_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l149_a3697c3e83_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_18aded78191e.fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_chunk_react_mjs_t2p_fn_4198____b6064c813c = False
def fn_chunk_react_mjs_t2p_fn_4198____b6064c813c(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3, local_t2p_l260_14554628c3_4, local_t2p_l261_2cf8e99793_5, local_t2p_l262_1a84a42345_6, local_t2p_l263_8a9df07565_7, local_t2p_l264_f5e4a8caf5_8, local_t2p_l265_b22032509d_9, local_t2p_l266_fee92970db_10, local_t2p_l267_652bd99482_11, local_t2p_l268_7121389634_12, local_t2p_l269_2fffba3d24_13, local_t2p_l270_e75ef8568a_14, local_t2p_l271_bf8de92c10_15, local_t2p_l272_de3e04135b_16, local_t2p_l273_599ca134c8_17, local_t2p_l274_814c01004e_18, local_t2p_l275_13f950b6f8_19):
    "Generated function: fn_chunk_react_mjs_t2p_fn_4198____b6064c813c"
    global _linked_fn_chunk_react_mjs_t2p_fn_4198____b6064c813c, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_535fadb75e6a, unit_6619a2e7c76d, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_4198____b6064c813c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_e as unit_535fadb75e6a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb import types as unit_6619a2e7c76d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_4198____b6064c813c = True
    with state._heap.frame(state, (local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3, local_t2p_l260_14554628c3_4, local_t2p_l261_2cf8e99793_5, local_t2p_l262_1a84a42345_6, local_t2p_l263_8a9df07565_7, local_t2p_l264_f5e4a8caf5_8, local_t2p_l265_b22032509d_9, local_t2p_l266_fee92970db_10, local_t2p_l267_652bd99482_11, local_t2p_l268_7121389634_12, local_t2p_l269_2fffba3d24_13, local_t2p_l270_e75ef8568a_14, local_t2p_l271_bf8de92c10_15, local_t2p_l272_de3e04135b_16, local_t2p_l273_599ca134c8_17, local_t2p_l274_814c01004e_18, local_t2p_l275_13f950b6f8_19,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_21 = _Cell("type")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l276_55f02fefb6_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l276_55f02fefb6_23.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_30 = _Cell("invokeCallback")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l277_0aa4415d08_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l277_0aa4415d08_32.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_39 = _Cell("nextNamePrefix")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l278_ed361bf816_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l278_ed361bf816_41.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_48 = _Cell("i")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l279_6d31a1df08_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l279_6d31a1df08_50.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l276_55f02fefb6_23.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l271_bf8de92c10_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_60)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_58, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_66 = "undefined"
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l276_55f02fefb6_23.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_68, value_72)
                        value_74 = value_73
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l280_ccb2842d97_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = local_t2p_l280_ccb2842d97_75
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                    if value_79:
                        value_81 = local_t2p_l280_ccb2842d97_75
                        value_80 = value_81
                    else:
                        value_82 = "boolean"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l276_55f02fefb6_23.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_84, value_88)
                        value_90 = value_89
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                        _stmt_stack[-1].append(value_91)
                        value_80 = value_91
                    value_92 = _roots.keep(value_80)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                if value_94:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l281_864fd093f5_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l281_864fd093f5_95)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_97 = local_t2p_l281_864fd093f5_95
                                    local_t2p_l271_bf8de92c10_15.value = value_97
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_98 = local_t2p_l281_864fd093f5_95
                                value_99 = value_98
                            value_100 = _roots.keep(value_99)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l277_0aa4415d08_32.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = 1.0
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_103,))
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                value_107 = not (value_106)
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_110)
            except (_Return, _Thrown) as _stmt_error:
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
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l271_bf8de92c10_15.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_113, value_115)
                value_117 = value_116
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_119)
                if value_120:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_121 = 0.0
                                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_121,))
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_123)
                                    value_125 = not (value_124)
                                    value_126 = value_125
                                    value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                                    _stmt_stack[-1].append(value_127)
                                    local_t2p_l282_eccd916f33_127 = value_127
                                    _roots.scopes[-1].append(local_t2p_l282_eccd916f33_127)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_129 = local_t2p_l277_0aa4415d08_32.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = local_t2p_l282_eccd916f33_127
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_130, value_132)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_134 = local_t2p_l282_eccd916f33_127
                                value_135 = value_134
                            value_136 = _roots.keep(value_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_137 = local_t2p_l276_55f02fefb6_23.get()
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                _stmt_stack[-1].append(value_139)
                                local_t2p_l283_a60f7df81f_139 = _roots.bind(_Cell(value_139))
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l284_dfa7d30a39_140 = 4
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_142 = None
                                try:
                                    try:
                                        def value_144():
                                            nonlocal local_t2p_l284_dfa7d30a39_140
                                            with _roots.heap.statement_context:
                                                value_145 = local_t2p_l284_dfa7d30a39_140
                                                value_146 = value_145 == 4
                                                value_147 = value_146
                                                if value_146:
                                                    value_148 = local_t2p_l283_a60f7df81f_139.get()
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = "bigint"
                                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = _storage._equal_e18b50ad06c684(value_148, value_150)
                                                    value_147 = value_151
                                                if value_147:
                                                    try:
                                                        local_t2p_l284_dfa7d30a39_140 = 0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_152 = local_t2p_l284_dfa7d30a39_140
                                                value_153 = value_152 == 4
                                                value_154 = value_153
                                                if value_153:
                                                    value_155 = local_t2p_l283_a60f7df81f_139.get()
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = "string"
                                                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = _storage._equal_e18b50ad06c684(value_155, value_157)
                                                    value_154 = value_158
                                                if value_154:
                                                    try:
                                                        local_t2p_l284_dfa7d30a39_140 = 1
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_159 = local_t2p_l284_dfa7d30a39_140
                                                value_160 = value_159 == 4
                                                value_161 = value_160
                                                if value_160:
                                                    value_162 = local_t2p_l283_a60f7df81f_139.get()
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = "number"
                                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _storage._equal_e18b50ad06c684(value_162, value_164)
                                                    value_161 = value_165
                                                if value_161:
                                                    try:
                                                        local_t2p_l284_dfa7d30a39_140 = 2
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_166 = local_t2p_l284_dfa7d30a39_140
                                                value_167 = value_166 == 4
                                                value_168 = value_167
                                                if value_167:
                                                    value_169 = local_t2p_l283_a60f7df81f_139.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = "object"
                                                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _storage._equal_e18b50ad06c684(value_169, value_171)
                                                    value_168 = value_172
                                                if value_168:
                                                    try:
                                                        local_t2p_l284_dfa7d30a39_140 = 3
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_173 = local_t2p_l284_dfa7d30a39_140
                                                value_174 = value_173 <= 0
                                                if value_174:
                                                    pass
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
                                                value_175 = local_t2p_l284_dfa7d30a39_140
                                                value_176 = value_175 <= 1
                                                if value_176:
                                                    pass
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
                                                value_177 = local_t2p_l284_dfa7d30a39_140
                                                value_178 = value_177 <= 2
                                                if value_178:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_179 = 0.0
                                                                    value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = _Cell(value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_181)
                                                                    value_183 = not (value_182)
                                                                    value_184 = value_183
                                                                    value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
                                                                    _stmt_stack[-1].append(value_185)
                                                                    local_t2p_l285_2425caa580_185 = value_185
                                                                    _roots.scopes[-1].append(local_t2p_l285_2425caa580_185)
                                                                with _roots.heap.statement_context:
                                                                    value_187 = local_t2p_l277_0aa4415d08_32.get()
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _Cell(value_187)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = local_t2p_l285_2425caa580_185
                                                                    value_190 = _Cell(value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_188, value_190)
                                                                value_192 = local_t2p_l285_2425caa580_185
                                                                value_193 = value_192
                                                            value_194 = _roots.keep(value_193)
                                                    with _roots.heap.statement_context:
                                                        value_195 = unit_6619a2e7c76d.Type_chunk_react_mjs_t2p_switch_break_4412____497e201168._empty_0
                                                        _stmt_stack[-1].append(value_195)
                                                        raise _Thrown("_exception_d50a020dd75706", value_195, True)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_196 = local_t2p_l284_dfa7d30a39_140
                                                value_197 = value_196 <= 3
                                                if value_197:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_198 = local_t2p_l271_bf8de92c10_15.get()
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = _Cell(value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell("$$typeof")
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_199, value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                local_t2p_l286_8dc26dbca8_201 = value_201
                                                                _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_201)
                                                            try:
                                                                local_t2p_l287_01dde00aec_202 = 3
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_204 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_206 = local_t2p_l287_01dde00aec_202
                                                                            value_207 = value_206 == 3
                                                                            value_208 = value_207
                                                                            if value_207:
                                                                                value_209 = local_t2p_l286_8dc26dbca8_201
                                                                                value_210 = local_t2p_l256_f6bd75e590_0.get()
                                                                                _stmt_stack[-1].append(value_210)
                                                                                value_211 = _Cell(value_210)
                                                                                _stmt_stack[-1].append(value_211)
                                                                                value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                                                                                _stmt_stack[-1].append(value_212)
                                                                                value_213 = _storage._equal_e18b50ad06c684(value_209, value_212)
                                                                                value_208 = value_213
                                                                            if value_208:
                                                                                try:
                                                                                    local_t2p_l287_01dde00aec_202 = 0
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_214 = local_t2p_l287_01dde00aec_202
                                                                            value_215 = value_214 == 3
                                                                            value_216 = value_215
                                                                            if value_215:
                                                                                value_217 = local_t2p_l286_8dc26dbca8_201
                                                                                value_218 = local_t2p_l257_5f50f1db47_1.get()
                                                                                _stmt_stack[-1].append(value_218)
                                                                                value_219 = _Cell(value_218)
                                                                                _stmt_stack[-1].append(value_219)
                                                                                value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                                                                _stmt_stack[-1].append(value_220)
                                                                                value_221 = _storage._equal_e18b50ad06c684(value_217, value_220)
                                                                                value_216 = value_221
                                                                            if value_216:
                                                                                try:
                                                                                    local_t2p_l287_01dde00aec_202 = 1
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_222 = local_t2p_l287_01dde00aec_202
                                                                            value_223 = value_222 == 3
                                                                            value_224 = value_223
                                                                            if value_223:
                                                                                value_225 = local_t2p_l286_8dc26dbca8_201
                                                                                value_226 = local_t2p_l258_e93f55970c_2.get()
                                                                                _stmt_stack[-1].append(value_226)
                                                                                value_227 = _Cell(value_226)
                                                                                _stmt_stack[-1].append(value_227)
                                                                                value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                                                                                _stmt_stack[-1].append(value_228)
                                                                                value_229 = _storage._equal_e18b50ad06c684(value_225, value_228)
                                                                                value_224 = value_229
                                                                            if value_224:
                                                                                try:
                                                                                    local_t2p_l287_01dde00aec_202 = 2
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_230 = local_t2p_l287_01dde00aec_202
                                                                            value_231 = value_230 <= 0
                                                                            if value_231:
                                                                                pass
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_232 = local_t2p_l287_01dde00aec_202
                                                                            value_233 = value_232 <= 1
                                                                            if value_233:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_234():
                                                                                        nonlocal local_t2p_l284_dfa7d30a39_140, local_t2p_l287_01dde00aec_202
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_235 = 0.0
                                                                                                    value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_235,))
                                                                                                    _stmt_stack[-1].append(value_236)
                                                                                                    value_237 = _Cell(value_236)
                                                                                                    _stmt_stack[-1].append(value_237)
                                                                                                    value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_237)
                                                                                                    value_239 = not (value_238)
                                                                                                    value_240 = value_239
                                                                                                    value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_240,))
                                                                                                    _stmt_stack[-1].append(value_241)
                                                                                                    local_t2p_l288_8122bdc4d3_241 = value_241
                                                                                                    _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_241)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_243 = local_t2p_l277_0aa4415d08_32.get()
                                                                                                    _stmt_stack[-1].append(value_243)
                                                                                                    value_244 = _Cell(value_243)
                                                                                                    _stmt_stack[-1].append(value_244)
                                                                                                    value_245 = local_t2p_l288_8122bdc4d3_241
                                                                                                    value_246 = _Cell(value_245)
                                                                                                    _stmt_stack[-1].append(value_246)
                                                                                                    value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_244, value_246)
                                                                                                value_248 = local_t2p_l288_8122bdc4d3_241
                                                                                                value_249 = value_248
                                                                                            value_250 = _roots.keep(value_249)
                                                                                        return value_250
                                                                                    value_251 = _roots.keep(value_234())
                                                                                with _roots.heap.statement_context:
                                                                                    value_252 = unit_6619a2e7c76d.Type_chunk_react_mjs_t2p_switch_break_4501____a8cc7bc404._empty_0
                                                                                    _stmt_stack[-1].append(value_252)
                                                                                    raise _Thrown("_exception_837cd862a89d75", value_252, True)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_253 = local_t2p_l287_01dde00aec_202
                                                                            value_254 = value_253 <= 2
                                                                            if value_254:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_255():
                                                                                        nonlocal local_t2p_l284_dfa7d30a39_140, local_t2p_l287_01dde00aec_202
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_256 = local_t2p_l271_bf8de92c10_15.get()
                                                                                                            _stmt_stack[-1].append(value_256)
                                                                                                            value_257 = _Cell(value_256)
                                                                                                            _stmt_stack[-1].append(value_257)
                                                                                                            value_258 = _Cell("_init")
                                                                                                            _stmt_stack[-1].append(value_258)
                                                                                                            value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_257, value_258)
                                                                                                            _stmt_stack[-1].append(value_259)
                                                                                                            local_t2p_l289_4cb4af9464_259 = value_259
                                                                                                            _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_259)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_261 = local_t2p_l277_0aa4415d08_32.get()
                                                                                                            _stmt_stack[-1].append(value_261)
                                                                                                            value_262 = _Cell(value_261)
                                                                                                            _stmt_stack[-1].append(value_262)
                                                                                                            value_263 = local_t2p_l289_4cb4af9464_259
                                                                                                            value_264 = _Cell(value_263)
                                                                                                            _stmt_stack[-1].append(value_264)
                                                                                                            value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_262, value_264)
                                                                                                        value_266 = local_t2p_l289_4cb4af9464_259
                                                                                                        value_267 = value_266
                                                                                                    value_268 = _roots.keep(value_267)
                                                                                            value_269 = local_t2p_l266_fee92970db_10.get()
                                                                                            _stmt_stack[-1].append(value_269)
                                                                                            value_270 = _Cell(value_269)
                                                                                            _stmt_stack[-1].append(value_270)
                                                                                            value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270)
                                                                                            _stmt_stack[-1].append(value_271)
                                                                                            value_272 = _Cell(value_271)
                                                                                            _stmt_stack[-1].append(value_272)
                                                                                            value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_273)
                                                                                            value_274 = _Cell(value_273)
                                                                                            _stmt_stack[-1].append(value_274)
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_275 = local_t2p_l277_0aa4415d08_32.get()
                                                                                                    _stmt_stack[-1].append(value_275)
                                                                                                    value_276 = _Cell(value_275)
                                                                                                    _stmt_stack[-1].append(value_276)
                                                                                                    value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276)
                                                                                                    _stmt_stack[-1].append(value_277)
                                                                                                    value_278 = _Cell(value_277)
                                                                                                    _stmt_stack[-1].append(value_278)
                                                                                                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                    _stmt_stack[-1].append(value_279)
                                                                                                    value_280 = _Cell(value_279)
                                                                                                    _stmt_stack[-1].append(value_280)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_281 = local_t2p_l271_bf8de92c10_15.get()
                                                                                                            _stmt_stack[-1].append(value_281)
                                                                                                            value_282 = _Cell(value_281)
                                                                                                            _stmt_stack[-1].append(value_282)
                                                                                                            value_283 = _Cell("_payload")
                                                                                                            _stmt_stack[-1].append(value_283)
                                                                                                            value_284 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_282, value_283)
                                                                                                            _stmt_stack[-1].append(value_284)
                                                                                                            value_285 = _Cell(value_284)
                                                                                                            _stmt_stack[-1].append(value_285)
                                                                                                            value_286 = _roots.keep(_Vector([value_285], 1))
                                                                                                            local_t2p_l290_3751000242_286 = _roots.bind(_Cell(value_286))
                                                                                                        value_288 = _roots.keep(local_t2p_l290_3751000242_286)
                                                                                                        value_289 = value_288
                                                                                                    value_290 = _Cell(value_289)
                                                                                                    _stmt_stack[-1].append(value_290)
                                                                                                    value_291 = _Cell("invokeCallback")
                                                                                                    _stmt_stack[-1].append(value_291)
                                                                                                    value_292 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_292)
                                                                                                    value_293 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_278, value_280, value_290, value_291, value_292)
                                                                                                    _stmt_stack[-1].append(value_293)
                                                                                                    value_294 = _Cell(value_293)
                                                                                                    _stmt_stack[-1].append(value_294)
                                                                                                    value_295 = local_t2p_l272_de3e04135b_16.get()
                                                                                                    _stmt_stack[-1].append(value_295)
                                                                                                    value_296 = _Cell(value_295)
                                                                                                    _stmt_stack[-1].append(value_296)
                                                                                                    value_297 = local_t2p_l273_599ca134c8_17.get()
                                                                                                    _stmt_stack[-1].append(value_297)
                                                                                                    value_298 = _Cell(value_297)
                                                                                                    _stmt_stack[-1].append(value_298)
                                                                                                    value_299 = local_t2p_l274_814c01004e_18.get()
                                                                                                    _stmt_stack[-1].append(value_299)
                                                                                                    value_300 = _Cell(value_299)
                                                                                                    _stmt_stack[-1].append(value_300)
                                                                                                    value_301 = local_t2p_l275_13f950b6f8_19.get()
                                                                                                    _stmt_stack[-1].append(value_301)
                                                                                                    value_302 = _Cell(value_301)
                                                                                                    _stmt_stack[-1].append(value_302)
                                                                                                    value_303 = _roots.keep(_Vector([value_294, value_296, value_298, value_300, value_302], 5))
                                                                                                    local_t2p_l291_5809a249c8_303 = _roots.bind(_Cell(value_303))
                                                                                                value_305 = _roots.keep(local_t2p_l291_5809a249c8_303)
                                                                                                value_306 = value_305
                                                                                            value_307 = _Cell(value_306)
                                                                                            _stmt_stack[-1].append(value_307)
                                                                                            value_308 = _Cell("mapIntoArray")
                                                                                            _stmt_stack[-1].append(value_308)
                                                                                            value_309 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_309)
                                                                                            value_310 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_272, value_274, value_307, value_308, value_309)
                                                                                            _stmt_stack[-1].append(value_310)
                                                                                            value_311 = value_310
                                                                                        return value_311
                                                                                    value_312 = _roots.keep(value_255())
                                                                                    raise _Return(value_312)
                                                                            else:
                                                                                pass
                                                                    except _Thrown as value_205:
                                                                        if value_205.type_key == "_exception_837cd862a89d75":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l292_88a9b18506_312 = _roots.bind(_Cell(value_205.value))
                                                                        else:
                                                                            raise
                                                                except BaseException as value_205:
                                                                    value_204 = value_205
                                                                if not isinstance(value_204, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_204):
                                                                            pass
                                                                    except BaseException as value_205:
                                                                        value_204 = value_205
                                                                if value_204 is not None:
                                                                    raise value_204
                                                else:
                                                    pass
                                        value_144()
                                    except _Thrown as value_143:
                                        if value_143.type_key == "_exception_d50a020dd75706":
                                            with _roots.heap.scope_context:
                                                local_t2p_l293_f687b2b006_313 = _roots.bind(_Cell(value_143.value))
                                        else:
                                            raise
                                except BaseException as value_143:
                                    value_142 = value_143
                                if not isinstance(value_142, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_142):
                                            pass
                                    except BaseException as value_143:
                                        value_142 = value_143
                                if value_142 is not None:
                                    raise value_142
            with _roots.heap.statement_context:
                value_315 = local_t2p_l277_0aa4415d08_32.get()
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_318)
                if value_319:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_320 = local_t2p_l275_13f950b6f8_19.get()
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = _Cell(value_320)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = _Cell(value_322)
                                            _stmt_stack[-1].append(value_323)
                                            def value_324():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_325 = local_t2p_l271_bf8de92c10_15.get()
                                                        value_326 = _Cell(value_325)
                                                        value_327 = _Vector([value_326], 1)
                                                        local_t2p_l294_45012bf809_327 = _roots.bind(_Cell(value_327))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_329 = _roots.keep(local_t2p_l294_45012bf809_327)
                                                    value_330 = value_329
                                                return value_330
                                            value_331 = _roots.keep(value_324())
                                            value_332 = _Cell(value_331)
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = _Cell("callback")
                                            _stmt_stack[-1].append(value_333)
                                            value_334 = _Cell(True)
                                            _stmt_stack[-1].append(value_334)
                                            value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_321, value_323, value_332, value_333, value_334)
                                            _stmt_stack[-1].append(value_335)
                                            local_t2p_l295_2000fa4f39_335 = value_335
                                            _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_335)
                                        try:
                                            value_337 = local_t2p_l295_2000fa4f39_335
                                            local_t2p_l275_13f950b6f8_19.value = value_337
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_338 = local_t2p_l295_2000fa4f39_335
                                        value_339 = value_338
                                    value_340 = _roots.keep(value_339)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_341 = ""
                                            value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = _Cell(value_342)
                                            _stmt_stack[-1].append(value_343)
                                            value_344 = local_t2p_l274_814c01004e_18.get()
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell(value_344)
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_343, value_345)
                                            value_347 = value_346
                                            value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_347,))
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = _Cell(value_348)
                                            _stmt_stack[-1].append(value_349)
                                            value_350 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_349)
                                            if value_350:
                                                value_352 = "."
                                                value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_352,))
                                                _stmt_stack[-1].append(value_353)
                                                value_354 = _Cell(value_353)
                                                _stmt_stack[-1].append(value_354)
                                                value_355 = local_t2p_l264_f5e4a8caf5_8.get()
                                                _stmt_stack[-1].append(value_355)
                                                value_356 = _Cell(value_355)
                                                _stmt_stack[-1].append(value_356)
                                                value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356)
                                                _stmt_stack[-1].append(value_357)
                                                value_358 = _Cell(value_357)
                                                _stmt_stack[-1].append(value_358)
                                                value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_359)
                                                value_360 = _Cell(value_359)
                                                _stmt_stack[-1].append(value_360)
                                                def value_361():
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_362 = local_t2p_l271_bf8de92c10_15.get()
                                                            value_363 = _Cell(value_362)
                                                            value_364 = 0.0
                                                            value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_364,))
                                                            value_366 = _Cell(value_365)
                                                            value_367 = _Vector([value_363, value_366], 2)
                                                            local_t2p_l296_e9b6d1fa5b_367 = _roots.bind(_Cell(value_367))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_369 = _roots.keep(local_t2p_l296_e9b6d1fa5b_367)
                                                        value_370 = value_369
                                                    return value_370
                                                value_371 = _roots.keep(value_361())
                                                value_372 = _Cell(value_371)
                                                _stmt_stack[-1].append(value_372)
                                                value_373 = _Cell("getElementKey")
                                                _stmt_stack[-1].append(value_373)
                                                value_374 = _Cell(True)
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_358, value_360, value_372, value_373, value_374)
                                                _stmt_stack[-1].append(value_375)
                                                value_376 = _Cell(value_375)
                                                _stmt_stack[-1].append(value_376)
                                                value_377 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_354, value_376)
                                                _stmt_stack[-1].append(value_377)
                                                value_351 = value_377
                                            else:
                                                value_378 = local_t2p_l274_814c01004e_18.get()
                                                _stmt_stack[-1].append(value_378)
                                                value_351 = value_378
                                            local_t2p_l297_2848b409cc_378 = value_351
                                            _roots.scopes[-1].append(local_t2p_l297_2848b409cc_378)
                                        _stmt_stack.append([])
                                        try:
                                            value_380 = local_t2p_l277_0aa4415d08_32.get()
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = local_t2p_l297_2848b409cc_378
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_381, value_383)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_385 = local_t2p_l297_2848b409cc_378
                                        value_386 = value_385
                                    value_387 = _roots.keep(value_386)
                            with _roots.heap.statement_context:
                                value_388 = local_t2p_l260_14554628c3_4.get()
                                _stmt_stack[-1].append(value_388)
                                value_389 = _Cell(value_388)
                                _stmt_stack[-1].append(value_389)
                                value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389)
                                _stmt_stack[-1].append(value_390)
                                value_391 = _Cell(value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_392)
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                with _roots.heap.scope_context:
                                    try:
                                        value_394 = local_t2p_l275_13f950b6f8_19.get()
                                        value_395 = _Cell(value_394)
                                        value_396 = _Vector([value_395], 1)
                                        local_t2p_l298_485020c907_396 = _roots.bind(_Cell(value_396))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_398 = _roots.keep(local_t2p_l298_485020c907_396)
                                    value_399 = value_398
                                value_400 = _Cell(value_399)
                                _stmt_stack[-1].append(value_400)
                                value_401 = _Cell("isArrayImpl")
                                _stmt_stack[-1].append(value_401)
                                value_402 = _Cell(True)
                                _stmt_stack[-1].append(value_402)
                                value_403 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_391, value_393, value_400, value_401, value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = _Cell(value_403)
                                _stmt_stack[-1].append(value_404)
                                value_405 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_404)
                                if value_405:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_407():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_408 = ""
                                                            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
                                                            local_t2p_l299_75376850f1_409 = value_409
                                                            _roots.scopes[-1].append(local_t2p_l299_75376850f1_409)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_411 = local_t2p_l299_75376850f1_409
                                                            local_t2p_l273_599ca134c8_17.value = value_411
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_412 = local_t2p_l299_75376850f1_409
                                                        value_413 = value_412
                                                    value_414 = _roots.keep(value_413)
                                                return value_414
                                            value_415 = _roots.keep(value_407())
                                        with _roots.heap.statement_context:
                                            def value_416():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = _Cell(value_417)
                                                        _stmt_stack[-1].append(value_418)
                                                        value_419 = local_t2p_l277_0aa4415d08_32.get()
                                                        _stmt_stack[-1].append(value_419)
                                                        value_420 = _Cell(value_419)
                                                        _stmt_stack[-1].append(value_420)
                                                        value_421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_420)
                                                        _stmt_stack[-1].append(value_421)
                                                        value_422 = _Cell(value_421)
                                                        _stmt_stack[-1].append(value_422)
                                                        value_423 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_418, value_422)
                                                        value_424 = not (value_423)
                                                        value_425 = value_424
                                                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_425,))
                                                        _stmt_stack[-1].append(value_426)
                                                        local_t2p_l300_5837fcac6d_426 = value_426
                                                        _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_426)
                                                    value_428 = local_t2p_l300_5837fcac6d_426
                                                    value_429 = _Cell(value_428)
                                                    _stmt_stack[-1].append(value_429)
                                                    value_430 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_429)
                                                    if value_430:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_432 = local_t2p_l277_0aa4415d08_32.get()
                                                                            _stmt_stack[-1].append(value_432)
                                                                            value_433 = _Cell(value_432)
                                                                            _stmt_stack[-1].append(value_433)
                                                                            value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_433)
                                                                            _stmt_stack[-1].append(value_434)
                                                                            local_t2p_l301_ffbfeb1fe0_434 = value_434
                                                                            _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_434)
                                                                        with _roots.heap.statement_context:
                                                                            value_436 = local_t2p_l301_ffbfeb1fe0_434
                                                                            value_437 = _Cell(value_436)
                                                                            _stmt_stack[-1].append(value_437)
                                                                            value_438 = "replace"
                                                                            value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
                                                                            _stmt_stack[-1].append(value_439)
                                                                            value_440 = _Cell(value_439)
                                                                            _stmt_stack[-1].append(value_440)
                                                                            value_441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_437, value_440)
                                                                            _stmt_stack[-1].append(value_441)
                                                                            local_t2p_l302_10e8864d93_441 = value_441
                                                                            _roots.scopes[-1].append(local_t2p_l302_10e8864d93_441)
                                                                        with _roots.heap.statement_context:
                                                                            value_443 = local_t2p_l301_ffbfeb1fe0_434
                                                                            value_444 = _Cell(value_443)
                                                                            _stmt_stack[-1].append(value_444)
                                                                            value_445 = local_t2p_l302_10e8864d93_441
                                                                            value_446 = _Cell(value_445)
                                                                            _stmt_stack[-1].append(value_446)
                                                                            value_447 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_444, value_446)
                                                                            _stmt_stack[-1].append(value_447)
                                                                            local_t2p_l303_3e82642130_447 = value_447
                                                                            _roots.scopes[-1].append(local_t2p_l303_3e82642130_447)
                                                                        value_449 = local_t2p_l303_3e82642130_447
                                                                        value_450 = _Cell(value_449)
                                                                        _stmt_stack[-1].append(value_450)
                                                                        value_451 = local_t2p_l301_ffbfeb1fe0_434
                                                                        value_452 = _Cell(value_451)
                                                                        _stmt_stack[-1].append(value_452)
                                                                        value_453 = local_t2p_l302_10e8864d93_441
                                                                        value_454 = _Cell(value_453)
                                                                        _stmt_stack[-1].append(value_454)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_455 = local_t2p_l263_8a9df07565_7.get()
                                                                                _stmt_stack[-1].append(value_455)
                                                                                value_456 = _Cell(value_455)
                                                                                _stmt_stack[-1].append(value_456)
                                                                                value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_456)
                                                                                _stmt_stack[-1].append(value_457)
                                                                                value_458 = _Cell(value_457)
                                                                                _stmt_stack[-1].append(value_458)
                                                                                value_459 = "$&/"
                                                                                value_460 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_459,))
                                                                                _stmt_stack[-1].append(value_460)
                                                                                value_461 = _Cell(value_460)
                                                                                _stmt_stack[-1].append(value_461)
                                                                                value_462 = _roots.keep(_Vector([value_458, value_461], 2))
                                                                                local_t2p_l304_f7bf752b09_462 = _roots.bind(_Cell(value_462))
                                                                            value_464 = _roots.keep(local_t2p_l304_f7bf752b09_462)
                                                                            value_465 = value_464
                                                                        value_466 = _Cell(value_465)
                                                                        _stmt_stack[-1].append(value_466)
                                                                        value_467 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_450, value_452, value_454, value_466)
                                                                        _stmt_stack[-1].append(value_467)
                                                                        value_468 = value_467
                                                                    value_469 = _Cell(value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = "/"
                                                                    value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_470,))
                                                                    _stmt_stack[-1].append(value_471)
                                                                    value_472 = _Cell(value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_469, value_472)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    local_t2p_l305_b60955803d_473 = value_473
                                                                    _roots.scopes[-1].append(local_t2p_l305_b60955803d_473)
                                                                try:
                                                                    value_475 = local_t2p_l305_b60955803d_473
                                                                    local_t2p_l273_599ca134c8_17.value = value_475
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_476 = local_t2p_l305_b60955803d_473
                                                                value_477 = value_476
                                                            value_478 = _roots.keep(value_477)
                                                        value_431 = value_478
                                                    else:
                                                        value_479 = local_t2p_l300_5837fcac6d_426
                                                        value_431 = value_479
                                                    value_480 = _roots.keep(value_431)
                                                return value_480
                                            value_481 = _roots.keep(value_416())
                                        value_482 = local_t2p_l266_fee92970db_10.get()
                                        _stmt_stack[-1].append(value_482)
                                        value_483 = _Cell(value_482)
                                        _stmt_stack[-1].append(value_483)
                                        value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483)
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = _Cell(value_484)
                                        _stmt_stack[-1].append(value_485)
                                        value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_486)
                                        value_487 = _Cell(value_486)
                                        _stmt_stack[-1].append(value_487)
                                        def value_488():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_489 = local_t2p_l275_13f950b6f8_19.get()
                                                    _stmt_stack[-1].append(value_489)
                                                    value_490 = _Cell(value_489)
                                                    _stmt_stack[-1].append(value_490)
                                                    value_491 = local_t2p_l272_de3e04135b_16.get()
                                                    _stmt_stack[-1].append(value_491)
                                                    value_492 = _Cell(value_491)
                                                    _stmt_stack[-1].append(value_492)
                                                    value_493 = local_t2p_l273_599ca134c8_17.get()
                                                    _stmt_stack[-1].append(value_493)
                                                    value_494 = _Cell(value_493)
                                                    _stmt_stack[-1].append(value_494)
                                                    value_495 = ""
                                                    value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_495,))
                                                    _stmt_stack[-1].append(value_496)
                                                    value_497 = _Cell(value_496)
                                                    _stmt_stack[-1].append(value_497)
                                                    value_498 = _Cell("")
                                                    _stmt_stack[-1].append(value_498)
                                                    value_499 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_499)
                                                    value_500 = _Cell("function(c){return c}")
                                                    _stmt_stack[-1].append(value_500)
                                                    value_501 = _Cell(True)
                                                    _stmt_stack[-1].append(value_501)
                                                    value_502 = _Cell(True)
                                                    _stmt_stack[-1].append(value_502)
                                                    def value_503():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_535fadb75e6a.fn_chunk_react_mjs_t2p_call_5051____cec6be321a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_503()
                                                        return _Function(unit_535fadb75e6a.fn_chunk_react_mjs_t2p_call_5051____cec6be321a, invoke, clone, state._function_code(unit_535fadb75e6a.fn_chunk_react_mjs_t2p_call_5051____cec6be321a), (state, ))
                                                    value_504 = _roots.keep(value_503())
                                                    value_505 = _Cell(value_504)
                                                    _stmt_stack[-1].append(value_505)
                                                    value_506 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_498, value_499, value_500, value_501, value_502, value_505)
                                                    _stmt_stack[-1].append(value_506)
                                                    value_507 = _Cell(value_506)
                                                    _stmt_stack[-1].append(value_507)
                                                    value_508 = _roots.keep(_Vector([value_490, value_492, value_494, value_497, value_507], 5))
                                                    local_t2p_l306_e215249c92_508 = _roots.bind(_Cell(value_508))
                                                value_510 = _roots.keep(local_t2p_l306_e215249c92_508)
                                                value_511 = value_510
                                            return value_511
                                        value_512 = _roots.keep(value_488())
                                        value_513 = _Cell(value_512)
                                        _stmt_stack[-1].append(value_513)
                                        value_514 = _Cell("mapIntoArray")
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = _Cell(True)
                                        _stmt_stack[-1].append(value_515)
                                        value_516 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_485, value_487, value_513, value_514, value_515)
                                        _stmt_stack[-1].append(value_516)
                                        value_517 = value_516
                                    value_406 = value_517
                                else:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_518 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_518)
                                            value_519 = _Cell(value_518)
                                            _stmt_stack[-1].append(value_519)
                                            value_520 = local_t2p_l275_13f950b6f8_19.get()
                                            _stmt_stack[-1].append(value_520)
                                            value_521 = _Cell(value_520)
                                            _stmt_stack[-1].append(value_521)
                                            value_522 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_519, value_521)
                                            value_523 = not (value_522)
                                            value_524 = value_523
                                            value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_524,))
                                            _stmt_stack[-1].append(value_525)
                                            local_t2p_l307_165bfd6498_525 = value_525
                                            _roots.scopes[-1].append(local_t2p_l307_165bfd6498_525)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_527 = local_t2p_l307_165bfd6498_525
                                        value_528 = _Cell(value_527)
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_528)
                                        if value_529:
                                            def value_531():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_532 = local_t2p_l262_1a84a42345_6.get()
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = _Cell(value_532)
                                                                _stmt_stack[-1].append(value_533)
                                                                value_534 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_533)
                                                                _stmt_stack[-1].append(value_534)
                                                                value_535 = _Cell(value_534)
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = _Cell(value_536)
                                                                _stmt_stack[-1].append(value_537)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_538 = local_t2p_l275_13f950b6f8_19.get()
                                                                        value_539 = _Cell(value_538)
                                                                        value_540 = _Vector([value_539], 1)
                                                                        local_t2p_l308_3e54626ab3_540 = _roots.bind(_Cell(value_540))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_542 = _roots.keep(local_t2p_l308_3e54626ab3_540)
                                                                    value_543 = value_542
                                                                value_544 = _Cell(value_543)
                                                                _stmt_stack[-1].append(value_544)
                                                                value_545 = _Cell("isValidElement")
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = _Cell(True)
                                                                _stmt_stack[-1].append(value_546)
                                                                value_547 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_535, value_537, value_544, value_545, value_546)
                                                                _stmt_stack[-1].append(value_547)
                                                                local_t2p_l309_1a90556cb8_547 = value_547
                                                                _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_547)
                                                            value_549 = local_t2p_l309_1a90556cb8_547
                                                            value_550 = _Cell(value_549)
                                                            _stmt_stack[-1].append(value_550)
                                                            value_551 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_550)
                                                            if value_551:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_553 = local_t2p_l261_2cf8e99793_5.get()
                                                                            _stmt_stack[-1].append(value_553)
                                                                            value_554 = _Cell(value_553)
                                                                            _stmt_stack[-1].append(value_554)
                                                                            value_555 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_554)
                                                                            _stmt_stack[-1].append(value_555)
                                                                            value_556 = _Cell(value_555)
                                                                            _stmt_stack[-1].append(value_556)
                                                                            value_557 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_557)
                                                                            value_558 = _Cell(value_557)
                                                                            _stmt_stack[-1].append(value_558)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_559 = local_t2p_l275_13f950b6f8_19.get()
                                                                                    _stmt_stack[-1].append(value_559)
                                                                                    value_560 = _Cell(value_559)
                                                                                    _stmt_stack[-1].append(value_560)
                                                                                    value_561 = local_t2p_l273_599ca134c8_17.get()
                                                                                    _stmt_stack[-1].append(value_561)
                                                                                    value_562 = _Cell(value_561)
                                                                                    _stmt_stack[-1].append(value_562)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                            _stmt_stack[-1].append(value_563)
                                                                                            value_564 = _Cell(value_563)
                                                                                            _stmt_stack[-1].append(value_564)
                                                                                            value_565 = local_t2p_l275_13f950b6f8_19.get()
                                                                                            _stmt_stack[-1].append(value_565)
                                                                                            value_566 = _Cell(value_565)
                                                                                            _stmt_stack[-1].append(value_566)
                                                                                            value_567 = _Cell("key")
                                                                                            _stmt_stack[-1].append(value_567)
                                                                                            value_568 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_566, value_567)
                                                                                            _stmt_stack[-1].append(value_568)
                                                                                            value_569 = _Cell(value_568)
                                                                                            _stmt_stack[-1].append(value_569)
                                                                                            value_570 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_564, value_569)
                                                                                            value_571 = value_570
                                                                                            value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_571,))
                                                                                            _stmt_stack[-1].append(value_572)
                                                                                            local_t2p_l310_3975a271aa_572 = value_572
                                                                                            _roots.scopes[-1].append(local_t2p_l310_3975a271aa_572)
                                                                                        value_574 = local_t2p_l310_3975a271aa_572
                                                                                        value_575 = _Cell(value_574)
                                                                                        _stmt_stack[-1].append(value_575)
                                                                                        value_576 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_575)
                                                                                        if value_576:
                                                                                            value_578 = local_t2p_l310_3975a271aa_572
                                                                                            value_577 = value_578
                                                                                        else:
                                                                                            def value_579():
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_580 = local_t2p_l271_bf8de92c10_15.get()
                                                                                                        local_t2p_l311_53ad2dc0e0_580 = value_580
                                                                                                        _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_580)
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_582 = local_t2p_l311_53ad2dc0e0_580
                                                                                                    value_583 = _Cell(value_582)
                                                                                                    _stmt_stack[-1].append(value_583)
                                                                                                    value_584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_583)
                                                                                                    if value_584:
                                                                                                        value_586 = local_t2p_l271_bf8de92c10_15.get()
                                                                                                        _stmt_stack[-1].append(value_586)
                                                                                                        value_587 = _Cell(value_586)
                                                                                                        _stmt_stack[-1].append(value_587)
                                                                                                        value_588 = _Cell("key")
                                                                                                        _stmt_stack[-1].append(value_588)
                                                                                                        value_589 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_587, value_588)
                                                                                                        _stmt_stack[-1].append(value_589)
                                                                                                        value_590 = _Cell(value_589)
                                                                                                        _stmt_stack[-1].append(value_590)
                                                                                                        value_591 = local_t2p_l275_13f950b6f8_19.get()
                                                                                                        _stmt_stack[-1].append(value_591)
                                                                                                        value_592 = _Cell(value_591)
                                                                                                        _stmt_stack[-1].append(value_592)
                                                                                                        value_593 = _Cell("key")
                                                                                                        _stmt_stack[-1].append(value_593)
                                                                                                        value_594 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_592, value_593)
                                                                                                        _stmt_stack[-1].append(value_594)
                                                                                                        value_595 = _Cell(value_594)
                                                                                                        _stmt_stack[-1].append(value_595)
                                                                                                        value_596 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_590, value_595)
                                                                                                        value_597 = value_596
                                                                                                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_597,))
                                                                                                        _stmt_stack[-1].append(value_598)
                                                                                                        value_585 = value_598
                                                                                                    else:
                                                                                                        value_599 = local_t2p_l311_53ad2dc0e0_580
                                                                                                        value_585 = value_599
                                                                                                    value_600 = _roots.keep(value_585)
                                                                                                return value_600
                                                                                            value_601 = _roots.keep(value_579())
                                                                                            value_577 = value_601
                                                                                        value_602 = _roots.keep(value_577)
                                                                                    value_603 = _Cell(value_602)
                                                                                    _stmt_stack[-1].append(value_603)
                                                                                    value_604 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_603)
                                                                                    if value_604:
                                                                                        value_606 = ""
                                                                                        value_607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_606,))
                                                                                        _stmt_stack[-1].append(value_607)
                                                                                        value_605 = value_607
                                                                                    else:
                                                                                        def value_608():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_609 = ""
                                                                                                    value_610 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_609,))
                                                                                                    _stmt_stack[-1].append(value_610)
                                                                                                    value_611 = _Cell(value_610)
                                                                                                    _stmt_stack[-1].append(value_611)
                                                                                                    value_612 = local_t2p_l275_13f950b6f8_19.get()
                                                                                                    _stmt_stack[-1].append(value_612)
                                                                                                    value_613 = _Cell(value_612)
                                                                                                    _stmt_stack[-1].append(value_613)
                                                                                                    value_614 = _Cell("key")
                                                                                                    _stmt_stack[-1].append(value_614)
                                                                                                    value_615 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_613, value_614)
                                                                                                    _stmt_stack[-1].append(value_615)
                                                                                                    value_616 = _Cell(value_615)
                                                                                                    _stmt_stack[-1].append(value_616)
                                                                                                    value_617 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_611, value_616)
                                                                                                    _stmt_stack[-1].append(value_617)
                                                                                                    local_t2p_l312_ab6f8b126c_617 = value_617
                                                                                                    _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_617)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_619 = local_t2p_l312_ab6f8b126c_617
                                                                                                    value_620 = _Cell(value_619)
                                                                                                    _stmt_stack[-1].append(value_620)
                                                                                                    value_621 = "replace"
                                                                                                    value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_621,))
                                                                                                    _stmt_stack[-1].append(value_622)
                                                                                                    value_623 = _Cell(value_622)
                                                                                                    _stmt_stack[-1].append(value_623)
                                                                                                    value_624 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_620, value_623)
                                                                                                    _stmt_stack[-1].append(value_624)
                                                                                                    local_t2p_l313_f74b5ddcdd_624 = value_624
                                                                                                    _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_624)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_626 = local_t2p_l312_ab6f8b126c_617
                                                                                                    value_627 = _Cell(value_626)
                                                                                                    _stmt_stack[-1].append(value_627)
                                                                                                    value_628 = local_t2p_l313_f74b5ddcdd_624
                                                                                                    value_629 = _Cell(value_628)
                                                                                                    _stmt_stack[-1].append(value_629)
                                                                                                    value_630 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_627, value_629)
                                                                                                    _stmt_stack[-1].append(value_630)
                                                                                                    local_t2p_l314_1c638b37ab_630 = value_630
                                                                                                    _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_630)
                                                                                                value_632 = local_t2p_l314_1c638b37ab_630
                                                                                                value_633 = _Cell(value_632)
                                                                                                _stmt_stack[-1].append(value_633)
                                                                                                value_634 = local_t2p_l312_ab6f8b126c_617
                                                                                                value_635 = _Cell(value_634)
                                                                                                _stmt_stack[-1].append(value_635)
                                                                                                value_636 = local_t2p_l313_f74b5ddcdd_624
                                                                                                value_637 = _Cell(value_636)
                                                                                                _stmt_stack[-1].append(value_637)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_638 = local_t2p_l263_8a9df07565_7.get()
                                                                                                        _stmt_stack[-1].append(value_638)
                                                                                                        value_639 = _Cell(value_638)
                                                                                                        _stmt_stack[-1].append(value_639)
                                                                                                        value_640 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_639)
                                                                                                        _stmt_stack[-1].append(value_640)
                                                                                                        value_641 = _Cell(value_640)
                                                                                                        _stmt_stack[-1].append(value_641)
                                                                                                        value_642 = "$&/"
                                                                                                        value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_642,))
                                                                                                        _stmt_stack[-1].append(value_643)
                                                                                                        value_644 = _Cell(value_643)
                                                                                                        _stmt_stack[-1].append(value_644)
                                                                                                        value_645 = _roots.keep(_Vector([value_641, value_644], 2))
                                                                                                        local_t2p_l315_124c45f2b1_645 = _roots.bind(_Cell(value_645))
                                                                                                    value_647 = _roots.keep(local_t2p_l315_124c45f2b1_645)
                                                                                                    value_648 = value_647
                                                                                                value_649 = _Cell(value_648)
                                                                                                _stmt_stack[-1].append(value_649)
                                                                                                value_650 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_633, value_635, value_637, value_649)
                                                                                                _stmt_stack[-1].append(value_650)
                                                                                                value_651 = value_650
                                                                                            return value_651
                                                                                        value_652 = _roots.keep(value_608())
                                                                                        value_653 = _Cell(value_652)
                                                                                        _stmt_stack[-1].append(value_653)
                                                                                        value_654 = "/"
                                                                                        value_655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_654,))
                                                                                        _stmt_stack[-1].append(value_655)
                                                                                        value_656 = _Cell(value_655)
                                                                                        _stmt_stack[-1].append(value_656)
                                                                                        value_657 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_653, value_656)
                                                                                        _stmt_stack[-1].append(value_657)
                                                                                        value_605 = value_657
                                                                                    value_658 = _Cell(value_605)
                                                                                    _stmt_stack[-1].append(value_658)
                                                                                    value_659 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_562, value_658)
                                                                                    _stmt_stack[-1].append(value_659)
                                                                                    value_660 = _Cell(value_659)
                                                                                    _stmt_stack[-1].append(value_660)
                                                                                    value_661 = local_t2p_l277_0aa4415d08_32.get()
                                                                                    _stmt_stack[-1].append(value_661)
                                                                                    value_662 = _Cell(value_661)
                                                                                    _stmt_stack[-1].append(value_662)
                                                                                    value_663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_662)
                                                                                    _stmt_stack[-1].append(value_663)
                                                                                    value_664 = _Cell(value_663)
                                                                                    _stmt_stack[-1].append(value_664)
                                                                                    value_665 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_660, value_664)
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    value_666 = _Cell(value_665)
                                                                                    _stmt_stack[-1].append(value_666)
                                                                                    value_667 = _roots.keep(_Vector([value_560, value_666], 2))
                                                                                    local_t2p_l316_152145f1e3_667 = _roots.bind(_Cell(value_667))
                                                                                value_669 = _roots.keep(local_t2p_l316_152145f1e3_667)
                                                                                value_670 = value_669
                                                                            value_671 = _Cell(value_670)
                                                                            _stmt_stack[-1].append(value_671)
                                                                            value_672 = _Cell("cloneAndReplaceKey")
                                                                            _stmt_stack[-1].append(value_672)
                                                                            value_673 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_673)
                                                                            value_674 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_556, value_558, value_671, value_672, value_673)
                                                                            _stmt_stack[-1].append(value_674)
                                                                            local_t2p_l317_421895d534_674 = value_674
                                                                            _roots.scopes[-1].append(local_t2p_l317_421895d534_674)
                                                                        try:
                                                                            value_676 = local_t2p_l317_421895d534_674
                                                                            local_t2p_l275_13f950b6f8_19.value = value_676
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_677 = local_t2p_l317_421895d534_674
                                                                        value_678 = value_677
                                                                    value_679 = _roots.keep(value_678)
                                                                value_552 = value_679
                                                            else:
                                                                value_680 = local_t2p_l309_1a90556cb8_547
                                                                value_552 = value_680
                                                            value_681 = _roots.keep(value_552)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_682 = local_t2p_l272_de3e04135b_16.get()
                                                            local_t2p_l318_9016ab678c_682 = value_682
                                                            _roots.scopes[-1].append(local_t2p_l318_9016ab678c_682)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_684 = local_t2p_l318_9016ab678c_682
                                                            value_685 = _Cell(value_684)
                                                            _stmt_stack[-1].append(value_685)
                                                            value_686 = "push"
                                                            value_687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_686,))
                                                            _stmt_stack[-1].append(value_687)
                                                            value_688 = _Cell(value_687)
                                                            _stmt_stack[-1].append(value_688)
                                                            value_689 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_685, value_688)
                                                            _stmt_stack[-1].append(value_689)
                                                            local_t2p_l319_55f9447d0a_689 = value_689
                                                            _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_689)
                                                        with _roots.heap.statement_context:
                                                            value_691 = local_t2p_l318_9016ab678c_682
                                                            value_692 = _Cell(value_691)
                                                            _stmt_stack[-1].append(value_692)
                                                            value_693 = local_t2p_l319_55f9447d0a_689
                                                            value_694 = _Cell(value_693)
                                                            _stmt_stack[-1].append(value_694)
                                                            value_695 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_692, value_694)
                                                            _stmt_stack[-1].append(value_695)
                                                            local_t2p_l320_011cf9de93_695 = value_695
                                                            _roots.scopes[-1].append(local_t2p_l320_011cf9de93_695)
                                                        value_697 = local_t2p_l320_011cf9de93_695
                                                        value_698 = _Cell(value_697)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = local_t2p_l318_9016ab678c_682
                                                        value_700 = _Cell(value_699)
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = local_t2p_l319_55f9447d0a_689
                                                        value_702 = _Cell(value_701)
                                                        _stmt_stack[-1].append(value_702)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_703 = local_t2p_l275_13f950b6f8_19.get()
                                                                value_704 = _Cell(value_703)
                                                                value_705 = _Vector([value_704], 1)
                                                                local_t2p_l321_fbd27d887b_705 = _roots.bind(_Cell(value_705))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_707 = _roots.keep(local_t2p_l321_fbd27d887b_705)
                                                            value_708 = value_707
                                                        value_709 = _Cell(value_708)
                                                        _stmt_stack[-1].append(value_709)
                                                        value_710 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_698, value_700, value_702, value_709)
                                                        _stmt_stack[-1].append(value_710)
                                                        value_711 = value_710
                                                    value_712 = _roots.keep(value_711)
                                                return value_712
                                            value_713 = _roots.keep(value_531())
                                            value_530 = value_713
                                        else:
                                            value_714 = local_t2p_l307_165bfd6498_525
                                            value_530 = value_714
                                        value_715 = _roots.keep(value_530)
                                    value_406 = value_715
                            value_716 = 1.0
                            value_717 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_716,))
                            _stmt_stack[-1].append(value_717)
                            value_718 = value_717
                        raise _Return(value_718)
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_719 = 0.0
                            value_720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_719,))
                            local_t2p_l322_de35ee4485_720 = value_720
                            _roots.scopes[-1].append(local_t2p_l322_de35ee4485_720)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_722 = local_t2p_l277_0aa4415d08_32.get()
                            _stmt_stack[-1].append(value_722)
                            value_723 = _Cell(value_722)
                            _stmt_stack[-1].append(value_723)
                            value_724 = local_t2p_l322_de35ee4485_720
                            value_725 = _Cell(value_724)
                            _stmt_stack[-1].append(value_725)
                            value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_723, value_725)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_727 = local_t2p_l322_de35ee4485_720
                        value_728 = value_727
                    value_729 = _roots.keep(value_728)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_730 = local_t2p_l278_ed361bf816_41.get()
                _stmt_stack[-1].append(value_730)
                value_731 = _Cell(value_730)
                _stmt_stack[-1].append(value_731)
                value_732 = ""
                value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_732,))
                _stmt_stack[-1].append(value_733)
                value_734 = _Cell(value_733)
                _stmt_stack[-1].append(value_734)
                value_735 = local_t2p_l274_814c01004e_18.get()
                _stmt_stack[-1].append(value_735)
                value_736 = _Cell(value_735)
                _stmt_stack[-1].append(value_736)
                value_737 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_734, value_736)
                value_738 = value_737
                value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_738,))
                _stmt_stack[-1].append(value_739)
                value_740 = _Cell(value_739)
                _stmt_stack[-1].append(value_740)
                value_741 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_740)
                if value_741:
                    value_743 = "."
                    value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_743,))
                    _stmt_stack[-1].append(value_744)
                    value_742 = value_744
                else:
                    value_745 = local_t2p_l274_814c01004e_18.get()
                    _stmt_stack[-1].append(value_745)
                    value_746 = _Cell(value_745)
                    _stmt_stack[-1].append(value_746)
                    value_747 = ":"
                    value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_747,))
                    _stmt_stack[-1].append(value_748)
                    value_749 = _Cell(value_748)
                    _stmt_stack[-1].append(value_749)
                    value_750 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_746, value_749)
                    _stmt_stack[-1].append(value_750)
                    value_742 = value_750
                value_751 = _Cell(value_742)
                _stmt_stack[-1].append(value_751)
                value_752 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_731, value_751)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l323_ed570822ba_752 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_754 = local_t2p_l323_ed570822ba_752
                    if value_754:
                        with _roots.heap.statement_context:
                            value_755 = local_t2p_l260_14554628c3_4.get()
                            _stmt_stack[-1].append(value_755)
                            value_756 = _Cell(value_755)
                            _stmt_stack[-1].append(value_756)
                            value_757 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_756)
                            _stmt_stack[-1].append(value_757)
                            value_758 = _Cell(value_757)
                            _stmt_stack[-1].append(value_758)
                            value_759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_759)
                            value_760 = _Cell(value_759)
                            _stmt_stack[-1].append(value_760)
                            with _roots.heap.scope_context:
                                try:
                                    value_761 = local_t2p_l271_bf8de92c10_15.get()
                                    value_762 = _Cell(value_761)
                                    value_763 = _Vector([value_762], 1)
                                    local_t2p_l324_b4cf9a5979_763 = _roots.bind(_Cell(value_763))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_765 = _roots.keep(local_t2p_l324_b4cf9a5979_763)
                                value_766 = value_765
                            value_767 = _Cell(value_766)
                            _stmt_stack[-1].append(value_767)
                            value_768 = _Cell("isArrayImpl")
                            _stmt_stack[-1].append(value_768)
                            value_769 = _Cell(True)
                            _stmt_stack[-1].append(value_769)
                            value_770 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_758, value_760, value_767, value_768, value_769)
                            _stmt_stack[-1].append(value_770)
                            value_771 = _Cell(value_770)
                            _stmt_stack[-1].append(value_771)
                            value_772 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_771)
                            if value_772:
                                try:
                                    local_t2p_l323_ed570822ba_752 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_773 = local_t2p_l279_6d31a1df08_50.get()
                                        _stmt_stack[-1].append(value_773)
                                        value_774 = _Cell(value_773)
                                        _stmt_stack[-1].append(value_774)
                                        value_775 = 0.0
                                        value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_775,))
                                        _stmt_stack[-1].append(value_776)
                                        value_777 = _Cell(value_776)
                                        _stmt_stack[-1].append(value_777)
                                        value_778 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_774, value_777)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                            _stmt_stack.append([])
                                            try:
                                                value_779 = local_t2p_l279_6d31a1df08_50.get()
                                                _stmt_stack[-1].append(value_779)
                                                value_780 = _Cell(value_779)
                                                _stmt_stack[-1].append(value_780)
                                                value_781 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_780)
                                                _stmt_stack[-1].append(value_781)
                                                value_782 = _Cell(value_781)
                                                _stmt_stack[-1].append(value_782)
                                                value_783 = local_t2p_l271_bf8de92c10_15.get()
                                                _stmt_stack[-1].append(value_783)
                                                value_784 = _Cell(value_783)
                                                _stmt_stack[-1].append(value_784)
                                                value_785 = _Cell("length")
                                                _stmt_stack[-1].append(value_785)
                                                value_786 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_784, value_785)
                                                _stmt_stack[-1].append(value_786)
                                                value_787 = _Cell(value_786)
                                                _stmt_stack[-1].append(value_787)
                                                value_788 = _Cell("Lt")
                                                _stmt_stack[-1].append(value_788)
                                                value_789 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_782, value_787, value_788)
                                                value_790 = value_789
                                                value_791 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_790,))
                                                _stmt_stack[-1].append(value_791)
                                                value_792 = _Cell(value_791)
                                                _stmt_stack[-1].append(value_792)
                                                value_793 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_792)
                                                value_794 = value_793
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_794:
                                                break
                                            try:
                                                def value_795():
                                                    nonlocal local_t2p_l323_ed570822ba_752
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_796 = local_t2p_l271_bf8de92c10_15.get()
                                                                            _stmt_stack[-1].append(value_796)
                                                                            value_797 = _Cell(value_796)
                                                                            _stmt_stack[-1].append(value_797)
                                                                            value_798 = local_t2p_l279_6d31a1df08_50.get()
                                                                            _stmt_stack[-1].append(value_798)
                                                                            value_799 = _Cell(value_798)
                                                                            _stmt_stack[-1].append(value_799)
                                                                            value_800 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_799)
                                                                            _stmt_stack[-1].append(value_800)
                                                                            value_801 = _Cell(value_800)
                                                                            _stmt_stack[-1].append(value_801)
                                                                            value_802 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_797, value_801)
                                                                            _stmt_stack[-1].append(value_802)
                                                                            local_t2p_l325_70cef00322_802 = value_802
                                                                            _roots.scopes[-1].append(local_t2p_l325_70cef00322_802)
                                                                        try:
                                                                            value_804 = local_t2p_l325_70cef00322_802
                                                                            local_t2p_l274_814c01004e_18.value = value_804
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_805 = local_t2p_l325_70cef00322_802
                                                                        value_806 = value_805
                                                                    value_807 = _roots.keep(value_806)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_808 = local_t2p_l278_ed361bf816_41.get()
                                                                            _stmt_stack[-1].append(value_808)
                                                                            value_809 = _Cell(value_808)
                                                                            _stmt_stack[-1].append(value_809)
                                                                            value_810 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_809)
                                                                            _stmt_stack[-1].append(value_810)
                                                                            value_811 = _Cell(value_810)
                                                                            _stmt_stack[-1].append(value_811)
                                                                            value_812 = local_t2p_l264_f5e4a8caf5_8.get()
                                                                            _stmt_stack[-1].append(value_812)
                                                                            value_813 = _Cell(value_812)
                                                                            _stmt_stack[-1].append(value_813)
                                                                            value_814 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_813)
                                                                            _stmt_stack[-1].append(value_814)
                                                                            value_815 = _Cell(value_814)
                                                                            _stmt_stack[-1].append(value_815)
                                                                            value_816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_816)
                                                                            value_817 = _Cell(value_816)
                                                                            _stmt_stack[-1].append(value_817)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_818 = local_t2p_l274_814c01004e_18.get()
                                                                                    _stmt_stack[-1].append(value_818)
                                                                                    value_819 = _Cell(value_818)
                                                                                    _stmt_stack[-1].append(value_819)
                                                                                    value_820 = local_t2p_l279_6d31a1df08_50.get()
                                                                                    _stmt_stack[-1].append(value_820)
                                                                                    value_821 = _Cell(value_820)
                                                                                    _stmt_stack[-1].append(value_821)
                                                                                    value_822 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_821)
                                                                                    _stmt_stack[-1].append(value_822)
                                                                                    value_823 = _Cell(value_822)
                                                                                    _stmt_stack[-1].append(value_823)
                                                                                    value_824 = _roots.keep(_Vector([value_819, value_823], 2))
                                                                                    local_t2p_l326_c078a6d1d4_824 = _roots.bind(_Cell(value_824))
                                                                                value_826 = _roots.keep(local_t2p_l326_c078a6d1d4_824)
                                                                                value_827 = value_826
                                                                            value_828 = _Cell(value_827)
                                                                            _stmt_stack[-1].append(value_828)
                                                                            value_829 = _Cell("getElementKey")
                                                                            _stmt_stack[-1].append(value_829)
                                                                            value_830 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_830)
                                                                            value_831 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_815, value_817, value_828, value_829, value_830)
                                                                            _stmt_stack[-1].append(value_831)
                                                                            value_832 = _Cell(value_831)
                                                                            _stmt_stack[-1].append(value_832)
                                                                            value_833 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_811, value_832)
                                                                            _stmt_stack[-1].append(value_833)
                                                                            local_t2p_l327_e6eb69a503_833 = value_833
                                                                            _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_833)
                                                                        with _roots.heap.statement_context:
                                                                            value_835 = local_t2p_l276_55f02fefb6_23.get()
                                                                            _stmt_stack[-1].append(value_835)
                                                                            value_836 = _Cell(value_835)
                                                                            _stmt_stack[-1].append(value_836)
                                                                            value_837 = local_t2p_l327_e6eb69a503_833
                                                                            value_838 = _Cell(value_837)
                                                                            _stmt_stack[-1].append(value_838)
                                                                            value_839 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_836, value_838)
                                                                        value_840 = local_t2p_l327_e6eb69a503_833
                                                                        value_841 = value_840
                                                                    value_842 = _roots.keep(value_841)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_843 = local_t2p_l277_0aa4415d08_32.get()
                                                                        _stmt_stack[-1].append(value_843)
                                                                        value_844 = _Cell(value_843)
                                                                        _stmt_stack[-1].append(value_844)
                                                                        value_845 = _Cell("invokeCallback")
                                                                        _stmt_stack[-1].append(value_845)
                                                                        value_846 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_844, value_845)
                                                                        _stmt_stack[-1].append(value_846)
                                                                        local_t2p_l328_670452ffce_846 = value_846
                                                                        _roots.scopes[-1].append(local_t2p_l328_670452ffce_846)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_848 = local_t2p_l328_670452ffce_846
                                                                            value_849 = _Cell(value_848)
                                                                            _stmt_stack[-1].append(value_849)
                                                                            value_850 = local_t2p_l266_fee92970db_10.get()
                                                                            _stmt_stack[-1].append(value_850)
                                                                            value_851 = _Cell(value_850)
                                                                            _stmt_stack[-1].append(value_851)
                                                                            value_852 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_851)
                                                                            _stmt_stack[-1].append(value_852)
                                                                            value_853 = _Cell(value_852)
                                                                            _stmt_stack[-1].append(value_853)
                                                                            value_854 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_854)
                                                                            value_855 = _Cell(value_854)
                                                                            _stmt_stack[-1].append(value_855)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_856 = local_t2p_l274_814c01004e_18.get()
                                                                                    _stmt_stack[-1].append(value_856)
                                                                                    value_857 = _Cell(value_856)
                                                                                    _stmt_stack[-1].append(value_857)
                                                                                    value_858 = local_t2p_l272_de3e04135b_16.get()
                                                                                    _stmt_stack[-1].append(value_858)
                                                                                    value_859 = _Cell(value_858)
                                                                                    _stmt_stack[-1].append(value_859)
                                                                                    value_860 = local_t2p_l273_599ca134c8_17.get()
                                                                                    _stmt_stack[-1].append(value_860)
                                                                                    value_861 = _Cell(value_860)
                                                                                    _stmt_stack[-1].append(value_861)
                                                                                    value_862 = local_t2p_l276_55f02fefb6_23.get()
                                                                                    _stmt_stack[-1].append(value_862)
                                                                                    value_863 = _Cell(value_862)
                                                                                    _stmt_stack[-1].append(value_863)
                                                                                    value_864 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_863)
                                                                                    _stmt_stack[-1].append(value_864)
                                                                                    value_865 = _Cell(value_864)
                                                                                    _stmt_stack[-1].append(value_865)
                                                                                    value_866 = local_t2p_l275_13f950b6f8_19.get()
                                                                                    _stmt_stack[-1].append(value_866)
                                                                                    value_867 = _Cell(value_866)
                                                                                    _stmt_stack[-1].append(value_867)
                                                                                    value_868 = _roots.keep(_Vector([value_857, value_859, value_861, value_865, value_867], 5))
                                                                                    local_t2p_l329_66e44cccec_868 = _roots.bind(_Cell(value_868))
                                                                                value_870 = _roots.keep(local_t2p_l329_66e44cccec_868)
                                                                                value_871 = value_870
                                                                            value_872 = _Cell(value_871)
                                                                            _stmt_stack[-1].append(value_872)
                                                                            value_873 = _Cell("mapIntoArray")
                                                                            _stmt_stack[-1].append(value_873)
                                                                            value_874 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_874)
                                                                            value_875 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_853, value_855, value_872, value_873, value_874)
                                                                            _stmt_stack[-1].append(value_875)
                                                                            value_876 = _Cell(value_875)
                                                                            _stmt_stack[-1].append(value_876)
                                                                            value_877 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_849, value_876)
                                                                            _stmt_stack[-1].append(value_877)
                                                                            local_t2p_l330_a7a556d2e6_877 = value_877
                                                                            _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_877)
                                                                        with _roots.heap.statement_context:
                                                                            value_879 = local_t2p_l277_0aa4415d08_32.get()
                                                                            _stmt_stack[-1].append(value_879)
                                                                            value_880 = _Cell(value_879)
                                                                            _stmt_stack[-1].append(value_880)
                                                                            value_881 = local_t2p_l330_a7a556d2e6_877
                                                                            value_882 = _Cell(value_881)
                                                                            _stmt_stack[-1].append(value_882)
                                                                            value_883 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_880, value_882)
                                                                        value_884 = local_t2p_l330_a7a556d2e6_877
                                                                        value_885 = value_884
                                                                    value_886 = _roots.keep(value_885)
                                                                value_887 = _roots.keep(value_886)
                                                            value_888 = _roots.keep(value_887)
                                                value_795()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_889():
                                                    nonlocal local_t2p_l323_ed570822ba_752
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_890 = local_t2p_l279_6d31a1df08_50.get()
                                                                _stmt_stack[-1].append(value_890)
                                                                value_891 = _Cell(value_890)
                                                                _stmt_stack[-1].append(value_891)
                                                                value_892 = _Cell("i")
                                                                _stmt_stack[-1].append(value_892)
                                                                value_893 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_891, value_892)
                                                                _stmt_stack[-1].append(value_893)
                                                                value_894 = _Cell(value_893)
                                                                _stmt_stack[-1].append(value_894)
                                                                value_895 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_894)
                                                                _stmt_stack[-1].append(value_895)
                                                                local_t2p_l331_04a0b96ad3_895 = value_895
                                                                _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_895)
                                                            with _roots.heap.statement_context:
                                                                value_897 = local_t2p_l331_04a0b96ad3_895
                                                                value_898 = _Cell(value_897)
                                                                _stmt_stack[-1].append(value_898)
                                                                value_899 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_899)
                                                                value_900 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_898, value_899)
                                                                _stmt_stack[-1].append(value_900)
                                                                local_t2p_l332_2e8e5cea2c_900 = value_900
                                                                _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_900)
                                                            with _roots.heap.statement_context:
                                                                value_902 = local_t2p_l279_6d31a1df08_50.get()
                                                                _stmt_stack[-1].append(value_902)
                                                                value_903 = _Cell(value_902)
                                                                _stmt_stack[-1].append(value_903)
                                                                value_904 = local_t2p_l332_2e8e5cea2c_900
                                                                value_905 = _Cell(value_904)
                                                                _stmt_stack[-1].append(value_905)
                                                                value_906 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_903, value_905)
                                                            value_907 = local_t2p_l331_04a0b96ad3_895
                                                            value_908 = value_907
                                                value_889()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                            else:
                                pass
                    else:
                        pass
                with _roots.heap.statement_context:
                    value_909 = local_t2p_l323_ed570822ba_752
                    if value_909:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_910():
                                            nonlocal local_t2p_l323_ed570822ba_752
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_911 = local_t2p_l259_a965fa378c_3.get()
                                                    _stmt_stack[-1].append(value_911)
                                                    value_912 = _Cell(value_911)
                                                    _stmt_stack[-1].append(value_912)
                                                    value_913 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_912)
                                                    _stmt_stack[-1].append(value_913)
                                                    value_914 = _Cell(value_913)
                                                    _stmt_stack[-1].append(value_914)
                                                    value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_915)
                                                    value_916 = _Cell(value_915)
                                                    _stmt_stack[-1].append(value_916)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_917 = local_t2p_l271_bf8de92c10_15.get()
                                                            value_918 = _Cell(value_917)
                                                            value_919 = _Vector([value_918], 1)
                                                            local_t2p_l333_c4a0bbdee7_919 = _roots.bind(_Cell(value_919))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_921 = _roots.keep(local_t2p_l333_c4a0bbdee7_919)
                                                        value_922 = value_921
                                                    value_923 = _Cell(value_922)
                                                    _stmt_stack[-1].append(value_923)
                                                    value_924 = _Cell("getIteratorFn")
                                                    _stmt_stack[-1].append(value_924)
                                                    value_925 = _Cell(True)
                                                    _stmt_stack[-1].append(value_925)
                                                    value_926 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_914, value_916, value_923, value_924, value_925)
                                                    _stmt_stack[-1].append(value_926)
                                                    local_t2p_l334_b526001ead_926 = value_926
                                                    _roots.scopes[-1].append(local_t2p_l334_b526001ead_926)
                                                _stmt_stack.append([])
                                                try:
                                                    value_928 = local_t2p_l279_6d31a1df08_50.get()
                                                    _stmt_stack[-1].append(value_928)
                                                    value_929 = _Cell(value_928)
                                                    _stmt_stack[-1].append(value_929)
                                                    value_930 = local_t2p_l334_b526001ead_926
                                                    value_931 = _Cell(value_930)
                                                    _stmt_stack[-1].append(value_931)
                                                    value_932 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_929, value_931)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_933 = local_t2p_l334_b526001ead_926
                                                value_934 = value_933
                                            return value_934
                                        value_935 = _roots.keep(value_910())
                                        value_936 = value_935
                                value_937 = "function"
                                value_938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_937,))
                                _stmt_stack[-1].append(value_938)
                                value_939 = _Cell(value_938)
                                _stmt_stack[-1].append(value_939)
                                value_940 = local_t2p_l279_6d31a1df08_50.get()
                                _stmt_stack[-1].append(value_940)
                                value_941 = _Cell(value_940)
                                _stmt_stack[-1].append(value_941)
                                value_942 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_941)
                                _stmt_stack[-1].append(value_942)
                                value_943 = _Cell(value_942)
                                _stmt_stack[-1].append(value_943)
                                value_944 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_943)
                                value_945 = value_944
                                value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_945,))
                                _stmt_stack[-1].append(value_946)
                                value_947 = _Cell(value_946)
                                _stmt_stack[-1].append(value_947)
                                value_948 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_939, value_947)
                                value_949 = value_948
                                value_950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_949,))
                                _stmt_stack[-1].append(value_950)
                                value_951 = value_950
                            value_952 = _Cell(value_951)
                            _stmt_stack[-1].append(value_952)
                            value_953 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_952)
                            if value_953:
                                try:
                                    local_t2p_l323_ed570822ba_752 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.statement_context:
                                        def value_954():
                                            nonlocal local_t2p_l323_ed570822ba_752
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_955 = local_t2p_l279_6d31a1df08_50.get()
                                                                        _stmt_stack[-1].append(value_955)
                                                                        value_956 = _Cell(value_955)
                                                                        _stmt_stack[-1].append(value_956)
                                                                        value_957 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_956)
                                                                        _stmt_stack[-1].append(value_957)
                                                                        local_t2p_l335_a902c26e78_957 = value_957
                                                                        _roots.scopes[-1].append(local_t2p_l335_a902c26e78_957)
                                                                    with _roots.heap.statement_context:
                                                                        value_959 = local_t2p_l335_a902c26e78_957
                                                                        value_960 = _Cell(value_959)
                                                                        _stmt_stack[-1].append(value_960)
                                                                        value_961 = "call"
                                                                        value_962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_961,))
                                                                        _stmt_stack[-1].append(value_962)
                                                                        value_963 = _Cell(value_962)
                                                                        _stmt_stack[-1].append(value_963)
                                                                        value_964 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_960, value_963)
                                                                        _stmt_stack[-1].append(value_964)
                                                                        local_t2p_l336_38fbb941ca_964 = value_964
                                                                        _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_964)
                                                                    with _roots.heap.statement_context:
                                                                        value_966 = local_t2p_l335_a902c26e78_957
                                                                        value_967 = _Cell(value_966)
                                                                        _stmt_stack[-1].append(value_967)
                                                                        value_968 = local_t2p_l336_38fbb941ca_964
                                                                        value_969 = _Cell(value_968)
                                                                        _stmt_stack[-1].append(value_969)
                                                                        value_970 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_967, value_969)
                                                                        _stmt_stack[-1].append(value_970)
                                                                        local_t2p_l337_e2a8cb9c5b_970 = value_970
                                                                        _roots.scopes[-1].append(local_t2p_l337_e2a8cb9c5b_970)
                                                                    value_972 = local_t2p_l337_e2a8cb9c5b_970
                                                                    value_973 = _Cell(value_972)
                                                                    _stmt_stack[-1].append(value_973)
                                                                    value_974 = local_t2p_l335_a902c26e78_957
                                                                    value_975 = _Cell(value_974)
                                                                    _stmt_stack[-1].append(value_975)
                                                                    value_976 = local_t2p_l336_38fbb941ca_964
                                                                    value_977 = _Cell(value_976)
                                                                    _stmt_stack[-1].append(value_977)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_978 = local_t2p_l271_bf8de92c10_15.get()
                                                                            value_979 = _Cell(value_978)
                                                                            value_980 = _Vector([value_979], 1)
                                                                            local_t2p_l338_73e917c1d2_980 = _roots.bind(_Cell(value_980))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_982 = _roots.keep(local_t2p_l338_73e917c1d2_980)
                                                                        value_983 = value_982
                                                                    value_984 = _Cell(value_983)
                                                                    _stmt_stack[-1].append(value_984)
                                                                    value_985 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_973, value_975, value_977, value_984)
                                                                    _stmt_stack[-1].append(value_985)
                                                                    value_986 = value_985
                                                                local_t2p_l339_697156627f_986 = value_986
                                                                _roots.scopes[-1].append(local_t2p_l339_697156627f_986)
                                                            try:
                                                                value_988 = local_t2p_l339_697156627f_986
                                                                local_t2p_l271_bf8de92c10_15.value = value_988
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_989 = local_t2p_l339_697156627f_986
                                                            value_990 = value_989
                                                        value_991 = _roots.keep(value_990)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_992 = 0.0
                                                            value_993 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_992,))
                                                            local_t2p_l340_8671252379_993 = value_993
                                                            _roots.scopes[-1].append(local_t2p_l340_8671252379_993)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_995 = local_t2p_l279_6d31a1df08_50.get()
                                                            _stmt_stack[-1].append(value_995)
                                                            value_996 = _Cell(value_995)
                                                            _stmt_stack[-1].append(value_996)
                                                            value_997 = local_t2p_l340_8671252379_993
                                                            value_998 = _Cell(value_997)
                                                            _stmt_stack[-1].append(value_998)
                                                            value_999 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_996, value_998)
                                                        value_1000 = local_t2p_l340_8671252379_993
                                                        value_1001 = value_1000
                                                    value_1002 = _roots.keep(value_1001)
                                                value_1003 = _roots.keep(value_1002)
                                            return value_1003
                                        value_1004 = _roots.keep(value_954())
                                    with _roots.heap.statement_context:
                                        while True:
                                            with _roots.heap.statement_context:
                                                def value_1005():
                                                    nonlocal local_t2p_l323_ed570822ba_752
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1006 = local_t2p_l271_bf8de92c10_15.get()
                                                                        local_t2p_l341_e05c5baa67_1006 = value_1006
                                                                        _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_1006)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_1008 = local_t2p_l341_e05c5baa67_1006
                                                                        value_1009 = _Cell(value_1008)
                                                                        _stmt_stack[-1].append(value_1009)
                                                                        value_1010 = "next"
                                                                        value_1011 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1010,))
                                                                        _stmt_stack[-1].append(value_1011)
                                                                        value_1012 = _Cell(value_1011)
                                                                        _stmt_stack[-1].append(value_1012)
                                                                        value_1013 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1009, value_1012)
                                                                        _stmt_stack[-1].append(value_1013)
                                                                        local_t2p_l342_b343c6b969_1013 = value_1013
                                                                        _roots.scopes[-1].append(local_t2p_l342_b343c6b969_1013)
                                                                    with _roots.heap.statement_context:
                                                                        value_1015 = local_t2p_l341_e05c5baa67_1006
                                                                        value_1016 = _Cell(value_1015)
                                                                        _stmt_stack[-1].append(value_1016)
                                                                        value_1017 = local_t2p_l342_b343c6b969_1013
                                                                        value_1018 = _Cell(value_1017)
                                                                        _stmt_stack[-1].append(value_1018)
                                                                        value_1019 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1016, value_1018)
                                                                        _stmt_stack[-1].append(value_1019)
                                                                        local_t2p_l343_a5205c3b57_1019 = value_1019
                                                                        _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_1019)
                                                                    value_1021 = local_t2p_l343_a5205c3b57_1019
                                                                    value_1022 = _Cell(value_1021)
                                                                    _stmt_stack[-1].append(value_1022)
                                                                    value_1023 = local_t2p_l341_e05c5baa67_1006
                                                                    value_1024 = _Cell(value_1023)
                                                                    _stmt_stack[-1].append(value_1024)
                                                                    value_1025 = local_t2p_l342_b343c6b969_1013
                                                                    value_1026 = _Cell(value_1025)
                                                                    _stmt_stack[-1].append(value_1026)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_1027 = _Vector([], 0)
                                                                            local_t2p_l344_14dfc5db96_1027 = _roots.bind(_Cell(value_1027))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1029 = _roots.keep(local_t2p_l344_14dfc5db96_1027)
                                                                        value_1030 = value_1029
                                                                    value_1031 = _Cell(value_1030)
                                                                    _stmt_stack[-1].append(value_1031)
                                                                    value_1032 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1022, value_1024, value_1026, value_1031)
                                                                    _stmt_stack[-1].append(value_1032)
                                                                    value_1033 = value_1032
                                                                local_t2p_l345_3f7dd99a61_1033 = value_1033
                                                                _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_1033)
                                                            try:
                                                                value_1035 = local_t2p_l345_3f7dd99a61_1033
                                                                local_t2p_l274_814c01004e_18.value = value_1035
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1036 = local_t2p_l345_3f7dd99a61_1033
                                                            value_1037 = value_1036
                                                        value_1038 = _roots.keep(value_1037)
                                                    return value_1038
                                                value_1039 = _roots.keep(value_1005())
                                                value_1040 = _Cell(value_1039)
                                                _stmt_stack[-1].append(value_1040)
                                                value_1041 = _Cell("done")
                                                _stmt_stack[-1].append(value_1041)
                                                value_1042 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1040, value_1041)
                                                _stmt_stack[-1].append(value_1042)
                                                value_1043 = _Cell(value_1042)
                                                _stmt_stack[-1].append(value_1043)
                                                value_1044 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1043)
                                                value_1045 = not (value_1044)
                                                value_1046 = value_1045
                                                value_1047 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1046,))
                                                _stmt_stack[-1].append(value_1047)
                                                value_1048 = _Cell(value_1047)
                                                _stmt_stack[-1].append(value_1048)
                                                value_1049 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1048)
                                                value_1050 = value_1049
                                            if not value_1050:
                                                break
                                            try:
                                                def value_1051():
                                                    nonlocal local_t2p_l323_ed570822ba_752
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1052 = local_t2p_l274_814c01004e_18.get()
                                                                            _stmt_stack[-1].append(value_1052)
                                                                            value_1053 = _Cell(value_1052)
                                                                            _stmt_stack[-1].append(value_1053)
                                                                            value_1054 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_1054)
                                                                            value_1055 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1053, value_1054)
                                                                            _stmt_stack[-1].append(value_1055)
                                                                            local_t2p_l346_6915abd1f2_1055 = value_1055
                                                                            _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_1055)
                                                                        try:
                                                                            value_1057 = local_t2p_l346_6915abd1f2_1055
                                                                            local_t2p_l274_814c01004e_18.value = value_1057
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1058 = local_t2p_l346_6915abd1f2_1055
                                                                        value_1059 = value_1058
                                                                    value_1060 = _roots.keep(value_1059)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1061 = local_t2p_l278_ed361bf816_41.get()
                                                                            _stmt_stack[-1].append(value_1061)
                                                                            value_1062 = _Cell(value_1061)
                                                                            _stmt_stack[-1].append(value_1062)
                                                                            value_1063 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1062)
                                                                            _stmt_stack[-1].append(value_1063)
                                                                            value_1064 = _Cell(value_1063)
                                                                            _stmt_stack[-1].append(value_1064)
                                                                            value_1065 = local_t2p_l264_f5e4a8caf5_8.get()
                                                                            _stmt_stack[-1].append(value_1065)
                                                                            value_1066 = _Cell(value_1065)
                                                                            _stmt_stack[-1].append(value_1066)
                                                                            value_1067 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1066)
                                                                            _stmt_stack[-1].append(value_1067)
                                                                            value_1068 = _Cell(value_1067)
                                                                            _stmt_stack[-1].append(value_1068)
                                                                            value_1069 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_1069)
                                                                            value_1070 = _Cell(value_1069)
                                                                            _stmt_stack[-1].append(value_1070)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1071 = local_t2p_l274_814c01004e_18.get()
                                                                                    _stmt_stack[-1].append(value_1071)
                                                                                    value_1072 = _Cell(value_1071)
                                                                                    _stmt_stack[-1].append(value_1072)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_1073 = local_t2p_l279_6d31a1df08_50.get()
                                                                                            _stmt_stack[-1].append(value_1073)
                                                                                            value_1074 = _Cell(value_1073)
                                                                                            _stmt_stack[-1].append(value_1074)
                                                                                            value_1075 = _Cell("i")
                                                                                            _stmt_stack[-1].append(value_1075)
                                                                                            value_1076 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1074, value_1075)
                                                                                            _stmt_stack[-1].append(value_1076)
                                                                                            value_1077 = _Cell(value_1076)
                                                                                            _stmt_stack[-1].append(value_1077)
                                                                                            value_1078 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1077)
                                                                                            _stmt_stack[-1].append(value_1078)
                                                                                            local_t2p_l347_8684e3be51_1078 = value_1078
                                                                                            _roots.scopes[-1].append(local_t2p_l347_8684e3be51_1078)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_1080 = local_t2p_l347_8684e3be51_1078
                                                                                            value_1081 = _Cell(value_1080)
                                                                                            _stmt_stack[-1].append(value_1081)
                                                                                            value_1082 = _Cell(1.0)
                                                                                            _stmt_stack[-1].append(value_1082)
                                                                                            value_1083 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1081, value_1082)
                                                                                            _stmt_stack[-1].append(value_1083)
                                                                                            local_t2p_l348_5ae7dcd2e8_1083 = value_1083
                                                                                            _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_1083)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_1085 = local_t2p_l279_6d31a1df08_50.get()
                                                                                            _stmt_stack[-1].append(value_1085)
                                                                                            value_1086 = _Cell(value_1085)
                                                                                            _stmt_stack[-1].append(value_1086)
                                                                                            value_1087 = local_t2p_l348_5ae7dcd2e8_1083
                                                                                            value_1088 = _Cell(value_1087)
                                                                                            _stmt_stack[-1].append(value_1088)
                                                                                            value_1089 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1086, value_1088)
                                                                                        value_1090 = local_t2p_l347_8684e3be51_1078
                                                                                        value_1091 = value_1090
                                                                                    value_1092 = _Cell(value_1091)
                                                                                    _stmt_stack[-1].append(value_1092)
                                                                                    value_1093 = _roots.keep(_Vector([value_1072, value_1092], 2))
                                                                                    local_t2p_l349_5e2d6d5316_1093 = _roots.bind(_Cell(value_1093))
                                                                                value_1095 = _roots.keep(local_t2p_l349_5e2d6d5316_1093)
                                                                                value_1096 = value_1095
                                                                            value_1097 = _Cell(value_1096)
                                                                            _stmt_stack[-1].append(value_1097)
                                                                            value_1098 = _Cell("getElementKey")
                                                                            _stmt_stack[-1].append(value_1098)
                                                                            value_1099 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1099)
                                                                            value_1100 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1068, value_1070, value_1097, value_1098, value_1099)
                                                                            _stmt_stack[-1].append(value_1100)
                                                                            value_1101 = _Cell(value_1100)
                                                                            _stmt_stack[-1].append(value_1101)
                                                                            value_1102 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1064, value_1101)
                                                                            _stmt_stack[-1].append(value_1102)
                                                                            local_t2p_l350_8dda48208b_1102 = value_1102
                                                                            _roots.scopes[-1].append(local_t2p_l350_8dda48208b_1102)
                                                                        with _roots.heap.statement_context:
                                                                            value_1104 = local_t2p_l276_55f02fefb6_23.get()
                                                                            _stmt_stack[-1].append(value_1104)
                                                                            value_1105 = _Cell(value_1104)
                                                                            _stmt_stack[-1].append(value_1105)
                                                                            value_1106 = local_t2p_l350_8dda48208b_1102
                                                                            value_1107 = _Cell(value_1106)
                                                                            _stmt_stack[-1].append(value_1107)
                                                                            value_1108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1105, value_1107)
                                                                        value_1109 = local_t2p_l350_8dda48208b_1102
                                                                        value_1110 = value_1109
                                                                    value_1111 = _roots.keep(value_1110)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1112 = local_t2p_l277_0aa4415d08_32.get()
                                                                        _stmt_stack[-1].append(value_1112)
                                                                        value_1113 = _Cell(value_1112)
                                                                        _stmt_stack[-1].append(value_1113)
                                                                        value_1114 = _Cell("invokeCallback")
                                                                        _stmt_stack[-1].append(value_1114)
                                                                        value_1115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1113, value_1114)
                                                                        _stmt_stack[-1].append(value_1115)
                                                                        local_t2p_l351_b2d5fd1391_1115 = value_1115
                                                                        _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_1115)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1117 = local_t2p_l351_b2d5fd1391_1115
                                                                            value_1118 = _Cell(value_1117)
                                                                            _stmt_stack[-1].append(value_1118)
                                                                            value_1119 = local_t2p_l266_fee92970db_10.get()
                                                                            _stmt_stack[-1].append(value_1119)
                                                                            value_1120 = _Cell(value_1119)
                                                                            _stmt_stack[-1].append(value_1120)
                                                                            value_1121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1120)
                                                                            _stmt_stack[-1].append(value_1121)
                                                                            value_1122 = _Cell(value_1121)
                                                                            _stmt_stack[-1].append(value_1122)
                                                                            value_1123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_1123)
                                                                            value_1124 = _Cell(value_1123)
                                                                            _stmt_stack[-1].append(value_1124)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1125 = local_t2p_l274_814c01004e_18.get()
                                                                                    _stmt_stack[-1].append(value_1125)
                                                                                    value_1126 = _Cell(value_1125)
                                                                                    _stmt_stack[-1].append(value_1126)
                                                                                    value_1127 = local_t2p_l272_de3e04135b_16.get()
                                                                                    _stmt_stack[-1].append(value_1127)
                                                                                    value_1128 = _Cell(value_1127)
                                                                                    _stmt_stack[-1].append(value_1128)
                                                                                    value_1129 = local_t2p_l273_599ca134c8_17.get()
                                                                                    _stmt_stack[-1].append(value_1129)
                                                                                    value_1130 = _Cell(value_1129)
                                                                                    _stmt_stack[-1].append(value_1130)
                                                                                    value_1131 = local_t2p_l276_55f02fefb6_23.get()
                                                                                    _stmt_stack[-1].append(value_1131)
                                                                                    value_1132 = _Cell(value_1131)
                                                                                    _stmt_stack[-1].append(value_1132)
                                                                                    value_1133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1132)
                                                                                    _stmt_stack[-1].append(value_1133)
                                                                                    value_1134 = _Cell(value_1133)
                                                                                    _stmt_stack[-1].append(value_1134)
                                                                                    value_1135 = local_t2p_l275_13f950b6f8_19.get()
                                                                                    _stmt_stack[-1].append(value_1135)
                                                                                    value_1136 = _Cell(value_1135)
                                                                                    _stmt_stack[-1].append(value_1136)
                                                                                    value_1137 = _roots.keep(_Vector([value_1126, value_1128, value_1130, value_1134, value_1136], 5))
                                                                                    local_t2p_l352_a99d0414e6_1137 = _roots.bind(_Cell(value_1137))
                                                                                value_1139 = _roots.keep(local_t2p_l352_a99d0414e6_1137)
                                                                                value_1140 = value_1139
                                                                            value_1141 = _Cell(value_1140)
                                                                            _stmt_stack[-1].append(value_1141)
                                                                            value_1142 = _Cell("mapIntoArray")
                                                                            _stmt_stack[-1].append(value_1142)
                                                                            value_1143 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1143)
                                                                            value_1144 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1122, value_1124, value_1141, value_1142, value_1143)
                                                                            _stmt_stack[-1].append(value_1144)
                                                                            value_1145 = _Cell(value_1144)
                                                                            _stmt_stack[-1].append(value_1145)
                                                                            value_1146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1118, value_1145)
                                                                            _stmt_stack[-1].append(value_1146)
                                                                            local_t2p_l353_e7ab0aad91_1146 = value_1146
                                                                            _roots.scopes[-1].append(local_t2p_l353_e7ab0aad91_1146)
                                                                        with _roots.heap.statement_context:
                                                                            value_1148 = local_t2p_l277_0aa4415d08_32.get()
                                                                            _stmt_stack[-1].append(value_1148)
                                                                            value_1149 = _Cell(value_1148)
                                                                            _stmt_stack[-1].append(value_1149)
                                                                            value_1150 = local_t2p_l353_e7ab0aad91_1146
                                                                            value_1151 = _Cell(value_1150)
                                                                            _stmt_stack[-1].append(value_1151)
                                                                            value_1152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1149, value_1151)
                                                                        value_1153 = local_t2p_l353_e7ab0aad91_1146
                                                                        value_1154 = value_1153
                                                                    value_1155 = _roots.keep(value_1154)
                                                                value_1156 = _roots.keep(value_1155)
                                                            value_1157 = _roots.keep(value_1156)
                                                value_1051()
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
                            else:
                                pass
                    else:
                        pass
                with _roots.heap.statement_context:
                    value_1158 = local_t2p_l323_ed570822ba_752
                    if value_1158:
                        with _roots.heap.statement_context:
                            value_1159 = "object"
                            value_1160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1159,))
                            _stmt_stack[-1].append(value_1160)
                            value_1161 = _Cell(value_1160)
                            _stmt_stack[-1].append(value_1161)
                            value_1162 = local_t2p_l276_55f02fefb6_23.get()
                            _stmt_stack[-1].append(value_1162)
                            value_1163 = _Cell(value_1162)
                            _stmt_stack[-1].append(value_1163)
                            value_1164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1163)
                            _stmt_stack[-1].append(value_1164)
                            value_1165 = _Cell(value_1164)
                            _stmt_stack[-1].append(value_1165)
                            value_1166 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1161, value_1165)
                            value_1167 = value_1166
                            value_1168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1167,))
                            _stmt_stack[-1].append(value_1168)
                            value_1169 = _Cell(value_1168)
                            _stmt_stack[-1].append(value_1169)
                            value_1170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1169)
                            if value_1170:
                                try:
                                    local_t2p_l323_ed570822ba_752 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_1171 = "function"
                                    value_1172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1171,))
                                    _stmt_stack[-1].append(value_1172)
                                    value_1173 = _Cell(value_1172)
                                    _stmt_stack[-1].append(value_1173)
                                    value_1174 = local_t2p_l271_bf8de92c10_15.get()
                                    _stmt_stack[-1].append(value_1174)
                                    value_1175 = _Cell(value_1174)
                                    _stmt_stack[-1].append(value_1175)
                                    value_1176 = _Cell("then")
                                    _stmt_stack[-1].append(value_1176)
                                    value_1177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1175, value_1176)
                                    _stmt_stack[-1].append(value_1177)
                                    value_1178 = _Cell(value_1177)
                                    _stmt_stack[-1].append(value_1178)
                                    value_1179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_1178)
                                    value_1180 = value_1179
                                    value_1181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1180,))
                                    _stmt_stack[-1].append(value_1181)
                                    value_1182 = _Cell(value_1181)
                                    _stmt_stack[-1].append(value_1182)
                                    value_1183 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1173, value_1182)
                                    value_1184 = value_1183
                                    value_1185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1184,))
                                    _stmt_stack[-1].append(value_1185)
                                    value_1186 = _Cell(value_1185)
                                    _stmt_stack[-1].append(value_1186)
                                    value_1187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1186)
                                    if value_1187:
                                        def value_1188():
                                            nonlocal local_t2p_l323_ed570822ba_752
                                            with _roots.heap.statement_context:
                                                value_1189 = local_t2p_l266_fee92970db_10.get()
                                                _stmt_stack[-1].append(value_1189)
                                                value_1190 = _Cell(value_1189)
                                                _stmt_stack[-1].append(value_1190)
                                                value_1191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1190)
                                                _stmt_stack[-1].append(value_1191)
                                                value_1192 = _Cell(value_1191)
                                                _stmt_stack[-1].append(value_1192)
                                                value_1193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1193)
                                                value_1194 = _Cell(value_1193)
                                                _stmt_stack[-1].append(value_1194)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1195 = local_t2p_l265_b22032509d_9.get()
                                                        _stmt_stack[-1].append(value_1195)
                                                        value_1196 = _Cell(value_1195)
                                                        _stmt_stack[-1].append(value_1196)
                                                        value_1197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1196)
                                                        _stmt_stack[-1].append(value_1197)
                                                        value_1198 = _Cell(value_1197)
                                                        _stmt_stack[-1].append(value_1198)
                                                        value_1199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1199)
                                                        value_1200 = _Cell(value_1199)
                                                        _stmt_stack[-1].append(value_1200)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1201 = local_t2p_l271_bf8de92c10_15.get()
                                                                value_1202 = _Cell(value_1201)
                                                                value_1203 = _Vector([value_1202], 1)
                                                                local_t2p_l354_3cc7795cc5_1203 = _roots.bind(_Cell(value_1203))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1205 = _roots.keep(local_t2p_l354_3cc7795cc5_1203)
                                                            value_1206 = value_1205
                                                        value_1207 = _Cell(value_1206)
                                                        _stmt_stack[-1].append(value_1207)
                                                        value_1208 = _Cell("resolveThenable")
                                                        _stmt_stack[-1].append(value_1208)
                                                        value_1209 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1209)
                                                        value_1210 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1198, value_1200, value_1207, value_1208, value_1209)
                                                        _stmt_stack[-1].append(value_1210)
                                                        value_1211 = _Cell(value_1210)
                                                        _stmt_stack[-1].append(value_1211)
                                                        value_1212 = local_t2p_l272_de3e04135b_16.get()
                                                        _stmt_stack[-1].append(value_1212)
                                                        value_1213 = _Cell(value_1212)
                                                        _stmt_stack[-1].append(value_1213)
                                                        value_1214 = local_t2p_l273_599ca134c8_17.get()
                                                        _stmt_stack[-1].append(value_1214)
                                                        value_1215 = _Cell(value_1214)
                                                        _stmt_stack[-1].append(value_1215)
                                                        value_1216 = local_t2p_l274_814c01004e_18.get()
                                                        _stmt_stack[-1].append(value_1216)
                                                        value_1217 = _Cell(value_1216)
                                                        _stmt_stack[-1].append(value_1217)
                                                        value_1218 = local_t2p_l275_13f950b6f8_19.get()
                                                        _stmt_stack[-1].append(value_1218)
                                                        value_1219 = _Cell(value_1218)
                                                        _stmt_stack[-1].append(value_1219)
                                                        value_1220 = _roots.keep(_Vector([value_1211, value_1213, value_1215, value_1217, value_1219], 5))
                                                        local_t2p_l355_f589554cb5_1220 = _roots.bind(_Cell(value_1220))
                                                    value_1222 = _roots.keep(local_t2p_l355_f589554cb5_1220)
                                                    value_1223 = value_1222
                                                value_1224 = _Cell(value_1223)
                                                _stmt_stack[-1].append(value_1224)
                                                value_1225 = _Cell("mapIntoArray")
                                                _stmt_stack[-1].append(value_1225)
                                                value_1226 = _Cell(True)
                                                _stmt_stack[-1].append(value_1226)
                                                value_1227 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1192, value_1194, value_1224, value_1225, value_1226)
                                                _stmt_stack[-1].append(value_1227)
                                                raise _Return(value_1227)
                                        value_1188()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_1228():
                                            nonlocal local_t2p_l323_ed570822ba_752
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_1229 = _Cell("String")
                                                    _stmt_stack[-1].append(value_1229)
                                                    value_1230 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1230)
                                                    value_1231 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1229, value_1230)
                                                    _stmt_stack[-1].append(value_1231)
                                                    value_1232 = _Cell(value_1231)
                                                    _stmt_stack[-1].append(value_1232)
                                                    value_1233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_1233)
                                                    value_1234 = _Cell(value_1233)
                                                    _stmt_stack[-1].append(value_1234)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_1235 = local_t2p_l271_bf8de92c10_15.get()
                                                            value_1236 = _Cell(value_1235)
                                                            value_1237 = _Vector([value_1236], 1)
                                                            local_t2p_l356_bd67c8ae33_1237 = _roots.bind(_Cell(value_1237))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_1239 = _roots.keep(local_t2p_l356_bd67c8ae33_1237)
                                                        value_1240 = value_1239
                                                    value_1241 = _Cell(value_1240)
                                                    _stmt_stack[-1].append(value_1241)
                                                    value_1242 = _Cell("String")
                                                    _stmt_stack[-1].append(value_1242)
                                                    value_1243 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1243)
                                                    value_1244 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1232, value_1234, value_1241, value_1242, value_1243)
                                                    _stmt_stack[-1].append(value_1244)
                                                    local_t2p_l357_942e417ea2_1244 = value_1244
                                                    _roots.scopes[-1].append(local_t2p_l357_942e417ea2_1244)
                                                try:
                                                    value_1246 = local_t2p_l357_942e417ea2_1244
                                                    local_t2p_l272_de3e04135b_16.value = value_1246
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1247 = local_t2p_l357_942e417ea2_1244
                                                value_1248 = value_1247
                                            return value_1248
                                        value_1249 = _roots.keep(value_1228())
                                        value_1250 = value_1249
                                with _roots.heap.statement_context:
                                    value_1251 = _Cell("Error")
                                    _stmt_stack[-1].append(value_1251)
                                    value_1252 = _Cell(True)
                                    _stmt_stack[-1].append(value_1252)
                                    value_1253 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1251, value_1252)
                                    _stmt_stack[-1].append(value_1253)
                                    value_1254 = _Cell(value_1253)
                                    _stmt_stack[-1].append(value_1254)
                                    value_1255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_1255)
                                    value_1256 = _Cell(value_1255)
                                    _stmt_stack[-1].append(value_1256)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1257 = "Objects are not valid as a React child (found: "
                                            value_1258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1257,))
                                            _stmt_stack[-1].append(value_1258)
                                            value_1259 = _Cell(value_1258)
                                            _stmt_stack[-1].append(value_1259)
                                            value_1260 = "[object Object]"
                                            value_1261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1260,))
                                            _stmt_stack[-1].append(value_1261)
                                            value_1262 = _Cell(value_1261)
                                            _stmt_stack[-1].append(value_1262)
                                            value_1263 = local_t2p_l272_de3e04135b_16.get()
                                            _stmt_stack[-1].append(value_1263)
                                            value_1264 = _Cell(value_1263)
                                            _stmt_stack[-1].append(value_1264)
                                            value_1265 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1262, value_1264)
                                            value_1266 = value_1265
                                            value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1266,))
                                            _stmt_stack[-1].append(value_1267)
                                            value_1268 = _Cell(value_1267)
                                            _stmt_stack[-1].append(value_1268)
                                            value_1269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1268)
                                            if value_1269:
                                                value_1271 = "object with keys {"
                                                value_1272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1271,))
                                                _stmt_stack[-1].append(value_1272)
                                                value_1273 = _Cell(value_1272)
                                                _stmt_stack[-1].append(value_1273)
                                                def value_1274():
                                                    nonlocal local_t2p_l323_ed570822ba_752
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1275 = _Cell("Object")
                                                                    _stmt_stack[-1].append(value_1275)
                                                                    value_1276 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1276)
                                                                    value_1277 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1275, value_1276)
                                                                    _stmt_stack[-1].append(value_1277)
                                                                    local_t2p_l358_0a0b7adb78_1277 = value_1277
                                                                    _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_1277)
                                                                with _roots.heap.statement_context:
                                                                    value_1279 = local_t2p_l358_0a0b7adb78_1277
                                                                    value_1280 = _Cell(value_1279)
                                                                    _stmt_stack[-1].append(value_1280)
                                                                    value_1281 = "keys"
                                                                    value_1282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1281,))
                                                                    _stmt_stack[-1].append(value_1282)
                                                                    value_1283 = _Cell(value_1282)
                                                                    _stmt_stack[-1].append(value_1283)
                                                                    value_1284 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1280, value_1283)
                                                                    _stmt_stack[-1].append(value_1284)
                                                                    local_t2p_l359_4d42653e51_1284 = value_1284
                                                                    _roots.scopes[-1].append(local_t2p_l359_4d42653e51_1284)
                                                                with _roots.heap.statement_context:
                                                                    value_1286 = local_t2p_l358_0a0b7adb78_1277
                                                                    value_1287 = _Cell(value_1286)
                                                                    _stmt_stack[-1].append(value_1287)
                                                                    value_1288 = local_t2p_l359_4d42653e51_1284
                                                                    value_1289 = _Cell(value_1288)
                                                                    _stmt_stack[-1].append(value_1289)
                                                                    value_1290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1287, value_1289)
                                                                    _stmt_stack[-1].append(value_1290)
                                                                    local_t2p_l360_0fb3d2e78f_1290 = value_1290
                                                                    _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_1290)
                                                                value_1292 = local_t2p_l360_0fb3d2e78f_1290
                                                                value_1293 = _Cell(value_1292)
                                                                _stmt_stack[-1].append(value_1293)
                                                                value_1294 = local_t2p_l358_0a0b7adb78_1277
                                                                value_1295 = _Cell(value_1294)
                                                                _stmt_stack[-1].append(value_1295)
                                                                value_1296 = local_t2p_l359_4d42653e51_1284
                                                                value_1297 = _Cell(value_1296)
                                                                _stmt_stack[-1].append(value_1297)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1298 = local_t2p_l271_bf8de92c10_15.get()
                                                                        value_1299 = _Cell(value_1298)
                                                                        value_1300 = _Vector([value_1299], 1)
                                                                        local_t2p_l361_5f6d7b4964_1300 = _roots.bind(_Cell(value_1300))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1302 = _roots.keep(local_t2p_l361_5f6d7b4964_1300)
                                                                    value_1303 = value_1302
                                                                value_1304 = _Cell(value_1303)
                                                                _stmt_stack[-1].append(value_1304)
                                                                value_1305 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1293, value_1295, value_1297, value_1304)
                                                                _stmt_stack[-1].append(value_1305)
                                                                value_1306 = value_1305
                                                            local_t2p_l362_879b73cb89_1306 = value_1306
                                                            _roots.scopes[-1].append(local_t2p_l362_879b73cb89_1306)
                                                        with _roots.heap.statement_context:
                                                            value_1308 = local_t2p_l362_879b73cb89_1306
                                                            value_1309 = _Cell(value_1308)
                                                            _stmt_stack[-1].append(value_1309)
                                                            value_1310 = "join"
                                                            value_1311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1310,))
                                                            _stmt_stack[-1].append(value_1311)
                                                            value_1312 = _Cell(value_1311)
                                                            _stmt_stack[-1].append(value_1312)
                                                            value_1313 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1309, value_1312)
                                                            _stmt_stack[-1].append(value_1313)
                                                            local_t2p_l363_609a962c3d_1313 = value_1313
                                                            _roots.scopes[-1].append(local_t2p_l363_609a962c3d_1313)
                                                        with _roots.heap.statement_context:
                                                            value_1315 = local_t2p_l362_879b73cb89_1306
                                                            value_1316 = _Cell(value_1315)
                                                            _stmt_stack[-1].append(value_1316)
                                                            value_1317 = local_t2p_l363_609a962c3d_1313
                                                            value_1318 = _Cell(value_1317)
                                                            _stmt_stack[-1].append(value_1318)
                                                            value_1319 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1316, value_1318)
                                                            _stmt_stack[-1].append(value_1319)
                                                            local_t2p_l364_986e6144f4_1319 = value_1319
                                                            _roots.scopes[-1].append(local_t2p_l364_986e6144f4_1319)
                                                        value_1321 = local_t2p_l364_986e6144f4_1319
                                                        value_1322 = _Cell(value_1321)
                                                        _stmt_stack[-1].append(value_1322)
                                                        value_1323 = local_t2p_l362_879b73cb89_1306
                                                        value_1324 = _Cell(value_1323)
                                                        _stmt_stack[-1].append(value_1324)
                                                        value_1325 = local_t2p_l363_609a962c3d_1313
                                                        value_1326 = _Cell(value_1325)
                                                        _stmt_stack[-1].append(value_1326)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1327 = ", "
                                                                value_1328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1327,))
                                                                value_1329 = _Cell(value_1328)
                                                                value_1330 = _Vector([value_1329], 1)
                                                                local_t2p_l365_dc11485d25_1330 = _roots.bind(_Cell(value_1330))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1332 = _roots.keep(local_t2p_l365_dc11485d25_1330)
                                                            value_1333 = value_1332
                                                        value_1334 = _Cell(value_1333)
                                                        _stmt_stack[-1].append(value_1334)
                                                        value_1335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1322, value_1324, value_1326, value_1334)
                                                        _stmt_stack[-1].append(value_1335)
                                                        value_1336 = value_1335
                                                    return value_1336
                                                value_1337 = _roots.keep(value_1274())
                                                value_1338 = _Cell(value_1337)
                                                _stmt_stack[-1].append(value_1338)
                                                value_1339 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1273, value_1338)
                                                _stmt_stack[-1].append(value_1339)
                                                value_1340 = _Cell(value_1339)
                                                _stmt_stack[-1].append(value_1340)
                                                value_1341 = "}"
                                                value_1342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1341,))
                                                _stmt_stack[-1].append(value_1342)
                                                value_1343 = _Cell(value_1342)
                                                _stmt_stack[-1].append(value_1343)
                                                value_1344 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1340, value_1343)
                                                _stmt_stack[-1].append(value_1344)
                                                value_1270 = value_1344
                                            else:
                                                value_1345 = local_t2p_l272_de3e04135b_16.get()
                                                _stmt_stack[-1].append(value_1345)
                                                value_1270 = value_1345
                                            value_1346 = _Cell(value_1270)
                                            _stmt_stack[-1].append(value_1346)
                                            value_1347 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1259, value_1346)
                                            _stmt_stack[-1].append(value_1347)
                                            value_1348 = _Cell(value_1347)
                                            _stmt_stack[-1].append(value_1348)
                                            value_1349 = "). If you meant to render a collection of children, use an array instead."
                                            value_1350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1349,))
                                            _stmt_stack[-1].append(value_1350)
                                            value_1351 = _Cell(value_1350)
                                            _stmt_stack[-1].append(value_1351)
                                            value_1352 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1348, value_1351)
                                            _stmt_stack[-1].append(value_1352)
                                            value_1353 = _Cell(value_1352)
                                            _stmt_stack[-1].append(value_1353)
                                            value_1354 = _roots.keep(_Vector([value_1353], 1))
                                            local_t2p_l366_a68c10f84e_1354 = _roots.bind(_Cell(value_1354))
                                        value_1356 = _roots.keep(local_t2p_l366_a68c10f84e_1354)
                                        value_1357 = value_1356
                                    value_1358 = _Cell(value_1357)
                                    _stmt_stack[-1].append(value_1358)
                                    value_1359 = _Cell("Error")
                                    _stmt_stack[-1].append(value_1359)
                                    value_1360 = _Cell(True)
                                    _stmt_stack[-1].append(value_1360)
                                    value_1361 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1254, value_1256, value_1358, value_1359, value_1360)
                                    _stmt_stack[-1].append(value_1361)
                                    raise _Thrown("_exception_e18b50ad06c684", value_1361, True)
                            else:
                                pass
                    else:
                        pass
            _stmt_stack.append([])
            try:
                value_1362 = local_t2p_l277_0aa4415d08_32.get()
                _stmt_stack[-1].append(value_1362)
                value_1363 = _Cell(value_1362)
                _stmt_stack[-1].append(value_1363)
                value_1364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1363)
                _stmt_stack[-1].append(value_1364)
                raise _Return(value_1364)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1365)
                raise _Return(value_1365)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_call_6442____f46a3f1554 = False
def fn_chunk_react_mjs_t2p_call_6442____f46a3f1554(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3, local_t2p_l400_502dc902b0_4, local_t2p_l401_708029a851_5, local_t2p_l402_f15f260e94_6):
    "Generated function: fn_chunk_react_mjs_t2p_call_6442____f46a3f1554"
    global _linked_fn_chunk_react_mjs_t2p_call_6442____f46a3f1554, unit_89aeb181ab20, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_6442____f46a3f1554:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_b as unit_89aeb181ab20
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_6442____f46a3f1554 = True
    with state._heap.frame(state, (local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3, local_t2p_l400_502dc902b0_4, local_t2p_l401_708029a851_5, local_t2p_l402_f15f260e94_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l396_9ca710b6bd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l397_42544d1d8d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l398_6356d2a8f4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l402_f15f260e94_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l399_3667e9a70a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l400_502dc902b0_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l401_708029a851_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l402_f15f260e94_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_89aeb181ab20.fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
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

_linked_fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a = False
def fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a(state, local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2, local_t2p_l543_2f6cc98940_3, local_t2p_l544_4bfd037262_4, local_t2p_l545_923cc8f8e1_5, local_t2p_l546_a6850d7b55_6, local_t2p_l547_9596fa1b52_7):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a"
    global _linked_fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_8354____dbb828e93a = True
    with state._heap.frame(state, (local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2, local_t2p_l543_2f6cc98940_3, local_t2p_l544_4bfd037262_4, local_t2p_l545_923cc8f8e1_5, local_t2p_l546_a6850d7b55_6, local_t2p_l547_9596fa1b52_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("transition")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l548_ea772ff224_11 = value_11
                _roots.scopes[-1].append(local_t2p_l548_ea772ff224_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l548_ea772ff224_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("transitionTypes")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l549_ee579b0f4e_20 = value_20
                _roots.scopes[-1].append(local_t2p_l549_ee579b0f4e_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l549_ee579b0f4e_20
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l548_ea772ff224_11
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l540_bee0969299_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("T")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_28, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l548_ea772ff224_11
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_38, value_42)
                value_44 = not (value_43)
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l549_ee579b0f4e_20
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l548_ea772ff224_11
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("types")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_50, value_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l549_ee579b0f4e_20
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_60, value_64)
                        value_66 = value_65
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                        if value_69:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l548_ea772ff224_11
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    local_t2p_l550_f2642d36b1_73 = value_73
                                    _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_73)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_75 = "types"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    local_t2p_l551_4aa9d21e64_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l551_4aa9d21e64_76)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_78():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_79 = local_t2p_l547_9596fa1b52_7.get()
                                                    value_80 = _Cell(value_79)
                                                    value_81 = _Vector([value_80], 1)
                                                    local_t2p_l552_26016538c9_81 = _roots.bind(_Cell(value_81))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_83 = _roots.keep(local_t2p_l552_26016538c9_81)
                                                value_84 = value_83
                                            return value_84
                                        value_85 = _roots.keep(value_78())
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_86)
                                        _stmt_stack[-1].append(value_87)
                                        local_t2p_l553_2a47907632_87 = value_87
                                        _roots.scopes[-1].append(local_t2p_l553_2a47907632_87)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_89 = local_t2p_l550_f2642d36b1_73
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = local_t2p_l551_4aa9d21e64_76
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = local_t2p_l553_2a47907632_87
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(True)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_90, value_92, value_94, value_95)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_97 = local_t2p_l553_2a47907632_87
                                    value_98 = value_97
                                value_99 = _roots.keep(value_98)
                            value_70 = value_99
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_100 = 1.0
                                    value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_105 = local_t2p_l549_ee579b0f4e_20
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                            _stmt_stack[-1].append(value_107)
                                            local_t2p_l554_0f472eb6b2_107 = value_107
                                            _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_107)
                                        with _roots.heap.statement_context:
                                            value_109 = local_t2p_l554_0f472eb6b2_107
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = "indexOf"
                                            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                                            _stmt_stack[-1].append(value_114)
                                            local_t2p_l555_dfdcbc3755_114 = value_114
                                            _roots.scopes[-1].append(local_t2p_l555_dfdcbc3755_114)
                                        with _roots.heap.statement_context:
                                            value_116 = local_t2p_l554_0f472eb6b2_107
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = local_t2p_l555_dfdcbc3755_114
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                                            _stmt_stack[-1].append(value_120)
                                            local_t2p_l556_15b400df29_120 = value_120
                                            _roots.scopes[-1].append(local_t2p_l556_15b400df29_120)
                                        value_122 = local_t2p_l556_15b400df29_120
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l554_0f472eb6b2_107
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l555_dfdcbc3755_114
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        def value_128():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_129 = local_t2p_l547_9596fa1b52_7.get()
                                                    value_130 = _Cell(value_129)
                                                    value_131 = _Vector([value_130], 1)
                                                    local_t2p_l557_e2803761bd_131 = _roots.bind(_Cell(value_131))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_133 = _roots.keep(local_t2p_l557_e2803761bd_131)
                                                value_134 = value_133
                                            return value_134
                                        value_135 = _roots.keep(value_128())
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = value_137
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_104, value_139)
                                    value_141 = value_140
                                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
                                    _stmt_stack[-1].append(value_142)
                                    local_t2p_l558_a50ee4c0e6_142 = value_142
                                    _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_142)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_144 = local_t2p_l558_a50ee4c0e6_142
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_145)
                                if value_146:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_148 = local_t2p_l549_ee579b0f4e_20
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                                            _stmt_stack[-1].append(value_150)
                                            local_t2p_l559_2c535902bc_150 = value_150
                                            _roots.scopes[-1].append(local_t2p_l559_2c535902bc_150)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_152 = local_t2p_l559_2c535902bc_150
                                            value_153 = _Cell(value_152)
                                            _stmt_stack[-1].append(value_153)
                                            value_154 = "push"
                                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_153, value_156)
                                            _stmt_stack[-1].append(value_157)
                                            local_t2p_l560_5d6fc149fa_157 = value_157
                                            _roots.scopes[-1].append(local_t2p_l560_5d6fc149fa_157)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_159 = local_t2p_l559_2c535902bc_150
                                            value_160 = _Cell(value_159)
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = local_t2p_l560_5d6fc149fa_157
                                            value_162 = _Cell(value_161)
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_160, value_162)
                                            _stmt_stack[-1].append(value_163)
                                            local_t2p_l561_b018810c9d_163 = value_163
                                            _roots.scopes[-1].append(local_t2p_l561_b018810c9d_163)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_165 = local_t2p_l561_b018810c9d_163
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = local_t2p_l559_2c535902bc_150
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = local_t2p_l560_5d6fc149fa_157
                                        value_170 = _Cell(value_169)
                                        _stmt_stack[-1].append(value_170)
                                        def value_171():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_172 = local_t2p_l547_9596fa1b52_7.get()
                                                    value_173 = _Cell(value_172)
                                                    value_174 = _Vector([value_173], 1)
                                                    local_t2p_l562_5ff29ab6b7_174 = _roots.bind(_Cell(value_174))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_176 = _roots.keep(local_t2p_l562_5ff29ab6b7_174)
                                                value_177 = value_176
                                            return value_177
                                        value_178 = _roots.keep(value_171())
                                        value_179 = _Cell(value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_166, value_168, value_170, value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = value_180
                                    value_147 = value_181
                                else:
                                    value_182 = local_t2p_l558_a50ee4c0e6_142
                                    value_147 = value_182
                                value_183 = _roots.keep(value_147)
                            value_70 = value_183
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_184 = local_t2p_l541_21c83f85b0_1.get()
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_190 = local_t2p_l542_38d677de85_2.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell("addTransitionType")
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_191, value_192)
                                        _stmt_stack[-1].append(value_193)
                                        local_t2p_l563_4270d02cdb_193 = value_193
                                        _roots.scopes[-1].append(local_t2p_l563_4270d02cdb_193)
                                    with _roots.heap.statement_context:
                                        value_195 = local_t2p_l563_4270d02cdb_193
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = "bind"
                                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_196, value_199)
                                        _stmt_stack[-1].append(value_200)
                                        local_t2p_l564_efa1141083_200 = value_200
                                        _roots.scopes[-1].append(local_t2p_l564_efa1141083_200)
                                    with _roots.heap.statement_context:
                                        value_202 = local_t2p_l563_4270d02cdb_193
                                        value_203 = _Cell(value_202)
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = local_t2p_l564_efa1141083_200
                                        value_205 = _Cell(value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_203, value_205)
                                        _stmt_stack[-1].append(value_206)
                                        local_t2p_l565_579a05e406_206 = value_206
                                        _roots.scopes[-1].append(local_t2p_l565_579a05e406_206)
                                    value_208 = local_t2p_l565_579a05e406_206
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = local_t2p_l563_4270d02cdb_193
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = local_t2p_l564_efa1141083_200
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            value_215 = _Cell(value_214)
                                            value_216 = local_t2p_l547_9596fa1b52_7.get()
                                            value_217 = _Cell(value_216)
                                            value_218 = _Vector([value_215, value_217], 2)
                                            local_t2p_l566_9f1d9cc683_218 = _roots.bind(_Cell(value_218))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_220 = _roots.keep(local_t2p_l566_9f1d9cc683_218)
                                        value_221 = value_220
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_209, value_211, value_213, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = value_223
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = _roots.keep(_Vector([value_225], 1))
                                local_t2p_l567_87123bd059_226 = _roots.bind(_Cell(value_226))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l567_87123bd059_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell("startTransition")
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(True)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_187, value_189, value_230, value_231, value_232)
                        _stmt_stack[-1].append(value_233)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_234)
                return value_234
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d = False
def fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3, local_t2p_l711_e6ca9a797e_4, local_t2p_l712_bf83713cf2_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d"
    global _linked_fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d, unit_232313f05355, unit_4d89f1d7a209, unit_a28d0c353178, unit_c6ab4ad0ba78, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_8824____67a84cbd1d = True
    with state._heap.frame(state, (local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3, local_t2p_l711_e6ca9a797e_4, local_t2p_l712_bf83713cf2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("n")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l713_5ca124dbfe_9 = value_9
                _roots.scopes[-1].append(local_t2p_l713_5ca124dbfe_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l713_5ca124dbfe_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_16 = local_t2p_l713_5ca124dbfe_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = 0.0
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l707_808941561b_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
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
                        value_28 = local_t2p_l712_bf83713cf2_5.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(0.0)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("function(){n++}")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(True)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l713_5ca124dbfe_9
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8872____0bf046f870(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _Cell(value_38)
                                return value_37(value_39)
                            return _Function(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8872____0bf046f870, invoke, clone, state._function_code(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8872____0bf046f870), (state, capture0,))
                        value_40 = _roots.keep(value_37(value_36))
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_30, value_31, value_32, value_33, value_34, value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _roots.keep(_Vector([value_29, value_43], 2))
                        local_t2p_l714_8cfc59fefb_44 = _roots.bind(_Cell(value_44))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l714_8cfc59fefb_44)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("mapChildren")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_48, value_49, value_50)
                _stmt_stack[-1].append(value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l713_5ca124dbfe_9
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                _stmt_stack[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_9758____7db821f995 = False
def fn_chunk_react_mjs_t2p_call_9758____7db821f995(state, local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_9758____7db821f995"
    global _linked_fn_chunk_react_mjs_t2p_call_9758____7db821f995, unit_e7882a700f67
    if not _linked_fn_chunk_react_mjs_t2p_call_9758____7db821f995:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_8 as unit_e7882a700f67
        _linked_fn_chunk_react_mjs_t2p_call_9758____7db821f995 = True
    with state._heap.frame(state, (local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l782_9fb05ece17_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l786_6ad99cade3_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l783_2669cbf378_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l784_c1f4f6aa18_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l785_e1d90031cb_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e7882a700f67.fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_chunk_react_mjs_t2p_fn_9823____25607edcab = False
def fn_chunk_react_mjs_t2p_fn_9823____25607edcab(state, local_t2p_l796_5bc983b448_0, local_t2p_l797_4bfa0013d6_1, local_t2p_l798_4cfe301086_2, local_t2p_l799_63244c57b8_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_9823____25607edcab"
    global _linked_fn_chunk_react_mjs_t2p_fn_9823____25607edcab, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_9823____25607edcab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_9823____25607edcab = True
    with state._heap.frame(state, (local_t2p_l796_5bc983b448_0, local_t2p_l797_4bfa0013d6_1, local_t2p_l798_4cfe301086_2, local_t2p_l799_63244c57b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_chunk_react_mjs_t2p_call_9823____1032d79070(state, local_t2p_l800_01416cdfca_0, local_t2p_l801_04995216b3_1, local_t2p_l802_ff0ab0d4d6_2, local_t2p_l803_d977491218_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_9823____1032d79070"
    with state._heap.frame(state, (local_t2p_l800_01416cdfca_0, local_t2p_l801_04995216b3_1, local_t2p_l802_ff0ab0d4d6_2, local_t2p_l803_d977491218_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l803_d977491218_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l800_01416cdfca_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l801_04995216b3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l802_ff0ab0d4d6_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_chunk_react_mjs_t2p_fn_9823____25607edcab(state, value_6, value_8, value_10, value_12)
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

_linked_fn_chunk_react_mjs_t2p_fn_12248____0a2b08b863 = False
def fn_chunk_react_mjs_t2p_fn_12248____0a2b08b863(state, local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3, local_t2p_l1016_c31e294762_4, local_t2p_l1017_9476119c8e_5, local_t2p_l1018_14cb2ba68c_6, local_t2p_l1019_ac9ed1027f_7):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12248____0a2b08b863"
    global _linked_fn_chunk_react_mjs_t2p_fn_12248____0a2b08b863, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_12248____0a2b08b863:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_12248____0a2b08b863 = True
    with state._heap.frame(state, (local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3, local_t2p_l1016_c31e294762_4, local_t2p_l1017_9476119c8e_5, local_t2p_l1018_14cb2ba68c_6, local_t2p_l1019_ac9ed1027f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1012_d9641f60b9_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("H")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1020_1030a3f7bd_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1020_1030a3f7bd_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1020_1030a3f7bd_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "useActionState"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1021_4bcb4f8976_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1021_4bcb4f8976_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1020_1030a3f7bd_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1021_4bcb4f8976_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1022_a0269abee9_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1022_a0269abee9_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l1022_a0269abee9_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1020_1030a3f7bd_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1021_4bcb4f8976_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l1017_9476119c8e_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l1018_14cb2ba68c_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = local_t2p_l1019_ac9ed1027f_7.get()
                            value_40 = _Cell(value_39)
                            value_41 = _Vector([value_36, value_38, value_40], 3)
                            local_t2p_l1023_c295018892_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l1023_c295018892_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_45)
                    _stmt_stack[-1].append(value_46)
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_chunk_react_mjs_t2p_fn_13535____72c77c8fb4 = False
def fn_chunk_react_mjs_t2p_fn_13535____72c77c8fb4(state, local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1, local_t2p_l1212_1a9f128058_2, local_t2p_l1213_2ffbcadcdd_3, local_t2p_l1214_d0c12f42cc_4, local_t2p_l1215_3a5ab4ce02_5, local_t2p_l1216_857f50a0c3_6, local_t2p_l1217_1b81d688bf_7):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13535____72c77c8fb4"
    global _linked_fn_chunk_react_mjs_t2p_fn_13535____72c77c8fb4, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_13535____72c77c8fb4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_13535____72c77c8fb4 = True
    with state._heap.frame(state, (local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1, local_t2p_l1212_1a9f128058_2, local_t2p_l1213_2ffbcadcdd_3, local_t2p_l1214_d0c12f42cc_4, local_t2p_l1215_3a5ab4ce02_5, local_t2p_l1216_857f50a0c3_6, local_t2p_l1217_1b81d688bf_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1210_f2562269ef_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("H")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1218_4fbac1cb27_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1218_4fbac1cb27_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1218_4fbac1cb27_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "useReducer"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1219_c8cb06d6da_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1219_c8cb06d6da_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1218_4fbac1cb27_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1219_c8cb06d6da_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1220_2a7be5cfb2_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1220_2a7be5cfb2_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l1220_2a7be5cfb2_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1218_4fbac1cb27_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1219_c8cb06d6da_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l1215_3a5ab4ce02_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l1216_857f50a0c3_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = local_t2p_l1217_1b81d688bf_7.get()
                            value_40 = _Cell(value_39)
                            value_41 = _Vector([value_36, value_38, value_40], 3)
                            local_t2p_l1221_e72ebc42ad_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l1221_e72ebc42ad_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_45)
                    _stmt_stack[-1].append(value_46)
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_chunk_react_mjs_t2p_fn_13743____babbf797ee = False
def fn_chunk_react_mjs_t2p_fn_13743____babbf797ee(state, local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1, local_t2p_l1244_e0127f2446_2, local_t2p_l1245_da2743213b_3, local_t2p_l1246_5287da8115_4, local_t2p_l1247_0bd84eebd7_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13743____babbf797ee"
    global _linked_fn_chunk_react_mjs_t2p_fn_13743____babbf797ee, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_13743____babbf797ee:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_13743____babbf797ee = True
    with state._heap.frame(state, (local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1, local_t2p_l1244_e0127f2446_2, local_t2p_l1245_da2743213b_3, local_t2p_l1246_5287da8115_4, local_t2p_l1247_0bd84eebd7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1242_d079ed5c2a_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("H")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1248_b638bb0326_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1248_b638bb0326_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1248_b638bb0326_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "useState"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1249_20ebb28f4c_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1249_20ebb28f4c_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1248_b638bb0326_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1249_20ebb28f4c_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l1250_b33f2a40c3_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1250_b33f2a40c3_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l1250_b33f2a40c3_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1248_b638bb0326_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1249_20ebb28f4c_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = local_t2p_l1247_0bd84eebd7_5.get()
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l1251_5e5d7c8318_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1251_5e5d7c8318_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
