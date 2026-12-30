# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593 = False
def fn____npm_cache_packages_087394cbb9aede56c3_36258f8593(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_36258f8593"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593, unit_5f1acd6a945c, unit_cd8f1bf3f4c0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_36258f8593 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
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
                value_4 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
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
                value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d189d94577(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d189d94577"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577, unit_b3812b289ee3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d189d94577 = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l109_9cb708f1bd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l107_4e12ac27c8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l109_9cb708f1bd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1 = False
def fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1(state, local_t2p_l536_9efe786c56_0, local_t2p_l537_b6bbef3564_1, local_t2p_l538_5b7157ca52_2, local_t2p_l539_8d81df9e6d_3, local_t2p_l540_bee0969299_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5e1635a7b8e7, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1 = True
    with state._heap.frame(state, (local_t2p_l536_9efe786c56_0, local_t2p_l537_b6bbef3564_1, local_t2p_l538_5b7157ca52_2, local_t2p_l539_8d81df9e6d_3, local_t2p_l540_bee0969299_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l540_bee0969299_4.get()
                        local_t2p_l541_21c83f85b0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l541_21c83f85b0_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l541_21c83f85b0_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l542_38d677de85_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l542_38d677de85_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = local_t2p_l542_38d677de85_12
                            value_15 = value_14
                        value_11 = value_15
                    else:
                        value_16 = local_t2p_l541_21c83f85b0_6
                        value_11 = value_16
                    value_17 = _roots.keep(value_11)
                local_t2p_l543_2f6cc98940_17 = value_17
                _roots.scopes[-1].append(local_t2p_l543_2f6cc98940_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(3.0)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l539_8d81df9e6d_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l543_2f6cc98940_17
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        return value_28(value_31, value_34)
                    return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d5c3cbc5c9), (state, capture0, capture1,))
                value_35 = _roots.keep(value_28(value_25, value_27))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_19, value_20, value_21, value_22, value_23, value_36)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612 = False
def fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612(state, local_t2p_l569_e4066fede4_0, local_t2p_l570_031a6232cd_1, local_t2p_l571_1d9b267f7c_2, local_t2p_l572_9c6a68fa26_3, local_t2p_l573_faea95a5e7_4, local_t2p_l574_0796ad2be3_5, local_t2p_l575_47f4bb310b_6, local_t2p_l576_40d0b7954d_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612 = True
    with state._heap.frame(state, (local_t2p_l569_e4066fede4_0, local_t2p_l570_031a6232cd_1, local_t2p_l571_1d9b267f7c_2, local_t2p_l572_9c6a68fa26_3, local_t2p_l573_faea95a5e7_4, local_t2p_l574_0796ad2be3_5, local_t2p_l575_47f4bb310b_6, local_t2p_l576_40d0b7954d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("nextSlice")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l577_ad277bd12b_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l577_ad277bd12b_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l569_e4066fede4_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l576_40d0b7954d_7.get()
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l578_3cf192e1e4_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l578_3cf192e1e4_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("selector")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_25, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l571_1d9b267f7c_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l572_9c6a68fa26_3.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l577_ad277bd12b_11.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _roots.keep(_Vector([value_40, value_44], 2))
                        local_t2p_l579_5663c96628_45 = _roots.bind(_Cell(value_45))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l579_5663c96628_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("equalityFn")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_49, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                value_55 = not (value_54)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                if value_59:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_60 = _Cell("previousSlice")
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(False)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_60, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l580_2e3b90f1e5_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l580_2e3b90f1e5_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l580_2e3b90f1e5_62
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l572_9c6a68fa26_3.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_69)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l570_031a6232cd_1.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_75():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_76 = local_t2p_l577_ad277bd12b_11.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    local_t2p_l581_a21ccbd132_78 = value_78
                                                    _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_78)
                                                with _roots.heap.statement_context:
                                                    value_80 = local_t2p_l572_9c6a68fa26_3.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l581_a21ccbd132_78
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_81, value_83)
                                                value_85 = local_t2p_l581_a21ccbd132_78
                                                value_86 = value_85
                                            return value_86
                                        value_87 = _roots.keep(value_75())
                                        value_88 = value_87
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l580_2e3b90f1e5_62
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _roots.keep(_Vector([value_89, value_93], 2))
                                    local_t2p_l582_9d7e92cd4c_94 = _roots.bind(_Cell(value_94))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l582_9d7e92cd4c_94)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell("optListener")
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(True)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_72, value_74, value_98, value_99, value_100)
                            _stmt_stack[-1].append(value_101)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703 = False
def fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703(state, local_t2p_l670_82db0306ec_0, local_t2p_l671_de96e09137_1, local_t2p_l672_cebd02ed0f_2, local_t2p_l673_c96414d41c_3, local_t2p_l674_d1ce2788bf_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703 = True
    with state._heap.frame(state, (local_t2p_l670_82db0306ec_0, local_t2p_l671_de96e09137_1, local_t2p_l672_cebd02ed0f_2, local_t2p_l673_c96414d41c_3, local_t2p_l674_d1ce2788bf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l674_d1ce2788bf_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    try:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_15)
                        return value_15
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
                        value_16 = _Cell("JSON")
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(True)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l675_4094721b58_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l675_4094721b58_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l675_4094721b58_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "parse"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l676_0cbaeab165_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l676_0cbaeab165_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l675_4094721b58_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l676_0cbaeab165_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l677_94601467aa_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l677_94601467aa_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l677_94601467aa_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l675_4094721b58_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l676_0cbaeab165_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l674_d1ce2788bf_4.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l670_82db0306ec_0.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_42, value_44)
                            value_46 = value_45
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                            if value_49:
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = 0.0
                                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = value_53
                                value_50 = value_54
                            else:
                                value_55 = local_t2p_l670_82db0306ec_0.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell("reviver")
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                                _stmt_stack[-1].append(value_58)
                                value_50 = value_58
                            value_59 = _Cell(value_50)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_40, value_59], 2))
                            local_t2p_l678_6c87c6a3ff_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l678_6c87c6a3ff_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4(state, local_t2p_l811_dbc73851c1_0, local_t2p_l812_8be75d12a9_1, local_t2p_l813_c80be2be52_2):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4, unit_9cf40e83cb9a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_71f7234dc4 = True
    with state._heap.frame(state, (local_t2p_l811_dbc73851c1_0, local_t2p_l812_8be75d12a9_1, local_t2p_l813_c80be2be52_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("localStorage")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_4, value_5)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2, local_t2p_l917_2f1829726b_3, local_t2p_l918_0317907e44_4, local_t2p_l919_656cf0cafa_5, local_t2p_l920_69fd72e8f7_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067 = True
    with state._heap.frame(state, (local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1, local_t2p_l916_39a91f0ae6_2, local_t2p_l917_2f1829726b_3, local_t2p_l918_0317907e44_4, local_t2p_l919_656cf0cafa_5, local_t2p_l920_69fd72e8f7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l915_8f4ac80bf9_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l919_656cf0cafa_5.get()
                        value_15 = _Cell(value_14)
                        value_16 = local_t2p_l920_69fd72e8f7_6.get()
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_15, value_17], 2)
                        local_t2p_l921_7b8cf40a5a_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l921_7b8cf40a5a_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("savedSetState")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = local_t2p_l914_cc39e8f058_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        with _roots.heap.scope_context:
                            try:
                                value_32 = _Vector([], 0)
                                local_t2p_l922_ec6882db8b_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l922_ec6882db8b_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("setItem")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_29, value_31, value_36, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a = False
def fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a(state, local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3, local_t2p_l987_128bf4d0e4_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a, unit_8b118f05f99e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a = True
    with state._heap.frame(state, (local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3, local_t2p_l987_128bf4d0e4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l983_a39571ced0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l987_128bf4d0e4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l984_4cbc439eff_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l985_b7ab385b8e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l987_128bf4d0e4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_571c360400(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac = False
def fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac(state, local_t2p_l1050_c6e972a369_0, local_t2p_l1051_c275c7fbfe_1, local_t2p_l1052_78b45c0cec_2, local_t2p_l1053_2918442e62_3, local_t2p_l1054_6d22659b4b_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac = True
    with state._heap.frame(state, (local_t2p_l1050_c6e972a369_0, local_t2p_l1051_c275c7fbfe_1, local_t2p_l1052_78b45c0cec_2, local_t2p_l1053_2918442e62_3, local_t2p_l1054_6d22659b4b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1050_c6e972a369_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_9, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_18 = 0.0
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_21 = value_20
                    value_17 = value_21
                else:
                    value_22 = local_t2p_l1050_c6e972a369_0.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_28 = 0.0
                                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_30)
                                value_31 = value_30
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1054_6d22659b4b_4.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l1055_c754651b30_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1055_c754651b30_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell("postRehydrationCallback")
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(True)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_39, value_40, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_17 = value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215(state, local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2, local_t2p_l1150_5c304d2740_3, local_t2p_l1151_df4acaaa09_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ebc1105215 = True
    with state._heap.frame(state, (local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2, local_t2p_l1150_5c304d2740_3, local_t2p_l1151_df4acaaa09_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1148_47a2de92d5_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_9, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_18 = 0.0
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_21 = value_20
                    value_17 = value_21
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1148_47a2de92d5_1.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l1152_98e9b8f484_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l1152_98e9b8f484_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l1152_98e9b8f484_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = "removeItem"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                            _stmt_stack[-1].append(value_31)
                            local_t2p_l1153_6cd3bb7472_31 = value_31
                            _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1152_98e9b8f484_24
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1153_6cd3bb7472_31
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l1154_e0e91b4285_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l1154_e0e91b4285_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = local_t2p_l1154_e0e91b4285_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1152_98e9b8f484_24
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1153_6cd3bb7472_31
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l1147_0f0441cc3f_0.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell("name")
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _roots.keep(_Vector([value_51], 1))
                                local_t2p_l1155_4e1c5f6b6a_52 = _roots.bind(_Cell(value_52))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = _roots.keep(local_t2p_l1155_4e1c5f6b6a_52)
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = value_57
                    value_17 = value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af = False
def fn____npm_cache_packages_087394cbb9aede56c3_285bb930af(state, local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_285bb930af"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af, unit_4d89f1d7a209, unit_5e1635a7b8e7, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_285bb930af = True
    with state._heap.frame(state, (local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1205_51ff5ca962_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1210_f2562269ef_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1210_f2562269ef_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1210_f2562269ef_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "add"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1211_2004cbb1f3_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1211_2004cbb1f3_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1210_f2562269ef_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1211_2004cbb1f3_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1212_1a9f128058_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1212_1a9f128058_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1212_1a9f128058_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1210_f2562269ef_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1211_2004cbb1f3_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l1209_2e2e786e38_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l1213_2ffbcadcdd_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l1213_2ffbcadcdd_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1205_51ff5ca962_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1209_2e2e786e38_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        return value_47(value_49, value_52)
                    return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_9dfa2fe53d), (state, capture0, capture1,))
                value_53 = _roots.keep(value_47(value_44, value_46))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_38, value_39, value_40, value_41, value_42, value_54)
                _stmt_stack[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d = False
def fn____npm_cache_packages_087394cbb9aede56c3_d27398333d(state, local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1250_b33f2a40c3_2, local_t2p_l1251_5e5d7c8318_3, local_t2p_l1252_ccf57baf2e_4, local_t2p_l1253_e44fae6421_5, local_t2p_l1254_322aa9bc6c_6, local_t2p_l1255_7c2e749da2_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d27398333d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d, unit_176a4f69985d, unit_232313f05355, unit_2f2b66fd17c0, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5e1635a7b8e7, unit_5e223c5a54fc, unit_66cd12e18018, unit_7b3fe7ddb961, unit_856f53a0b353, unit_88a0b801dd28, unit_8b118f05f99e, unit_958813c7e5b7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b37e5fdd30c9, unit_cd8f1bf3f4c0, unit_d6ab9f6c6ccb, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_a as unit_856f53a0b353
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d27398333d = True
    with state._heap.frame(state, (local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1250_b33f2a40c3_2, local_t2p_l1251_5e5d7c8318_3, local_t2p_l1252_ccf57baf2e_4, local_t2p_l1253_e44fae6421_5, local_t2p_l1254_322aa9bc6c_6, local_t2p_l1255_7c2e749da2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("options")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1256_db7b8302ba_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("hasHydrated")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1257_e4bec27cc2_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1257_e4bec27cc2_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("hydrationListeners")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1258_ee2b8dadb8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1258_ee2b8dadb8_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("finishHydrationListeners")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1259_a8d27df13c_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1259_a8d27df13c_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("storage")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l1260_54ede439a7_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1260_54ede439a7_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("thenableSerialize")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l1261_b8de300dd3_31 = value_31
                _roots.scopes[-1].append(local_t2p_l1261_b8de300dd3_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = _Cell("setItem")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l1262_54f2257155_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1262_54f2257155_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = _Cell("savedSetState")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l1263_ded13b6c2a_39 = value_39
                _roots.scopes[-1].append(local_t2p_l1263_ded13b6c2a_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("configResult")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l1264_205ab2dc4c_43 = value_43
                _roots.scopes[-1].append(local_t2p_l1264_205ab2dc4c_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = _Cell("stateFromStorage")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1265_ed8f8ec145_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1265_ed8f8ec145_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = _Cell("hydrate")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(False)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l1266_4b898b4f34_51 = value_51
                _roots.scopes[-1].append(local_t2p_l1266_4b898b4f34_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l1256_db7b8302ba_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l1267_d33e6ac9cb_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l1267_d33e6ac9cb_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l1267_d33e6ac9cb_55
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("getStorage")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("getStorage")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(0.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("")
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        def value_65():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_65()
                            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_7bf4066a3a), (state, ))
                        value_66 = _roots.keep(value_65())
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_60, value_61, value_62, value_63, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_58, value_59, value_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l1267_d33e6ac9cb_55
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("serialize")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("JSON")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(True)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("stringify")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_72, value_73, value_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l1267_d33e6ac9cb_55
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("deserialize")
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("JSON")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(True)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("parse")
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_83, value_84, value_91)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l1267_d33e6ac9cb_55
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("partialize")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("partialize")
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(1.0)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("")
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(True)
                        _stmt_stack[-1].append(value_100)
                        def value_101():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_887c527237(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_101()
                            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_887c527237, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_887c527237), (state, ))
                        value_102 = _roots.keep(value_101())
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_96, value_97, value_98, value_99, value_100, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_94, value_95, value_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l1267_d33e6ac9cb_55
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("version")
                        _stmt_stack[-1].append(value_109)
                        value_110 = 0.0
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_108, value_109, value_112)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l1267_d33e6ac9cb_55
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("merge")
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("merge")
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(2.0)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("")
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(False)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(True)
                        _stmt_stack[-1].append(value_121)
                        def value_122():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_122()
                            return _Function(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99, invoke, clone, state._function_code(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_f6db976e99), (state, ))
                        value_123 = _roots.keep(value_122())
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_117, value_118, value_119, value_120, value_121, value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_115, value_116, value_126)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l1267_d33e6ac9cb_55
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l1249_20ebb28f4c_1.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_129, value_131)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_133 = local_t2p_l1267_d33e6ac9cb_55
                    value_134 = value_133
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l1257_e4bec27cc2_15
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = False
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_139,))
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l1258_ee2b8dadb8_19
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("Set")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_145, value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                with _roots.heap.scope_context:
                    try:
                        value_149 = _Vector([], 0)
                        local_t2p_l1268_099379b84d_149 = _roots.bind(_Cell(value_149))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = _roots.keep(local_t2p_l1268_099379b84d_149)
                    value_152 = value_151
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_148, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_155)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_157 = local_t2p_l1259_a8d27df13c_23
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("Set")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(True)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_159, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                with _roots.heap.scope_context:
                    try:
                        value_163 = _Vector([], 0)
                        local_t2p_l1269_3d3f5a42c0_163 = _roots.bind(_Cell(value_163))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = _roots.keep(local_t2p_l1269_3d3f5a42c0_163)
                    value_166 = value_165
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_162, value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_158, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l1260_54ede439a7_27
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_174)
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_178():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_179 = local_t2p_l1256_db7b8302ba_11.get()
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell(value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                                    _stmt_stack[-1].append(value_181)
                                                    local_t2p_l1270_8ea8a6f395_181 = value_181
                                                    _roots.scopes[-1].append(local_t2p_l1270_8ea8a6f395_181)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_183 = local_t2p_l1270_8ea8a6f395_181
                                                    value_184 = _Cell(value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = "getStorage"
                                                    value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_184, value_187)
                                                    _stmt_stack[-1].append(value_188)
                                                    local_t2p_l1271_b9456dd8da_188 = value_188
                                                    _roots.scopes[-1].append(local_t2p_l1271_b9456dd8da_188)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_190 = local_t2p_l1270_8ea8a6f395_181
                                                    value_191 = _Cell(value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = local_t2p_l1271_b9456dd8da_188
                                                    value_193 = _Cell(value_192)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_191, value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    local_t2p_l1272_9f2f24446b_194 = value_194
                                                    _roots.scopes[-1].append(local_t2p_l1272_9f2f24446b_194)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_196 = local_t2p_l1272_9f2f24446b_194
                                                value_197 = _Cell(value_196)
                                                _stmt_stack[-1].append(value_197)
                                                value_198 = local_t2p_l1270_8ea8a6f395_181
                                                value_199 = _Cell(value_198)
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = local_t2p_l1271_b9456dd8da_188
                                                value_201 = _Cell(value_200)
                                                _stmt_stack[-1].append(value_201)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_202 = _Vector([], 0)
                                                        local_t2p_l1273_f9a4ae6046_202 = _roots.bind(_Cell(value_202))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_204 = _roots.keep(local_t2p_l1273_f9a4ae6046_202)
                                                    value_205 = value_204
                                                value_206 = _Cell(value_205)
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_197, value_199, value_201, value_206)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = value_207
                                            return value_208
                                        value_209 = _roots.keep(value_178())
                                        local_t2p_l1274_8901729a71_209 = value_209
                                        _roots.scopes[-1].append(local_t2p_l1274_8901729a71_209)
                                    _stmt_stack.append([])
                                    try:
                                        value_211 = local_t2p_l1260_54ede439a7_27
                                        value_212 = _Cell(value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = local_t2p_l1274_8901729a71_209
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_212, value_214)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_216 = local_t2p_l1274_8901729a71_209
                                    value_217 = value_216
                                value_218 = _roots.keep(value_217)
                    except _Thrown as value_177:
                        if value_177.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1275_9115866005_218 = _roots.bind(_Cell(value_177.value))
                        else:
                            raise
                except BaseException as value_177:
                    value_176 = value_177
                if not isinstance(value_176, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_176):
                            pass
                    except BaseException as value_177:
                        value_176 = value_177
                if value_176 is not None:
                    raise value_176
            _stmt_stack.append([])
            try:
                value_220 = local_t2p_l1260_54ede439a7_27
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_223)
                value_225 = not (value_224)
                value_226 = value_225
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_226,))
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_228)
                if value_229:
                    _stmt_stack.append([])
                    try:
                        value_230 = local_t2p_l1248_b638bb0326_0.get()
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_234 = _Cell("")
                                _stmt_stack[-1].append(value_234)
                                value_235 = _Cell(0.0)
                                _stmt_stack[-1].append(value_235)
                                value_236 = _Cell("")
                                _stmt_stack[-1].append(value_236)
                                value_237 = _Cell(False)
                                _stmt_stack[-1].append(value_237)
                                value_238 = _Cell(True)
                                _stmt_stack[-1].append(value_238)
                                value_239 = local_t2p_l1253_e44fae6421_5.get()
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = local_t2p_l1256_db7b8302ba_11.get()
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                def value_243(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_244 = capture0.get()
                                        value_245 = _storage._copy_e18b50ad06c684(value_244, True)
                                        value_246 = _Cell(value_245)
                                        value_247 = capture1.get()
                                        value_248 = _Cell(value_247)
                                        return value_243(value_246, value_248)
                                    return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00), (state, capture0, capture1,))
                                value_249 = _roots.keep(value_243(value_240, value_242))
                                value_250 = _Cell(value_249)
                                _stmt_stack[-1].append(value_250)
                                value_251 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_234, value_235, value_236, value_237, value_238, value_250)
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = local_t2p_l1254_322aa9bc6c_6.get()
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = local_t2p_l1255_7c2e749da2_7.get()
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = _roots.keep(_Vector([value_252, value_254, value_256], 3))
                                local_t2p_l1276_43936b19d9_257 = _roots.bind(_Cell(value_257))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = _roots.keep(local_t2p_l1276_43936b19d9_257)
                            value_260 = value_259
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell("config")
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(True)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_231, value_233, value_261, value_262, value_263)
                        _stmt_stack[-1].append(value_264)
                        raise _Return(value_264)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_265 = local_t2p_l1261_b8de300dd3_31
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.get()
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell("toThenable")
                _stmt_stack[-1].append(value_269)
                value_270 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_268, value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_274 = local_t2p_l1256_db7b8302ba_11.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell("serialize")
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _roots.keep(_Vector([value_280], 1))
                        local_t2p_l1277_94638e1996_281 = _roots.bind(_Cell(value_281))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_283 = _roots.keep(local_t2p_l1277_94638e1996_281)
                    value_284 = value_283
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell("toThenable")
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(True)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_271, value_273, value_285, value_286, value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_266, value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_291 = local_t2p_l1262_54f2257155_35
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell("setItem")
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(0.0)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell("")
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(False)
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(True)
                _stmt_stack[-1].append(value_297)
                value_298 = local_t2p_l1254_322aa9bc6c_6.get()
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = local_t2p_l1256_db7b8302ba_11.get()
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = local_t2p_l1260_54ede439a7_27
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = local_t2p_l1261_b8de300dd3_31
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                def value_306(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_307 = capture0.get()
                        value_308 = _storage._copy_e18b50ad06c684(value_307, True)
                        value_309 = _Cell(value_308)
                        value_310 = capture1.get()
                        value_311 = _Cell(value_310)
                        value_312 = capture2.get()
                        value_313 = _Cell(value_312)
                        value_314 = capture3.get()
                        value_315 = _Cell(value_314)
                        return value_306(value_309, value_311, value_313, value_315)
                    return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f), (state, capture0, capture1, capture2, capture3,))
                value_316 = _roots.keep(value_306(value_299, value_301, value_303, value_305))
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_293, value_294, value_295, value_296, value_297, value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_292, value_319)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_321 = local_t2p_l1263_ded13b6c2a_39
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = local_t2p_l1255_7c2e749da2_7.get()
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell("setState")
                _stmt_stack[-1].append(value_325)
                value_326 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_324, value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_327)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_329 = local_t2p_l1255_7c2e749da2_7.get()
                        local_t2p_l1278_68996767a6_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l1278_68996767a6_329)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_331 = "setState"
                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                        local_t2p_l1279_3218deda96_332 = value_332
                        _roots.scopes[-1].append(local_t2p_l1279_3218deda96_332)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_334 = _Cell("")
                            _stmt_stack[-1].append(value_334)
                            value_335 = _Cell(2.0)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell("")
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(False)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell(True)
                            _stmt_stack[-1].append(value_338)
                            value_339 = local_t2p_l1262_54f2257155_35
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = local_t2p_l1263_ded13b6c2a_39
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            def value_343(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_7495217276(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_344 = capture0.get()
                                    value_345 = _Cell(value_344)
                                    value_346 = capture1.get()
                                    value_347 = _Cell(value_346)
                                    return value_343(value_345, value_347)
                                return _Function(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_7495217276, invoke, clone, state._function_code(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_7495217276), (state, capture0, capture1,))
                            value_348 = _roots.keep(value_343(value_340, value_342))
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_334, value_335, value_336, value_337, value_338, value_349)
                            _stmt_stack[-1].append(value_350)
                            local_t2p_l1280_d765974cf1_350 = value_350
                            _roots.scopes[-1].append(local_t2p_l1280_d765974cf1_350)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_352 = local_t2p_l1278_68996767a6_329
                            value_353 = _Cell(value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = local_t2p_l1279_3218deda96_332
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = local_t2p_l1280_d765974cf1_350
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = _Cell(True)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_353, value_355, value_357, value_358)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_360 = local_t2p_l1280_d765974cf1_350
                        value_361 = value_360
                    value_362 = _roots.keep(value_361)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_363 = local_t2p_l1264_205ab2dc4c_43
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = local_t2p_l1248_b638bb0326_0.get()
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_369 = _Cell("")
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(0.0)
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell("")
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(False)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(True)
                        _stmt_stack[-1].append(value_373)
                        value_374 = local_t2p_l1253_e44fae6421_5.get()
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = local_t2p_l1262_54f2257155_35
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        def value_378(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c9ccfe9f72(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_379 = capture0.get()
                                value_380 = _storage._copy_e18b50ad06c684(value_379, True)
                                value_381 = _Cell(value_380)
                                value_382 = capture1.get()
                                value_383 = _Cell(value_382)
                                return value_378(value_381, value_383)
                            return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c9ccfe9f72, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c9ccfe9f72), (state, capture0, capture1,))
                        value_384 = _roots.keep(value_378(value_375, value_377))
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_369, value_370, value_371, value_372, value_373, value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = local_t2p_l1254_322aa9bc6c_6.get()
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = local_t2p_l1255_7c2e749da2_7.get()
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = _roots.keep(_Vector([value_387, value_389, value_391], 3))
                        local_t2p_l1281_1d37910f04_392 = _roots.bind(_Cell(value_392))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_394 = _roots.keep(local_t2p_l1281_1d37910f04_392)
                    value_395 = value_394
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell("config")
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(True)
                _stmt_stack[-1].append(value_398)
                value_399 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_366, value_368, value_396, value_397, value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_400)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_402 = local_t2p_l1265_ed8f8ec145_47
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_403, value_405)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_407 = local_t2p_l1266_4b898b4f34_51
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell("hydrate")
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell(0.0)
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell("")
                _stmt_stack[-1].append(value_411)
                value_412 = _Cell(False)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(True)
                _stmt_stack[-1].append(value_413)
                value_414 = local_t2p_l1253_e44fae6421_5.get()
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = local_t2p_l1254_322aa9bc6c_6.get()
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = local_t2p_l1256_db7b8302ba_11.get()
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell(value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = local_t2p_l1257_e4bec27cc2_15
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = local_t2p_l1258_ee2b8dadb8_19
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = local_t2p_l1259_a8d27df13c_23
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = local_t2p_l1260_54ede439a7_27
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = local_t2p_l1262_54f2257155_35
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = local_t2p_l1264_205ab2dc4c_43
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = local_t2p_l1265_ed8f8ec145_47
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                def value_434(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
                    def invoke(argument10, argument11, argument12, argument13):
                        return unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
                    def clone():
                        value_435 = capture0.get()
                        value_436 = _storage._copy_e18b50ad06c684(value_435, True)
                        value_437 = _Cell(value_436)
                        value_438 = capture1.get()
                        value_439 = _storage._copy_e18b50ad06c684(value_438, True)
                        value_440 = _Cell(value_439)
                        value_441 = capture2.get()
                        value_442 = _Cell(value_441)
                        value_443 = capture3.get()
                        value_444 = _Cell(value_443)
                        value_445 = capture4.get()
                        value_446 = _Cell(value_445)
                        value_447 = capture5.get()
                        value_448 = _Cell(value_447)
                        value_449 = capture6.get()
                        value_450 = _Cell(value_449)
                        value_451 = capture7.get()
                        value_452 = _Cell(value_451)
                        value_453 = capture8.get()
                        value_454 = _Cell(value_453)
                        value_455 = capture9.get()
                        value_456 = _Cell(value_455)
                        return value_434(value_437, value_440, value_442, value_444, value_446, value_448, value_450, value_452, value_454, value_456)
                    return _Function(unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27, invoke, clone, state._function_code(unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d227d62f27), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
                value_457 = _roots.keep(value_434(value_415, value_417, value_419, value_421, value_423, value_425, value_427, value_429, value_431, value_433))
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_409, value_410, value_411, value_412, value_413, value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = _Cell(value_459)
                _stmt_stack[-1].append(value_460)
                value_461 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_408, value_460)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_462 = local_t2p_l1255_7c2e749da2_7.get()
                        local_t2p_l1282_a3c76ab328_462 = value_462
                        _roots.scopes[-1].append(local_t2p_l1282_a3c76ab328_462)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_464 = "persist"
                        value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_464,))
                        local_t2p_l1283_c52587626a_465 = value_465
                        _roots.scopes[-1].append(local_t2p_l1283_c52587626a_465)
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
                                    value_467 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_467)
                                    local_t2p_l1284_8eb395771a_467 = value_467
                                    _roots.scopes[-1].append(local_t2p_l1284_8eb395771a_467)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_469 = local_t2p_l1284_8eb395771a_467
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell("setOptions")
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = _Cell("setOptions")
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = _Cell("")
                                    _stmt_stack[-1].append(value_474)
                                    value_475 = _Cell(False)
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = _Cell(True)
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = local_t2p_l1256_db7b8302ba_11.get()
                                    _stmt_stack[-1].append(value_477)
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = local_t2p_l1260_54ede439a7_27
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    def value_481(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_b56146671f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_482 = capture0.get()
                                            value_483 = _Cell(value_482)
                                            value_484 = capture1.get()
                                            value_485 = _Cell(value_484)
                                            return value_481(value_483, value_485)
                                        return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_b56146671f, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_b56146671f), (state, capture0, capture1,))
                                    value_486 = _roots.keep(value_481(value_478, value_480))
                                    value_487 = _Cell(value_486)
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_472, value_473, value_474, value_475, value_476, value_487)
                                    _stmt_stack[-1].append(value_488)
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_470, value_471, value_489)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_491 = local_t2p_l1284_8eb395771a_467
                                    value_492 = _Cell(value_491)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = _Cell("clearStorage")
                                    _stmt_stack[-1].append(value_493)
                                    value_494 = _Cell("clearStorage")
                                    _stmt_stack[-1].append(value_494)
                                    value_495 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = _Cell("")
                                    _stmt_stack[-1].append(value_496)
                                    value_497 = _Cell(False)
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = _Cell(True)
                                    _stmt_stack[-1].append(value_498)
                                    value_499 = local_t2p_l1256_db7b8302ba_11.get()
                                    _stmt_stack[-1].append(value_499)
                                    value_500 = _Cell(value_499)
                                    _stmt_stack[-1].append(value_500)
                                    value_501 = local_t2p_l1260_54ede439a7_27
                                    value_502 = _Cell(value_501)
                                    _stmt_stack[-1].append(value_502)
                                    def value_503(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_504 = capture0.get()
                                            value_505 = _Cell(value_504)
                                            value_506 = capture1.get()
                                            value_507 = _Cell(value_506)
                                            return value_503(value_505, value_507)
                                        return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e60071d8a4), (state, capture0, capture1,))
                                    value_508 = _roots.keep(value_503(value_500, value_502))
                                    value_509 = _Cell(value_508)
                                    _stmt_stack[-1].append(value_509)
                                    value_510 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_494, value_495, value_496, value_497, value_498, value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = _Cell(value_510)
                                    _stmt_stack[-1].append(value_511)
                                    value_512 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_492, value_493, value_511)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_513 = local_t2p_l1284_8eb395771a_467
                                    value_514 = _Cell(value_513)
                                    _stmt_stack[-1].append(value_514)
                                    value_515 = _Cell("getOptions")
                                    _stmt_stack[-1].append(value_515)
                                    value_516 = _Cell("getOptions")
                                    _stmt_stack[-1].append(value_516)
                                    value_517 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_517)
                                    value_518 = _Cell("")
                                    _stmt_stack[-1].append(value_518)
                                    value_519 = _Cell(False)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = _Cell(True)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = local_t2p_l1256_db7b8302ba_11.get()
                                    _stmt_stack[-1].append(value_521)
                                    value_522 = _Cell(value_521)
                                    _stmt_stack[-1].append(value_522)
                                    def value_523(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_524 = capture0.get()
                                            value_525 = _Cell(value_524)
                                            return value_523(value_525)
                                        return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_d44e1a6104), (state, capture0,))
                                    value_526 = _roots.keep(value_523(value_522))
                                    value_527 = _Cell(value_526)
                                    _stmt_stack[-1].append(value_527)
                                    value_528 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_516, value_517, value_518, value_519, value_520, value_527)
                                    _stmt_stack[-1].append(value_528)
                                    value_529 = _Cell(value_528)
                                    _stmt_stack[-1].append(value_529)
                                    value_530 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_514, value_515, value_529)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_531 = local_t2p_l1284_8eb395771a_467
                                    value_532 = _Cell(value_531)
                                    _stmt_stack[-1].append(value_532)
                                    value_533 = _Cell("rehydrate")
                                    _stmt_stack[-1].append(value_533)
                                    value_534 = _Cell("rehydrate")
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_535)
                                    value_536 = _Cell("")
                                    _stmt_stack[-1].append(value_536)
                                    value_537 = _Cell(False)
                                    _stmt_stack[-1].append(value_537)
                                    value_538 = _Cell(True)
                                    _stmt_stack[-1].append(value_538)
                                    value_539 = local_t2p_l1266_4b898b4f34_51
                                    value_540 = _Cell(value_539)
                                    _stmt_stack[-1].append(value_540)
                                    def value_541(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_c92183240b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_542 = capture0.get()
                                            value_543 = _Cell(value_542)
                                            return value_541(value_543)
                                        return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_c92183240b, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_c92183240b), (state, capture0,))
                                    value_544 = _roots.keep(value_541(value_540))
                                    value_545 = _Cell(value_544)
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_534, value_535, value_536, value_537, value_538, value_545)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _Cell(value_546)
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_532, value_533, value_547)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_549 = local_t2p_l1284_8eb395771a_467
                                    value_550 = _Cell(value_549)
                                    _stmt_stack[-1].append(value_550)
                                    value_551 = _Cell("hasHydrated")
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = _Cell("hasHydrated")
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = _Cell("")
                                    _stmt_stack[-1].append(value_554)
                                    value_555 = _Cell(False)
                                    _stmt_stack[-1].append(value_555)
                                    value_556 = _Cell(True)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = local_t2p_l1257_e4bec27cc2_15
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    def value_559(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_560 = capture0.get()
                                            value_561 = _Cell(value_560)
                                            return value_559(value_561)
                                        return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_6a2d0a9113), (state, capture0,))
                                    value_562 = _roots.keep(value_559(value_558))
                                    value_563 = _Cell(value_562)
                                    _stmt_stack[-1].append(value_563)
                                    value_564 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_552, value_553, value_554, value_555, value_556, value_563)
                                    _stmt_stack[-1].append(value_564)
                                    value_565 = _Cell(value_564)
                                    _stmt_stack[-1].append(value_565)
                                    value_566 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_550, value_551, value_565)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_567 = local_t2p_l1284_8eb395771a_467
                                    value_568 = _Cell(value_567)
                                    _stmt_stack[-1].append(value_568)
                                    value_569 = _Cell("onHydrate")
                                    _stmt_stack[-1].append(value_569)
                                    value_570 = _Cell("onHydrate")
                                    _stmt_stack[-1].append(value_570)
                                    value_571 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_571)
                                    value_572 = _Cell("")
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = _Cell(False)
                                    _stmt_stack[-1].append(value_573)
                                    value_574 = _Cell(True)
                                    _stmt_stack[-1].append(value_574)
                                    value_575 = local_t2p_l1258_ee2b8dadb8_19
                                    value_576 = _Cell(value_575)
                                    _stmt_stack[-1].append(value_576)
                                    def value_577(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_235709b462(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_578 = capture0.get()
                                            value_579 = _Cell(value_578)
                                            return value_577(value_579)
                                        return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_235709b462, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_235709b462), (state, capture0,))
                                    value_580 = _roots.keep(value_577(value_576))
                                    value_581 = _Cell(value_580)
                                    _stmt_stack[-1].append(value_581)
                                    value_582 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_570, value_571, value_572, value_573, value_574, value_581)
                                    _stmt_stack[-1].append(value_582)
                                    value_583 = _Cell(value_582)
                                    _stmt_stack[-1].append(value_583)
                                    value_584 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_568, value_569, value_583)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_585 = local_t2p_l1284_8eb395771a_467
                                    value_586 = _Cell(value_585)
                                    _stmt_stack[-1].append(value_586)
                                    value_587 = _Cell("onFinishHydration")
                                    _stmt_stack[-1].append(value_587)
                                    value_588 = _Cell("onFinishHydration")
                                    _stmt_stack[-1].append(value_588)
                                    value_589 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_589)
                                    value_590 = _Cell("")
                                    _stmt_stack[-1].append(value_590)
                                    value_591 = _Cell(False)
                                    _stmt_stack[-1].append(value_591)
                                    value_592 = _Cell(True)
                                    _stmt_stack[-1].append(value_592)
                                    value_593 = local_t2p_l1259_a8d27df13c_23
                                    value_594 = _Cell(value_593)
                                    _stmt_stack[-1].append(value_594)
                                    def value_595(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_596 = capture0.get()
                                            value_597 = _Cell(value_596)
                                            return value_595(value_597)
                                        return _Function(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0, invoke, clone, state._function_code(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0), (state, capture0,))
                                    value_598 = _roots.keep(value_595(value_594))
                                    value_599 = _Cell(value_598)
                                    _stmt_stack[-1].append(value_599)
                                    value_600 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_588, value_589, value_590, value_591, value_592, value_599)
                                    _stmt_stack[-1].append(value_600)
                                    value_601 = _Cell(value_600)
                                    _stmt_stack[-1].append(value_601)
                                    value_602 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_586, value_587, value_601)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_603 = local_t2p_l1284_8eb395771a_467
                                value_604 = value_603
                            local_t2p_l1285_349f76df3f_604 = value_604
                            _roots.scopes[-1].append(local_t2p_l1285_349f76df3f_604)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_606 = local_t2p_l1282_a3c76ab328_462
                            value_607 = _Cell(value_606)
                            _stmt_stack[-1].append(value_607)
                            value_608 = local_t2p_l1283_c52587626a_465
                            value_609 = _Cell(value_608)
                            _stmt_stack[-1].append(value_609)
                            value_610 = local_t2p_l1285_349f76df3f_604
                            value_611 = _Cell(value_610)
                            _stmt_stack[-1].append(value_611)
                            value_612 = _Cell(True)
                            _stmt_stack[-1].append(value_612)
                            value_613 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_607, value_609, value_611, value_612)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_614 = local_t2p_l1285_349f76df3f_604
                        value_615 = value_614
                    value_616 = _roots.keep(value_615)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_617 = local_t2p_l1266_4b898b4f34_51
                value_618 = _Cell(value_617)
                _stmt_stack[-1].append(value_618)
                value_619 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_618)
                _stmt_stack[-1].append(value_619)
                value_620 = _Cell(value_619)
                _stmt_stack[-1].append(value_620)
                value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_621)
                value_622 = _Cell(value_621)
                _stmt_stack[-1].append(value_622)
                with _roots.heap.scope_context:
                    try:
                        value_623 = _Vector([], 0)
                        local_t2p_l1286_6858a65314_623 = _roots.bind(_Cell(value_623))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_625 = _roots.keep(local_t2p_l1286_6858a65314_623)
                    value_626 = value_625
                value_627 = _Cell(value_626)
                _stmt_stack[-1].append(value_627)
                value_628 = _Cell("hydrate")
                _stmt_stack[-1].append(value_628)
                value_629 = _Cell(True)
                _stmt_stack[-1].append(value_629)
                value_630 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_620, value_622, value_627, value_628, value_629)
                _stmt_stack[-1].append(value_630)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_631 = local_t2p_l1265_ed8f8ec145_47
                        value_632 = _Cell(value_631)
                        _stmt_stack[-1].append(value_632)
                        value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632)
                        _stmt_stack[-1].append(value_633)
                        local_t2p_l1287_6c91ae2312_633 = value_633
                        _roots.scopes[-1].append(local_t2p_l1287_6c91ae2312_633)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_635 = local_t2p_l1287_6c91ae2312_633
                    value_636 = _Cell(value_635)
                    _stmt_stack[-1].append(value_636)
                    value_637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_636)
                    if value_637:
                        value_639 = local_t2p_l1287_6c91ae2312_633
                        value_638 = value_639
                    else:
                        value_640 = local_t2p_l1264_205ab2dc4c_43
                        value_641 = _Cell(value_640)
                        _stmt_stack[-1].append(value_641)
                        value_642 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_641)
                        _stmt_stack[-1].append(value_642)
                        value_638 = value_642
                    value_643 = _roots.keep(value_638)
                raise _Return(value_643)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_644)
                raise _Return(value_644)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, local_t2p_l1432_f66f0d12da_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0fb3d02190 = True
    with state._heap.frame(state, (local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2, local_t2p_l1431_9c67c33386_3, local_t2p_l1432_f66f0d12da_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l1432_f66f0d12da_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l1432_f66f0d12da_4.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell("version")
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_13)
                                value_15 = value_14
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = "number"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_17, value_20)
                                value_22 = value_21
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l1433_0edc1c16a8_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l1433_0edc1c16a8_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l1433_0edc1c16a8_23
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                            if value_27:
                                value_29 = local_t2p_l1432_f66f0d12da_4.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("version")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l1428_22cf8ad1d7_0.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("version")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_33, value_40)
                                value_42 = not (value_41)
                                value_43 = value_42
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                                _stmt_stack[-1].append(value_44)
                                value_28 = value_44
                            else:
                                value_45 = local_t2p_l1433_0edc1c16a8_23
                                value_28 = value_45
                            value_46 = _roots.keep(value_28)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                        if value_48:
                            with _roots.heap.statement_context:
                                value_49 = local_t2p_l1428_22cf8ad1d7_0.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("migrate")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                                if value_56:
                                    with _roots.heap.statement_context:
                                        def value_57():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_58 = True
                                                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _Cell(value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_61 = local_t2p_l1428_22cf8ad1d7_0.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = _Cell(value_61)
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            local_t2p_l1434_1598aff987_63 = value_63
                                                            _roots.scopes[-1].append(local_t2p_l1434_1598aff987_63)
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l1434_1598aff987_63
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = "migrate"
                                                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                                            _stmt_stack[-1].append(value_70)
                                                            local_t2p_l1435_bc94475ec9_70 = value_70
                                                            _roots.scopes[-1].append(local_t2p_l1435_bc94475ec9_70)
                                                        with _roots.heap.statement_context:
                                                            value_72 = local_t2p_l1434_1598aff987_63
                                                            value_73 = _Cell(value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = local_t2p_l1435_bc94475ec9_70
                                                            value_75 = _Cell(value_74)
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            local_t2p_l1436_130cf73c22_76 = value_76
                                                            _roots.scopes[-1].append(local_t2p_l1436_130cf73c22_76)
                                                        value_78 = local_t2p_l1436_130cf73c22_76
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l1434_1598aff987_63
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = local_t2p_l1435_bc94475ec9_70
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_84 = local_t2p_l1432_f66f0d12da_4.get()
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = _Cell(value_84)
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = _Cell("state")
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = _Cell(value_87)
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = local_t2p_l1432_f66f0d12da_4.get()
                                                                _stmt_stack[-1].append(value_89)
                                                                value_90 = _Cell(value_89)
                                                                _stmt_stack[-1].append(value_90)
                                                                value_91 = _Cell("version")
                                                                _stmt_stack[-1].append(value_91)
                                                                value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                                                                _stmt_stack[-1].append(value_92)
                                                                value_93 = _Cell(value_92)
                                                                _stmt_stack[-1].append(value_93)
                                                                value_94 = _roots.keep(_Vector([value_88, value_93], 2))
                                                                local_t2p_l1437_9a268fad33_94 = _roots.bind(_Cell(value_94))
                                                            value_96 = _roots.keep(local_t2p_l1437_9a268fad33_94)
                                                            value_97 = value_96
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = value_99
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _roots.keep(_Vector([value_60, value_101], 2))
                                                    local_t2p_l1438_abc0c0ef06_102 = _roots.bind(_Cell(value_102))
                                                value_104 = _roots.keep(local_t2p_l1438_abc0c0ef06_102)
                                                value_105 = value_104
                                            return value_105
                                        value_106 = _roots.keep(value_57())
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_107)
                                        _stmt_stack[-1].append(value_108)
                                        _roots.operands[0].append(value_108)
                                        return value_108
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_109 = _Cell("console")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                        _stmt_stack[-1].append(value_111)
                                        local_t2p_l1439_1cd52adf1f_111 = value_111
                                        _roots.scopes[-1].append(local_t2p_l1439_1cd52adf1f_111)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = local_t2p_l1439_1cd52adf1f_111
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = "error"
                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        local_t2p_l1440_c582685831_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l1440_c582685831_118)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l1439_1cd52adf1f_111
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l1440_c582685831_118
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                        _stmt_stack[-1].append(value_124)
                                        local_t2p_l1441_1104785d51_124 = value_124
                                        _roots.scopes[-1].append(local_t2p_l1441_1104785d51_124)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_126 = local_t2p_l1441_1104785d51_124
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l1439_1cd52adf1f_111
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l1440_c582685831_118
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_132 = "State loaded from storage couldn't be migrated since no migrate function was provided"
                                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                            value_134 = _Cell(value_133)
                                            value_135 = _Vector([value_134], 1)
                                            local_t2p_l1442_929abd217e_135 = _roots.bind(_Cell(value_135))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_137 = _roots.keep(local_t2p_l1442_929abd217e_135)
                                        value_138 = value_137
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = value_140
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_142 = False
                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l1432_f66f0d12da_4.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = _Cell("state")
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_146, value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _roots.keep(_Vector([value_144, value_149], 2))
                                        local_t2p_l1443_15e02f24ea_150 = _roots.bind(_Cell(value_150))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_152 = _roots.keep(local_t2p_l1443_15e02f24ea_150)
                                    value_153 = value_152
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_154)
                                _stmt_stack[-1].append(value_155)
                                _roots.operands[0].append(value_155)
                                return value_155
                            except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_156 = False
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        with _roots.heap.scope_context:
                            try:
                                value_159 = 0.0
                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_159,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_161)
                            value_162 = value_161
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _roots.keep(_Vector([value_158, value_163], 2))
                        local_t2p_l1444_54e75e0d24_164 = _roots.bind(_Cell(value_164))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_166 = _roots.keep(local_t2p_l1444_54e75e0d24_164)
                    value_167 = value_166
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_168)
                _stmt_stack[-1].append(value_169)
                _roots.operands[0].append(value_169)
                return value_169
            except (_Return, _Thrown) as _stmt_error:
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
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_170)
                return value_170
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920 = False
def fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920(state, local_t2p_l1782_c3dc9bbc4e_0, local_t2p_l1783_c846255eaf_1, local_t2p_l1784_efa9f9f464_2, local_t2p_l1785_f7aec42a27_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920, unit_176a4f69985d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920 = True
    with state._heap.frame(state, (local_t2p_l1782_c3dc9bbc4e_0, local_t2p_l1783_c846255eaf_1, local_t2p_l1784_efa9f9f464_2, local_t2p_l1785_f7aec42a27_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1785_f7aec42a27_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1782_c3dc9bbc4e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1783_c846255eaf_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1785_f7aec42a27_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1785_f7aec42a27_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_902dea70b4(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755 = False
def fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755, unit_cd8f1bf3f4c0
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_6acdea9755 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_8e4e690c31.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58 = False
def fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("subscribeWithSelector")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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
