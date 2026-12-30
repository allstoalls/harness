# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
def fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l13_7c5e0b83ce_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l13_7c5e0b83ce_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_69b2929636(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_69b2929636"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l15_c11a0aeb31_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l15_c11a0aeb31_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l21_5df930dc86_5.get()
                        value_12 = _Cell(value_11)
                        value_13 = local_t2p_l17_abcbcd630c_1.get()
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_12, value_14], 2)
                        local_t2p_l22_ac72df1520_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l22_ac72df1520_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("reducer")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_8, value_10, value_19, value_20, value_21)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7 = False
def fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, local_t2p_l74_dfd2936577_3, local_t2p_l75_8904cfc5f1_4, local_t2p_l76_7abea40ec6_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7, unit_2f2b66fd17c0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7 = True
    with state._heap.frame(state, (local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, local_t2p_l74_dfd2936577_3, local_t2p_l75_8904cfc5f1_4, local_t2p_l76_7abea40ec6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l71_410ee583b3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l72_8a8b358134_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l76_7abea40ec6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l73_0c46b7f83c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l74_dfd2936577_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l76_7abea40ec6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l76_7abea40ec6_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l76_7abea40ec6_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc = False
def fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc(state, local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3, local_t2p_l552_26016538c9_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc = True
    with state._heap.frame(state, (local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3, local_t2p_l552_26016538c9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("parsed")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l553_2a47907632_8 = value_8
                _roots.scopes[-1].append(local_t2p_l553_2a47907632_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l553_2a47907632_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_17():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_18 = _Cell("JSON")
                                                    _stmt_stack[-1].append(value_18)
                                                    value_19 = _Cell(True)
                                                    _stmt_stack[-1].append(value_19)
                                                    value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_18, value_19)
                                                    _stmt_stack[-1].append(value_20)
                                                    local_t2p_l554_0f472eb6b2_20 = value_20
                                                    _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_20)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_22 = local_t2p_l554_0f472eb6b2_20
                                                    value_23 = _Cell(value_22)
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = "parse"
                                                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = _Cell(value_25)
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                                                    _stmt_stack[-1].append(value_27)
                                                    local_t2p_l555_dfdcbc3755_27 = value_27
                                                    _roots.scopes[-1].append(local_t2p_l555_dfdcbc3755_27)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_29 = local_t2p_l554_0f472eb6b2_20
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = local_t2p_l555_dfdcbc3755_27
                                                    value_32 = _Cell(value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                                                    _stmt_stack[-1].append(value_33)
                                                    local_t2p_l556_15b400df29_33 = value_33
                                                    _roots.scopes[-1].append(local_t2p_l556_15b400df29_33)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_35 = local_t2p_l556_15b400df29_33
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = local_t2p_l554_0f472eb6b2_20
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = local_t2p_l555_dfdcbc3755_27
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_41 = local_t2p_l551_4aa9d21e64_3.get()
                                                        value_42 = _Cell(value_41)
                                                        value_43 = _Vector([value_42], 1)
                                                        local_t2p_l557_e2803761bd_43 = _roots.bind(_Cell(value_43))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_45 = _roots.keep(local_t2p_l557_e2803761bd_43)
                                                    value_46 = value_45
                                                value_47 = _Cell(value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = value_48
                                            return value_49
                                        value_50 = _roots.keep(value_17())
                                        local_t2p_l558_a50ee4c0e6_50 = value_50
                                        _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_50)
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = local_t2p_l553_2a47907632_8
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l558_a50ee4c0e6_50
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_53, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = local_t2p_l558_a50ee4c0e6_50
                                    value_58 = value_57
                                value_59 = _roots.keep(value_58)
                    except _Thrown as value_16:
                        if value_16.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l559_2c535902bc_59 = _roots.bind(_Cell(value_16.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_61 = _Cell("console")
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(True)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            local_t2p_l560_5d6fc149fa_63 = value_63
                                            _roots.scopes[-1].append(local_t2p_l560_5d6fc149fa_63)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_65 = local_t2p_l560_5d6fc149fa_63
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = "error"
                                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            local_t2p_l561_b018810c9d_70 = value_70
                                            _roots.scopes[-1].append(local_t2p_l561_b018810c9d_70)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_72 = local_t2p_l560_5d6fc149fa_63
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = local_t2p_l561_b018810c9d_70
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                            _stmt_stack[-1].append(value_76)
                                            local_t2p_l562_5ff29ab6b7_76 = value_76
                                            _roots.scopes[-1].append(local_t2p_l562_5ff29ab6b7_76)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_78 = local_t2p_l562_5ff29ab6b7_76
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = local_t2p_l560_5d6fc149fa_63
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = local_t2p_l561_b018810c9d_70
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        def value_84():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_85 = "[zustand devtools middleware] Could not parse the received json"
                                                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                                    value_87 = _Cell(value_86)
                                                    value_88 = local_t2p_l559_2c535902bc_59.get()
                                                    value_89 = _Cell(value_88)
                                                    value_90 = _Vector([value_87, value_89], 2)
                                                    local_t2p_l563_4270d02cdb_90 = _roots.bind(_Cell(value_90))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_92 = _roots.keep(local_t2p_l563_4270d02cdb_90)
                                                value_93 = value_92
                                            return value_93
                                        value_94 = _roots.keep(value_84())
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = value_96
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_16:
                    value_15 = value_16
                if not isinstance(value_15, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_15):
                            pass
                    except BaseException as value_16:
                        value_15 = value_16
                if value_15 is not None:
                    raise value_15
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l553_2a47907632_8
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    try:
                        value_102 = 0.0
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_102,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_101, value_106)
                value_108 = not (value_107)
                value_109 = value_108
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                if value_112:
                    _stmt_stack.append([])
                    try:
                        value_113 = local_t2p_l552_26016538c9_4.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l553_2a47907632_8
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _roots.keep(_Vector([value_120], 1))
                                local_t2p_l564_efa1141083_121 = _roots.bind(_Cell(value_121))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l564_efa1141083_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("f")
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(True)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_114, value_116, value_125, value_126, value_127)
                        _stmt_stack[-1].append(value_128)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_129)
                raise _Return(value_129)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257 = False
def fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257, unit_66cd12e18018, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257 = True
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
                value_7 = local_t2p_l639_d53044111a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l640_85f8367caa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l642_998f1173c8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f = False
def fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f(state, local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, local_t2p_l908_7db36b2428_2, local_t2p_l909_909fbe256a_3, local_t2p_l910_a5cac83124_4, local_t2p_l911_219720eed0_5, local_t2p_l912_0f23a44815_6, local_t2p_l913_fad8ad5d81_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f, unit_66cd12e18018
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f = True
    with state._heap.frame(state, (local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, local_t2p_l908_7db36b2428_2, local_t2p_l909_909fbe256a_3, local_t2p_l910_a5cac83124_4, local_t2p_l911_219720eed0_5, local_t2p_l912_0f23a44815_6, local_t2p_l913_fad8ad5d81_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l906_90092b2cc7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l907_a3437a993c_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l908_7db36b2428_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l909_909fbe256a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l913_fad8ad5d81_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l910_a5cac83124_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l911_219720eed0_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13 = False
def fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13(state, local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2, local_t2p_l1059_28710943fe_3, local_t2p_l1060_b52a25be5c_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13, unit_071eec8ac670, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13 = True
    with state._heap.frame(state, (local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2, local_t2p_l1059_28710943fe_3, local_t2p_l1060_b52a25be5c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1056_07a6cac437_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1060_b52a25be5c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1057_38a370793d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1058_45c2ad1b1e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1060_b52a25be5c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c = False
def fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c(state, local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5, local_t2p_l1067_c3e4b71e2a_6, local_t2p_l1068_9c6f4a6a20_7, local_t2p_l1069_35e641afb9_8, local_t2p_l1070_222e61ecf2_9, local_t2p_l1071_f0f9021633_10, local_t2p_l1072_381d99d455_11, local_t2p_l1073_d3f4cd62d8_12):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c, unit_071eec8ac670, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5e223c5a54fc, unit_66cd12e18018, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b37e5fdd30c9, unit_cd8f1bf3f4c0, unit_d6ab9f6c6ccb, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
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
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c = True
    with state._heap.frame(state, (local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5, local_t2p_l1067_c3e4b71e2a_6, local_t2p_l1068_9c6f4a6a20_7, local_t2p_l1069_35e641afb9_8, local_t2p_l1070_222e61ecf2_9, local_t2p_l1071_f0f9021633_10, local_t2p_l1072_381d99d455_11, local_t2p_l1073_d3f4cd62d8_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("_a")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1074_a84142884e_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1074_a84142884e_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1074_a84142884e_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("postRehydrationCallback")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1075_ffeb29e619_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1075_ffeb29e619_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1067_c3e4b71e2a_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                value_32 = not (value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                if value_36:
                    try:
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_37)
                        return value_37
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
                        try:
                            value_38 = False
                            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                            local_t2p_l1076_f52cbb6b74_39 = value_39
                            _roots.scopes[-1].append(local_t2p_l1076_f52cbb6b74_39)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l1064_86bb99a3f7_3.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l1076_f52cbb6b74_39
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_42, value_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = local_t2p_l1076_f52cbb6b74_39
                        value_47 = value_46
                    value_48 = _roots.keep(value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = local_t2p_l1065_b6437e2bdf_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l1077_62f6da52b6_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l1077_62f6da52b6_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l1077_62f6da52b6_51
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = "forEach"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_54, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l1078_67d9741ce8_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l1078_67d9741ce8_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l1077_62f6da52b6_51
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l1078_67d9741ce8_58
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_61, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l1079_9cc8432b89_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l1079_9cc8432b89_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = local_t2p_l1079_9cc8432b89_64
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1077_62f6da52b6_51
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l1078_67d9741ce8_58
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_72 = _Cell("")
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(1.0)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("")
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(False)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(True)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l1062_6b4fc901c6_1.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            def value_79(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_80 = capture0.get()
                                    value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                                    value_82 = _Cell(value_81)
                                    return value_79(value_82)
                                return _Function(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929, invoke, clone, state._function_code(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929), (state, capture0,))
                            value_83 = _roots.keep(value_79(value_78))
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_72, value_73, value_74, value_75, value_76, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_86], 1))
                            local_t2p_l1080_1e6d6bb388_87 = _roots.bind(_Cell(value_87))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_89 = _roots.keep(local_t2p_l1080_1e6d6bb388_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_67, value_69, value_71, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l1075_ffeb29e619_25
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l1063_0832bcb60b_2.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("onRehydrateStorage")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l1081_3a73078b19_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l1081_3a73078b19_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l1074_a84142884e_16
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l1081_3a73078b19_101
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_104, value_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l1081_3a73078b19_101
                                value_109 = value_108
                            value_110 = _roots.keep(value_109)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_111, value_113)
                        value_115 = value_114
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                        if value_118:
                            with _roots.heap.scope_context:
                                try:
                                    value_120 = 0.0
                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_122)
                                value_123 = value_122
                            value_119 = value_123
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l1074_a84142884e_16
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    local_t2p_l1082_f5e6d694dc_126 = value_126
                                    _roots.scopes[-1].append(local_t2p_l1082_f5e6d694dc_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l1082_f5e6d694dc_126
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = "call"
                                    value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_129, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    local_t2p_l1083_5432959034_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l1083_5432959034_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l1082_f5e6d694dc_126
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l1083_5432959034_133
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_136, value_138)
                                    _stmt_stack[-1].append(value_139)
                                    local_t2p_l1084_e30b5e190e_139 = value_139
                                    _roots.scopes[-1].append(local_t2p_l1084_e30b5e190e_139)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_141 = local_t2p_l1084_e30b5e190e_139
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = local_t2p_l1082_f5e6d694dc_126
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l1083_5432959034_133
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_147 = local_t2p_l1063_0832bcb60b_2.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = local_t2p_l1062_6b4fc901c6_1.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _Cell(value_153)
                                        _stmt_stack[-1].append(value_154)
                                        def value_155():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_156 = _Vector([], 0)
                                                    local_t2p_l1085_1218bcd9c5_156 = _roots.bind(_Cell(value_156))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_158 = _roots.keep(local_t2p_l1085_1218bcd9c5_156)
                                                value_159 = value_158
                                            return value_159
                                        value_160 = _roots.keep(value_155())
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = _Cell("get")
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = _Cell(True)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_152, value_154, value_161, value_162, value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _roots.keep(_Vector([value_150, value_165], 2))
                                        local_t2p_l1086_57a3be4a1d_166 = _roots.bind(_Cell(value_166))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_168 = _roots.keep(local_t2p_l1086_57a3be4a1d_166)
                                    value_169 = value_168
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_142, value_144, value_146, value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = value_171
                            value_119 = value_172
                        local_t2p_l1087_3316335c97_172 = value_119
                        _roots.scopes[-1].append(local_t2p_l1087_3316335c97_172)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_174 = local_t2p_l1087_3316335c97_172
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                    if value_176:
                        value_178 = local_t2p_l1087_3316335c97_172
                        value_177 = value_178
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_179 = 0.0
                                value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_181)
                            value_182 = value_181
                        value_177 = value_182
                    value_183 = _roots.keep(value_177)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_184)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_186():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_187 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.get()
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = _Cell(value_187)
                                                            _stmt_stack[-1].append(value_188)
                                                            value_189 = _Cell("toThenable")
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_188, value_189)
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = _Cell(value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_194 = local_t2p_l1067_c3e4b71e2a_6.get()
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = _Cell(value_194)
                                                                            _stmt_stack[-1].append(value_195)
                                                                            value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = _Cell(value_196)
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = _Cell("getItem")
                                                                            _stmt_stack[-1].append(value_198)
                                                                            value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            local_t2p_l1088_6ec90a5108_199 = value_199
                                                                            _roots.scopes[-1].append(local_t2p_l1088_6ec90a5108_199)
                                                                        with _roots.heap.statement_context:
                                                                            value_201 = local_t2p_l1088_6ec90a5108_199
                                                                            value_202 = _Cell(value_201)
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = "bind"
                                                                            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = _Cell(value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_202, value_205)
                                                                            _stmt_stack[-1].append(value_206)
                                                                            local_t2p_l1089_a8052eb324_206 = value_206
                                                                            _roots.scopes[-1].append(local_t2p_l1089_a8052eb324_206)
                                                                        with _roots.heap.statement_context:
                                                                            value_208 = local_t2p_l1088_6ec90a5108_199
                                                                            value_209 = _Cell(value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = local_t2p_l1089_a8052eb324_206
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_209, value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            local_t2p_l1090_04032e6ced_212 = value_212
                                                                            _roots.scopes[-1].append(local_t2p_l1090_04032e6ced_212)
                                                                        value_214 = local_t2p_l1090_04032e6ced_212
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = local_t2p_l1088_6ec90a5108_199
                                                                        value_217 = _Cell(value_216)
                                                                        _stmt_stack[-1].append(value_217)
                                                                        value_218 = local_t2p_l1089_a8052eb324_206
                                                                        value_219 = _Cell(value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_220 = local_t2p_l1067_c3e4b71e2a_6.get()
                                                                                _stmt_stack[-1].append(value_220)
                                                                                value_221 = _Cell(value_220)
                                                                                _stmt_stack[-1].append(value_221)
                                                                                value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                                                                _stmt_stack[-1].append(value_222)
                                                                                value_223 = _Cell(value_222)
                                                                                _stmt_stack[-1].append(value_223)
                                                                                value_224 = _roots.keep(_Vector([value_223], 1))
                                                                                local_t2p_l1091_b2f5ec971b_224 = _roots.bind(_Cell(value_224))
                                                                            value_226 = _roots.keep(local_t2p_l1091_b2f5ec971b_224)
                                                                            value_227 = value_226
                                                                        value_228 = _Cell(value_227)
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_215, value_217, value_219, value_228)
                                                                        _stmt_stack[-1].append(value_229)
                                                                        value_230 = value_229
                                                                    value_231 = _Cell(value_230)
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _roots.keep(_Vector([value_231], 1))
                                                                    local_t2p_l1092_b1d9b8ff39_232 = _roots.bind(_Cell(value_232))
                                                                value_234 = _roots.keep(local_t2p_l1092_b1d9b8ff39_232)
                                                                value_235 = value_234
                                                            value_236 = _Cell(value_235)
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = _Cell("toThenable")
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = _Cell(True)
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_191, value_193, value_236, value_237, value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = _Cell(value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_243 = local_t2p_l1063_0832bcb60b_2.get()
                                                                    _stmt_stack[-1].append(value_243)
                                                                    value_244 = _Cell(value_243)
                                                                    _stmt_stack[-1].append(value_244)
                                                                    value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_244)
                                                                    _stmt_stack[-1].append(value_245)
                                                                    value_246 = _Cell(value_245)
                                                                    _stmt_stack[-1].append(value_246)
                                                                    value_247 = _Cell("name")
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_246, value_247)
                                                                    _stmt_stack[-1].append(value_248)
                                                                    value_249 = _Cell(value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = _roots.keep(_Vector([value_249], 1))
                                                                    local_t2p_l1093_c475a4fb51_250 = _roots.bind(_Cell(value_250))
                                                                value_252 = _roots.keep(local_t2p_l1093_c475a4fb51_250)
                                                                value_253 = value_252
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = _Cell("toThenable(...)")
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = _Cell(True)
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_240, value_242, value_254, value_255, value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            local_t2p_l1094_94c0690383_257 = value_257
                                                            _roots.scopes[-1].append(local_t2p_l1094_94c0690383_257)
                                                        with _roots.heap.statement_context:
                                                            value_259 = local_t2p_l1094_94c0690383_257
                                                            value_260 = _Cell(value_259)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = "then"
                                                            value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = _Cell(value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_260, value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            local_t2p_l1095_baf5403672_264 = value_264
                                                            _roots.scopes[-1].append(local_t2p_l1095_baf5403672_264)
                                                        with _roots.heap.statement_context:
                                                            value_266 = local_t2p_l1094_94c0690383_257
                                                            value_267 = _Cell(value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            value_268 = local_t2p_l1095_baf5403672_264
                                                            value_269 = _Cell(value_268)
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_267, value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            local_t2p_l1096_5d05e007d6_270 = value_270
                                                            _roots.scopes[-1].append(local_t2p_l1096_5d05e007d6_270)
                                                        value_272 = local_t2p_l1096_5d05e007d6_270
                                                        value_273 = _Cell(value_272)
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = local_t2p_l1094_94c0690383_257
                                                        value_275 = _Cell(value_274)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = local_t2p_l1095_baf5403672_264
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_278 = _Cell("")
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = _Cell("")
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = _Cell(False)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = _Cell(True)
                                                                _stmt_stack[-1].append(value_282)
                                                                value_283 = local_t2p_l1063_0832bcb60b_2.get()
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = _Cell(value_283)
                                                                _stmt_stack[-1].append(value_284)
                                                                def value_285(capture0):
                                                                    def invoke(argument1, argument2, argument3, argument4):
                                                                        return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_203825a052(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                    def clone():
                                                                        value_286 = capture0.get()
                                                                        value_287 = _Cell(value_286)
                                                                        return value_285(value_287)
                                                                    return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_203825a052, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_203825a052), (state, capture0,))
                                                                value_288 = _roots.keep(value_285(value_284))
                                                                value_289 = _Cell(value_288)
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_278, value_279, value_280, value_281, value_282, value_289)
                                                                _stmt_stack[-1].append(value_290)
                                                                value_291 = _Cell(value_290)
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = _roots.keep(_Vector([value_291], 1))
                                                                local_t2p_l1097_e0f447ecb2_292 = _roots.bind(_Cell(value_292))
                                                            value_294 = _roots.keep(local_t2p_l1097_e0f447ecb2_292)
                                                            value_295 = value_294
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_273, value_275, value_277, value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = value_297
                                                    local_t2p_l1098_5d247c8d0c_298 = value_298
                                                    _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_298)
                                                _stmt_stack.append([])
                                                try:
                                                    value_300 = local_t2p_l1098_5d247c8d0c_298
                                                    value_301 = _Cell(value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = "then"
                                                    value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_302,))
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_301, value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    local_t2p_l1099_8ad209721c_305 = value_305
                                                    _roots.scopes[-1].append(local_t2p_l1099_8ad209721c_305)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_307 = local_t2p_l1098_5d247c8d0c_298
                                                    value_308 = _Cell(value_307)
                                                    _stmt_stack[-1].append(value_308)
                                                    value_309 = local_t2p_l1099_8ad209721c_305
                                                    value_310 = _Cell(value_309)
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_308, value_310)
                                                    _stmt_stack[-1].append(value_311)
                                                    local_t2p_l1100_f951e1fb31_311 = value_311
                                                    _roots.scopes[-1].append(local_t2p_l1100_f951e1fb31_311)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_313 = local_t2p_l1100_f951e1fb31_311
                                                value_314 = _Cell(value_313)
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = local_t2p_l1098_5d247c8d0c_298
                                                value_316 = _Cell(value_315)
                                                _stmt_stack[-1].append(value_316)
                                                value_317 = local_t2p_l1099_8ad209721c_305
                                                value_318 = _Cell(value_317)
                                                _stmt_stack[-1].append(value_318)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_319 = _Cell("")
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = _Cell("")
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell(False)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(True)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = local_t2p_l1063_0832bcb60b_2.get()
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        def value_326(capture0):
                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                return unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_327 = capture0.get()
                                                                value_328 = _Cell(value_327)
                                                                return value_326(value_328)
                                                            return _Function(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a, invoke, clone, state._function_code(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a), (state, capture0,))
                                                        value_329 = _roots.keep(value_326(value_325))
                                                        value_330 = _Cell(value_329)
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_319, value_320, value_321, value_322, value_323, value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = _Cell(value_331)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _roots.keep(_Vector([value_332], 1))
                                                        local_t2p_l1101_34f40f1705_333 = _roots.bind(_Cell(value_333))
                                                    value_335 = _roots.keep(local_t2p_l1101_34f40f1705_333)
                                                    value_336 = value_335
                                                value_337 = _Cell(value_336)
                                                _stmt_stack[-1].append(value_337)
                                                value_338 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_314, value_316, value_318, value_337)
                                                _stmt_stack[-1].append(value_338)
                                                value_339 = value_338
                                            return value_339
                                        value_340 = _roots.keep(value_186())
                                        local_t2p_l1102_f3c56e2d52_340 = value_340
                                        _roots.scopes[-1].append(local_t2p_l1102_f3c56e2d52_340)
                                    _stmt_stack.append([])
                                    try:
                                        value_342 = local_t2p_l1102_f3c56e2d52_340
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = "then"
                                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell(value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_343, value_346)
                                        _stmt_stack[-1].append(value_347)
                                        local_t2p_l1103_a74c1398dc_347 = value_347
                                        _roots.scopes[-1].append(local_t2p_l1103_a74c1398dc_347)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_349 = local_t2p_l1102_f3c56e2d52_340
                                        value_350 = _Cell(value_349)
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = local_t2p_l1103_a74c1398dc_347
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_350, value_352)
                                        _stmt_stack[-1].append(value_353)
                                        local_t2p_l1104_b2e9ccb814_353 = value_353
                                        _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_353)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_355 = local_t2p_l1104_b2e9ccb814_353
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = local_t2p_l1102_f3c56e2d52_340
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = local_t2p_l1103_a74c1398dc_347
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_361 = _Cell("")
                                            _stmt_stack[-1].append(value_361)
                                            value_362 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = _Cell("")
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _Cell(False)
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = _Cell(True)
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = local_t2p_l1061_5e89641294_0.get()
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = _Cell(value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = local_t2p_l1062_6b4fc901c6_1.get()
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = _Cell(value_368)
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = local_t2p_l1063_0832bcb60b_2.get()
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = _Cell(value_370)
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = local_t2p_l1068_9c6f4a6a20_7.get()
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = local_t2p_l1069_35e641afb9_8.get()
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell(value_374)
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = local_t2p_l1070_222e61ecf2_9.get()
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            def value_378(capture0, capture1, capture2, capture3, capture4, capture5):
                                                def invoke(argument6, argument7, argument8, argument9):
                                                    return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                                def clone():
                                                    value_379 = capture0.get()
                                                    value_380 = _storage._copy_e18b50ad06c684(value_379, True)
                                                    value_381 = _Cell(value_380)
                                                    value_382 = capture1.get()
                                                    value_383 = _storage._copy_e18b50ad06c684(value_382, True)
                                                    value_384 = _Cell(value_383)
                                                    value_385 = capture2.get()
                                                    value_386 = _Cell(value_385)
                                                    value_387 = capture3.get()
                                                    value_388 = _Cell(value_387)
                                                    value_389 = capture4.get()
                                                    value_390 = _Cell(value_389)
                                                    value_391 = capture5.get()
                                                    value_392 = _Cell(value_391)
                                                    return value_378(value_381, value_384, value_386, value_388, value_390, value_392)
                                                return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                            value_393 = _roots.keep(value_378(value_367, value_369, value_371, value_373, value_375, value_377))
                                            value_394 = _Cell(value_393)
                                            _stmt_stack[-1].append(value_394)
                                            value_395 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_361, value_362, value_363, value_364, value_365, value_394)
                                            _stmt_stack[-1].append(value_395)
                                            value_396 = _Cell(value_395)
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = _roots.keep(_Vector([value_396], 1))
                                            local_t2p_l1105_9b84fb5548_397 = _roots.bind(_Cell(value_397))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_399 = _roots.keep(local_t2p_l1105_9b84fb5548_397)
                                        value_400 = value_399
                                    value_401 = _Cell(value_400)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_356, value_358, value_360, value_401)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = value_402
                                local_t2p_l1106_9c8d00aa3c_403 = value_403
                                _roots.scopes[-1].append(local_t2p_l1106_9c8d00aa3c_403)
                            _stmt_stack.append([])
                            try:
                                value_405 = local_t2p_l1106_9c8d00aa3c_403
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = "then"
                                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                                _stmt_stack[-1].append(value_408)
                                value_409 = _Cell(value_408)
                                _stmt_stack[-1].append(value_409)
                                value_410 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_406, value_409)
                                _stmt_stack[-1].append(value_410)
                                local_t2p_l1107_9cec19b6df_410 = value_410
                                _roots.scopes[-1].append(local_t2p_l1107_9cec19b6df_410)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_412 = local_t2p_l1106_9c8d00aa3c_403
                                value_413 = _Cell(value_412)
                                _stmt_stack[-1].append(value_413)
                                value_414 = local_t2p_l1107_9cec19b6df_410
                                value_415 = _Cell(value_414)
                                _stmt_stack[-1].append(value_415)
                                value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_413, value_415)
                                _stmt_stack[-1].append(value_416)
                                local_t2p_l1108_afe448de57_416 = value_416
                                _roots.scopes[-1].append(local_t2p_l1108_afe448de57_416)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_418 = local_t2p_l1108_afe448de57_416
                            value_419 = _Cell(value_418)
                            _stmt_stack[-1].append(value_419)
                            value_420 = local_t2p_l1106_9c8d00aa3c_403
                            value_421 = _Cell(value_420)
                            _stmt_stack[-1].append(value_421)
                            value_422 = local_t2p_l1107_9cec19b6df_410
                            value_423 = _Cell(value_422)
                            _stmt_stack[-1].append(value_423)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_424 = _Cell("")
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _Cell("")
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(False)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell(True)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = local_t2p_l1064_86bb99a3f7_3.get()
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = _Cell(value_429)
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = local_t2p_l1066_a9cef2f0ee_5.get()
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = _Cell(value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = local_t2p_l1070_222e61ecf2_9.get()
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = _Cell(value_433)
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = local_t2p_l1075_ffeb29e619_25
                                    value_436 = _Cell(value_435)
                                    _stmt_stack[-1].append(value_436)
                                    def value_437(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5, argument6, argument7):
                                            return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_436cf39909(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                        def clone():
                                            value_438 = capture0.get()
                                            value_439 = _Cell(value_438)
                                            value_440 = capture1.get()
                                            value_441 = _Cell(value_440)
                                            value_442 = capture2.get()
                                            value_443 = _Cell(value_442)
                                            value_444 = capture3.get()
                                            value_445 = _Cell(value_444)
                                            return value_437(value_439, value_441, value_443, value_445)
                                        return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_436cf39909, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_436cf39909), (state, capture0, capture1, capture2, capture3,))
                                    value_446 = _roots.keep(value_437(value_430, value_432, value_434, value_436))
                                    value_447 = _Cell(value_446)
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_424, value_425, value_426, value_427, value_428, value_447)
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = _roots.keep(_Vector([value_449], 1))
                                    local_t2p_l1109_d7d3661532_450 = _roots.bind(_Cell(value_450))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_452 = _roots.keep(local_t2p_l1109_d7d3661532_450)
                                value_453 = value_452
                            value_454 = _Cell(value_453)
                            _stmt_stack[-1].append(value_454)
                            value_455 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_419, value_421, value_423, value_454)
                            _stmt_stack[-1].append(value_455)
                            value_456 = value_455
                        local_t2p_l1110_fb1984120f_456 = value_456
                        _roots.scopes[-1].append(local_t2p_l1110_fb1984120f_456)
                    _stmt_stack.append([])
                    try:
                        value_458 = local_t2p_l1110_fb1984120f_456
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = "catch"
                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_459, value_462)
                        _stmt_stack[-1].append(value_463)
                        local_t2p_l1111_d7942d751b_463 = value_463
                        _roots.scopes[-1].append(local_t2p_l1111_d7942d751b_463)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_465 = local_t2p_l1110_fb1984120f_456
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = local_t2p_l1111_d7942d751b_463
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_466, value_468)
                        _stmt_stack[-1].append(value_469)
                        local_t2p_l1112_37cf3d75dc_469 = value_469
                        _roots.scopes[-1].append(local_t2p_l1112_37cf3d75dc_469)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_471 = local_t2p_l1112_37cf3d75dc_469
                    value_472 = _Cell(value_471)
                    _stmt_stack[-1].append(value_472)
                    value_473 = local_t2p_l1110_fb1984120f_456
                    value_474 = _Cell(value_473)
                    _stmt_stack[-1].append(value_474)
                    value_475 = local_t2p_l1111_d7942d751b_463
                    value_476 = _Cell(value_475)
                    _stmt_stack[-1].append(value_476)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_477 = _Cell("")
                            _stmt_stack[-1].append(value_477)
                            value_478 = _Cell(1.0)
                            _stmt_stack[-1].append(value_478)
                            value_479 = _Cell("")
                            _stmt_stack[-1].append(value_479)
                            value_480 = _Cell(False)
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell(True)
                            _stmt_stack[-1].append(value_481)
                            value_482 = local_t2p_l1075_ffeb29e619_25
                            value_483 = _Cell(value_482)
                            _stmt_stack[-1].append(value_483)
                            def value_484(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_485 = capture0.get()
                                    value_486 = _Cell(value_485)
                                    return value_484(value_486)
                                return _Function(fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13), (state, capture0,))
                            value_487 = _roots.keep(value_484(value_483))
                            value_488 = _Cell(value_487)
                            _stmt_stack[-1].append(value_488)
                            value_489 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_477, value_478, value_479, value_480, value_481, value_488)
                            _stmt_stack[-1].append(value_489)
                            value_490 = _Cell(value_489)
                            _stmt_stack[-1].append(value_490)
                            value_491 = _roots.keep(_Vector([value_490], 1))
                            local_t2p_l1113_b2a2107126_491 = _roots.bind(_Cell(value_491))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_493 = _roots.keep(local_t2p_l1113_b2a2107126_491)
                        value_494 = value_493
                    value_495 = _Cell(value_494)
                    _stmt_stack[-1].append(value_495)
                    value_496 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_472, value_474, value_476, value_495)
                    _stmt_stack[-1].append(value_496)
                    value_497 = value_496
                _roots.operands[0].append(value_497)
                return value_497
            try:
                value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_498)
                return value_498
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251(state, local_t2p_l1128_a1f5f07b7e_0, local_t2p_l1129_24b8944fa4_1, local_t2p_l1130_1245eab668_2, local_t2p_l1131_ecf8788dfa_3, local_t2p_l1132_4570ac54ee_4, local_t2p_l1133_0ef4a9882e_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251 = True
    with state._heap.frame(state, (local_t2p_l1128_a1f5f07b7e_0, local_t2p_l1129_24b8944fa4_1, local_t2p_l1130_1245eab668_2, local_t2p_l1131_ecf8788dfa_3, local_t2p_l1132_4570ac54ee_4, local_t2p_l1133_0ef4a9882e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_7)
                                    local_t2p_l1134_0760a10d62_7 = value_7
                                    _roots.scopes[-1].append(local_t2p_l1134_0760a10d62_7)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l1134_0760a10d62_7
                                    value_10 = _Cell(value_9)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = local_t2p_l1128_a1f5f07b7e_0.get()
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_10, value_14)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l1134_0760a10d62_7
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = local_t2p_l1133_0ef4a9882e_5.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_17, value_19)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_21 = local_t2p_l1134_0760a10d62_7
                                value_22 = value_21
                            local_t2p_l1135_2adecf0759_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l1135_2adecf0759_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l1128_a1f5f07b7e_0.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1135_2adecf0759_22
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_25, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = local_t2p_l1135_2adecf0759_22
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
                value_32 = local_t2p_l1133_0ef4a9882e_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("getStorage")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                if value_37:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_38 = local_t2p_l1133_0ef4a9882e_5.get()
                                            local_t2p_l1136_47c7ec5d96_38 = value_38
                                            _roots.scopes[-1].append(local_t2p_l1136_47c7ec5d96_38)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l1136_47c7ec5d96_38
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = "getStorage"
                                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            local_t2p_l1137_12b0df9f81_45 = value_45
                                            _roots.scopes[-1].append(local_t2p_l1137_12b0df9f81_45)
                                        with _roots.heap.statement_context:
                                            value_47 = local_t2p_l1136_47c7ec5d96_38
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = local_t2p_l1137_12b0df9f81_45
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            local_t2p_l1138_803c20f5a9_51 = value_51
                                            _roots.scopes[-1].append(local_t2p_l1138_803c20f5a9_51)
                                        value_53 = local_t2p_l1138_803c20f5a9_51
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l1136_47c7ec5d96_38
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l1137_12b0df9f81_45
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        def value_59():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_60 = _Vector([], 0)
                                                    local_t2p_l1139_adc0719576_60 = _roots.bind(_Cell(value_60))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_62 = _roots.keep(local_t2p_l1139_adc0719576_60)
                                                value_63 = value_62
                                            return value_63
                                        value_64 = _roots.keep(value_59())
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = value_66
                                    local_t2p_l1140_d1dba124eb_67 = value_67
                                    _roots.scopes[-1].append(local_t2p_l1140_d1dba124eb_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l1129_24b8944fa4_1.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l1140_d1dba124eb_67
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_70, value_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_74 = local_t2p_l1140_d1dba124eb_67
                                value_75 = value_74
                            value_76 = _roots.keep(value_75)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_77)
                return value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc = False
def fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc(state, local_t2p_l1349_ff749b0420_0, local_t2p_l1350_ddfdc68450_1, local_t2p_l1351_23c3010850_2, local_t2p_l1352_e7558644dc_3, local_t2p_l1353_bd557e7b70_4, local_t2p_l1354_a2d2b0bb8e_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc, unit_232313f05355, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc = True
    with state._heap.frame(state, (local_t2p_l1349_ff749b0420_0, local_t2p_l1350_ddfdc68450_1, local_t2p_l1351_23c3010850_2, local_t2p_l1352_e7558644dc_3, local_t2p_l1353_bd557e7b70_4, local_t2p_l1354_a2d2b0bb8e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("state")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1355_cc238665f7_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1355_cc238665f7_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1355_cc238665f7_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1350_ddfdc68450_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1356_f950d85c5f_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1356_f950d85c5f_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1356_f950d85c5f_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "partialize"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1357_64ca0be185_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1356_f950d85c5f_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1357_64ca0be185_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1358_38189c236d_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1358_38189c236d_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l1358_38189c236d_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1356_f950d85c5f_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1357_64ca0be185_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l1359_dba9e304f4_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l1359_dba9e304f4_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l1359_dba9e304f4_36
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l1349_ff749b0420_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = _Vector([], 0)
                                            local_t2p_l1360_d60e91241d_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l1360_d60e91241d_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("get")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_41, value_43, value_48, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_39, value_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = local_t2p_l1359_dba9e304f4_36
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_56], 1))
                            local_t2p_l1361_81e2d0bbaa_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l1361_81e2d0bbaa_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_66 = local_t2p_l1351_23c3010850_2.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l1362_19ec6714a5_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l1362_19ec6714a5_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l1362_19ec6714a5_68
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = "setItem"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l1363_a1cdd80621_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l1363_a1cdd80621_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l1362_19ec6714a5_68
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l1363_a1cdd80621_75
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l1364_02d590daf2_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = local_t2p_l1364_02d590daf2_81
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l1362_19ec6714a5_68
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l1363_a1cdd80621_75
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l1350_ddfdc68450_1.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell("name")
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_96 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_96)
                                    local_t2p_l1365_b7974e2deb_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l1365_b7974e2deb_96
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("state")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l1355_cc238665f7_9
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_99, value_100, value_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l1365_b7974e2deb_96
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("version")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l1350_ddfdc68450_1.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell("version")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_112, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_107, value_108, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_117 = local_t2p_l1365_b7974e2deb_96
                                value_118 = value_117
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _roots.keep(_Vector([value_95, value_119], 2))
                            local_t2p_l1366_2ccc6e7158_120 = _roots.bind(_Cell(value_120))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = _roots.keep(local_t2p_l1366_2ccc6e7158_120)
                        value_123 = value_122
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = value_125
                _roots.operands[0].append(value_126)
                return value_126
            except (_Return, _Thrown) as _stmt_error:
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
                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_127)
                return value_127
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989(state, local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, local_t2p_l1529_2cdfe32e2a_2, local_t2p_l1530_bff00b1b89_3, local_t2p_l1531_b5bcb4915c_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989 = True
    with state._heap.frame(state, (local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, local_t2p_l1529_2cdfe32e2a_2, local_t2p_l1530_bff00b1b89_3, local_t2p_l1531_b5bcb4915c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1527_b5c3df7bb0_0.get()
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
                    value_22 = local_t2p_l1527_b5c3df7bb0_0.get()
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
                            value_33 = local_t2p_l1531_b5bcb4915c_4.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_32, value_34], 2))
                            local_t2p_l1532_3de3f6f628_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1532_3de3f6f628_35)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0(state, local_t2p_l1618_0b7ee226e5_0, local_t2p_l1619_815cffc3c1_1, local_t2p_l1620_77574b5ffb_2, local_t2p_l1621_5eca5aa561_3, local_t2p_l1622_fa4d1e5576_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0 = True
    with state._heap.frame(state, (local_t2p_l1618_0b7ee226e5_0, local_t2p_l1619_815cffc3c1_1, local_t2p_l1620_77574b5ffb_2, local_t2p_l1621_5eca5aa561_3, local_t2p_l1622_fa4d1e5576_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1619_815cffc3c1_1.get()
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
                            value_22 = local_t2p_l1619_815cffc3c1_1.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l1623_8aa01d5e3c_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l1623_8aa01d5e3c_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l1623_8aa01d5e3c_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = "removeItem"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                            _stmt_stack[-1].append(value_31)
                            local_t2p_l1624_6b6b94acf3_31 = value_31
                            _roots.scopes[-1].append(local_t2p_l1624_6b6b94acf3_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1623_8aa01d5e3c_24
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1624_6b6b94acf3_31
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l1625_475a7b3033_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l1625_475a7b3033_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = local_t2p_l1625_475a7b3033_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1623_8aa01d5e3c_24
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1624_6b6b94acf3_31
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l1618_0b7ee226e5_0.get()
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
                                local_t2p_l1626_4b7331ba58_52 = _roots.bind(_Cell(value_52))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = _roots.keep(local_t2p_l1626_4b7331ba58_52)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01 = False
def fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01(state, local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1, local_t2p_l1716_01c8f5e0f8_2, local_t2p_l1717_aa343da678_3, local_t2p_l1718_b778939fb9_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01, unit_958813c7e5b7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01 = True
    with state._heap.frame(state, (local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1, local_t2p_l1716_01c8f5e0f8_2, local_t2p_l1717_aa343da678_3, local_t2p_l1718_b778939fb9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1714_0656b8ade9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1718_b778939fb9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1715_87f095d5a5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1716_01c8f5e0f8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1718_b778939fb9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c76005e545(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e = False
def fn____npm_cache_packages_087394cbb9aede56c3_222211751e(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_222211751e"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("persistImpl")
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a = False
def fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a, unit_176a4f69985d
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
