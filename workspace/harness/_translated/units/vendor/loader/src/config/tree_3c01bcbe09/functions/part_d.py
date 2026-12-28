# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa = False
def fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l76_7abea40ec6_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l78_74f2c69a00_4.get()
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l80_57d75c6e32_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l80_57d75c6e32_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l79_e582939d8a_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_96387__ee16a59b35(state, value_8, value_10, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("specifier")
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l77_93acd82ba8_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSet_43925____35645e8224(state, value_22, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("name")
                _stmt_stack[-1].append(value_29)
                value_30 = "ModuleNotFoundError"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineClassField_36099__ea2c7fa88b(state, value_28, value_29, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("code")
                _stmt_stack[-1].append(value_36)
                value_37 = "ERR_MODULE_NOT_FOUND"
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineClassField_36099__ea2c7fa88b(state, value_35, value_36, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16 = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16 = True
    with state._heap.frame(state, (local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l91_73f9084c56_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_4, value_5)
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
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l106_ce297db04e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_4, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e21a94c93 = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l205_1523613f66_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l206_5d7f623191_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l207_f203ca8f52_8 = value_8
                _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l207_f203ca8f52_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l204_5d2babe075_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            def value_16(capture0):
                                def invoke(argument1):
                                    return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c(state, capture0, _Cell(argument1))
                                def clone():
                                    value_17 = capture0.get()
                                    value_18 = _Cell(value_17)
                                    return value_16(value_18)
                                return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42c28a725c), (state, capture0,))
                            value_19 = _roots.keep(value_16(value_15))
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_13, value_20)
                            _stmt_stack[-1].append(value_21)
                            raise _Return(value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l208_22c452a454_21 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l207_f203ca8f52_8
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l208_22c452a454_21.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_24, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l207_f203ca8f52_8
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    raise _Return(value_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef = True
    with state._heap.frame(state, (local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("parts")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l234_99f8724dff_6 = value_6
                _roots.scopes[-1].append(local_t2p_l234_99f8724dff_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = _Cell("tree")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l235_26c22d455c_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("final")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l236_fe30b3e5b5_14 = value_14
                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("entry")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l237_c486ecb3d7_18 = value_18
                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l234_99f8724dff_6
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l233_e0ea624ee3_2.get()
                        local_t2p_l238_82cc8a8f4f_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l238_82cc8a8f4f_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "split"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l239_4a1fc9c484_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l238_82cc8a8f4f_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l239_4a1fc9c484_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l240_b2de68daa3_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l240_b2de68daa3_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l238_82cc8a8f4f_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l239_4a1fc9c484_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l231_a364d5672e_0.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("EntryTree")
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("sep")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _roots.keep(_Vector([value_50], 1))
                            local_t2p_l241_ea025e53d8_51 = _roots.bind(_Cell(value_51))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l241_ea025e53d8_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_38, value_40, value_42, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l235_26c22d455c_10.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l232_30d45adcf1_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l236_fe30b3e5b5_14
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l234_99f8724dff_6
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l242_b6edf2537f_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l242_b6edf2537f_69
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = "pop"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_73,))
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_72, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l243_ca8ea9adc4_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l242_b6edf2537f_69
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l243_ca8ea9adc4_76
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_79, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l244_a1c0e986e2_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = local_t2p_l244_a1c0e986e2_82
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l242_b6edf2537f_69
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l243_ca8ea9adc4_76
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    with _roots.heap.scope_context:
                        try:
                            value_90 = _Vector([], 0)
                            local_t2p_l245_2dbae27358_90 = _roots.bind(_Cell(value_90))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l245_2dbae27358_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_85, value_87, value_89, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_97)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l234_99f8724dff_6
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_280231____32caae7672(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l246_0cb76d6b74_103 = _roots.bind(_Cell(value_103))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l246_0cb76d6b74_103.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(0.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_106, value_107)
                        local_t2p_l247_8ba40fafca_108 = value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_110 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_112 = local_t2p_l247_8ba40fafca_108
                                            value_113 = value_112 >= 0.0
                                            value_114 = value_113
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_114:
                                            break
                                        try:
                                            def value_115():
                                                nonlocal local_t2p_l247_8ba40fafca_108
                                                _stmt_stack.append([])
                                                try:
                                                    value_116 = local_t2p_l246_0cb76d6b74_103.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = local_t2p_l247_8ba40fafca_108
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfAt_285072____8b648fea1d(state, value_117, value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToStringChecked_132817__af5e2a46aa(state, value_121)
                                                    local_t2p_l248_babe08786a_122 = value_122
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_124 = local_t2p_l235_26c22d455c_10.get()
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = _Cell(value_124)
                                                                        _stmt_stack[-1].append(value_125)
                                                                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = _Cell(value_126)
                                                                        _stmt_stack[-1].append(value_127)
                                                                        value_128 = _Cell("store")
                                                                        _stmt_stack[-1].append(value_128)
                                                                        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_127, value_128)
                                                                        _stmt_stack[-1].append(value_129)
                                                                        value_130 = _Cell(value_129)
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = local_t2p_l248_babe08786a_122
                                                                        value_132 = value_131
                                                                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_132,))
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_130, value_134)
                                                                        _stmt_stack[-1].append(value_135)
                                                                        local_t2p_l249_fdaedc4341_135 = value_135
                                                                        _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_135)
                                                                    value_137 = local_t2p_l249_fdaedc4341_135
                                                                    value_138 = value_137.tag
                                                                    value_139 = value_138 == 0
                                                                    value_140 = value_139
                                                                    if not value_139:
                                                                        value_141 = local_t2p_l249_fdaedc4341_135
                                                                        value_142 = value_141.tag
                                                                        value_143 = value_142 == 1
                                                                        value_140 = value_143
                                                                    if value_140:
                                                                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_144 = value_145
                                                                    else:
                                                                        value_146 = local_t2p_l249_fdaedc4341_135
                                                                        value_147 = _Cell(value_146)
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = _Cell("subtree")
                                                                        _stmt_stack[-1].append(value_148)
                                                                        value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_147, value_148)
                                                                        _stmt_stack[-1].append(value_149)
                                                                        value_144 = value_149
                                                                    value_150 = _roots.keep(value_144)
                                                                local_t2p_l250_56655f14ae_150 = value_150
                                                                _roots.scopes[-1].append(local_t2p_l250_56655f14ae_150)
                                                            with _roots.heap.statement_context:
                                                                value_152 = local_t2p_l235_26c22d455c_10.get()
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = local_t2p_l250_56655f14ae_150
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_153, value_155)
                                                            value_157 = local_t2p_l250_56655f14ae_150
                                                            value_158 = value_157
                                                        value_159 = _roots.keep(value_158)
                                                with _roots.heap.statement_context:
                                                    value_160 = local_t2p_l235_26c22d455c_10.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_163)
                                                    value_165 = not (value_164)
                                                    value_166 = value_165
                                                    value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_166,))
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _Cell(value_167)
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_168)
                                                    if value_169:
                                                        with _roots.heap.statement_context:
                                                            value_170 = _Cell("Error")
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = _Cell(True)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_170, value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_174 = "cannot resolve entry "
                                                                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_174,))
                                                                    _stmt_stack[-1].append(value_175)
                                                                    value_176 = _Cell(value_175)
                                                                    _stmt_stack[-1].append(value_176)
                                                                    value_177 = local_t2p_l233_e0ea624ee3_2.get()
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = _Cell(value_177)
                                                                    _stmt_stack[-1].append(value_178)
                                                                    value_179 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_178)
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = _Cell(value_179)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = ""
                                                                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_181,))
                                                                    _stmt_stack[-1].append(value_182)
                                                                    value_183 = _Cell(value_182)
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_180, value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    value_185 = _Cell(value_184)
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_176, value_185)
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _roots.keep(_Vector([value_187], 1))
                                                                    local_t2p_l251_ee109d0e5e_188 = _roots.bind(_Cell(value_188))
                                                                value_190 = _roots.keep(local_t2p_l251_ee109d0e5e_188)
                                                                value_191 = value_190
                                                            value_192 = _Cell(value_191)
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_173, value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            raise _Thrown("_exception_1aae260824799b", value_193, True)
                                                    else:
                                                        pass
                                            value_115()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_194():
                                                nonlocal local_t2p_l247_8ba40fafca_108
                                                _stmt_stack.append([])
                                                try:
                                                    value_195 = local_t2p_l246_0cb76d6b74_103.get()
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = local_t2p_l247_8ba40fafca_108
                                                    value_198 = value_197 + 1.0
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_283545____01d2c89fb4(state, value_196, value_199)
                                                    local_t2p_l247_8ba40fafca_108 = value_200
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_194()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_111:
                                if value_111.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l252_8ef0626be3_200 = _roots.bind(_Cell(value_111.value))
                                        with _roots.heap.statement_context:
                                            value_202 = None
                                            try:
                                                try:
                                                    def value_204():
                                                        nonlocal local_t2p_l247_8ba40fafca_108
                                                        with _roots.heap.statement_context:
                                                            value_205 = local_t2p_l246_0cb76d6b74_103.get()
                                                            _stmt_stack[-1].append(value_205)
                                                            value_206 = _Cell(value_205)
                                                            _stmt_stack[-1].append(value_206)
                                                            value_207 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_206)
                                                    value_204()
                                                except _Thrown as value_203:
                                                    if value_203.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l253_976a7ba71d_207 = _roots.bind(_Cell(value_203.value))
                                                    else:
                                                        raise
                                            except BaseException as value_203:
                                                value_202 = value_203
                                            if not isinstance(value_202, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_202):
                                                        pass
                                                except BaseException as value_203:
                                                    value_202 = value_203
                                            if value_202 is not None:
                                                raise value_202
                                        _stmt_stack.append([])
                                        try:
                                            value_209 = local_t2p_l252_8ef0626be3_200.get()
                                            _stmt_stack[-1].append(value_209)
                                            raise _Thrown("_exception_1aae260824799b", value_209, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_111:
                            value_110 = value_111
                        if not isinstance(value_110, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_110):
                                    _stmt_stack.append([])
                                    try:
                                        value_210 = local_t2p_l246_0cb76d6b74_103.get()
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfClose_282693____dff4cba5e0(state, value_211)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_111:
                                value_110 = value_111
                        if value_110 is not None:
                            raise value_110
            _stmt_stack.append([])
            try:
                value_213 = local_t2p_l237_c486ecb3d7_18
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = local_t2p_l235_26c22d455c_10.get()
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell("store")
                _stmt_stack[-1].append(value_219)
                value_220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_218, value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = local_t2p_l236_fe30b3e5b5_14
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_221, value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_227)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_229 = local_t2p_l237_c486ecb3d7_18
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_232)
                value_234 = not (value_233)
                value_235 = value_234
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_235,))
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_237)
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_239 = _Cell("Error")
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(True)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_239, value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_243 = "cannot resolve entry "
                                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_243,))
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = local_t2p_l233_e0ea624ee3_2.get()
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_247)
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = ""
                                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_250,))
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_249, value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_245, value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = _roots.keep(_Vector([value_256], 1))
                                local_t2p_l254_9eb1c5a67d_257 = _roots.bind(_Cell(value_257))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = _roots.keep(local_t2p_l254_9eb1c5a67d_257)
                            value_260 = value_259
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_242, value_261)
                        _stmt_stack[-1].append(value_262)
                        raise _Thrown("_exception_1aae260824799b", value_262, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_263 = local_t2p_l237_c486ecb3d7_18
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                _stmt_stack[-1].append(value_265)
                raise _Return(value_265)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_266)
                raise _Return(value_266)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2, unit_11f35dc89608, unit_76d469c7caf5, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_738e5470c2 = True
    with state._heap.frame(state, (local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l474_1c07885d0b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l474_1c07885d0b_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l473_c953517ffb_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba), (state, capture0,))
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
                        value_18 = local_t2p_l474_1c07885d0b_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l473_c953517ffb_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf(state, local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf, unit_285ef597c7ac, unit_940be905919c, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf = True
    with state._heap.frame(state, (local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l519_8cffd8b1b1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l519_8cffd8b1b1_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l518_0660c091ee_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728), (state, capture0,))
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
                        value_18 = local_t2p_l519_8cffd8b1b1_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l518_0660c091ee_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e(state, local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e = True
    with state._heap.frame(state, (local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l521_fb7dbd9e24_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l521_fb7dbd9e24_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("parent_6342")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("undefined")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_9, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l521_fb7dbd9e24_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l520_24a0ed1c81_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_f2d47349cf), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396(state, local_t2p_l546_a6850d7b55_0, local_t2p_l547_9596fa1b52_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396, unit_3e7029cebb62, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396 = True
    with state._heap.frame(state, (local_t2p_l546_a6850d7b55_0, local_t2p_l547_9596fa1b52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l547_9596fa1b52_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("source_6432")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l547_9596fa1b52_1.get()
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
                value_11 = local_t2p_l547_9596fa1b52_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l546_a6850d7b55_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1(state, local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1, unit_1aaeea0ca1e1, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1 = True
    with state._heap.frame(state, (local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l553_2a47907632_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l553_2a47907632_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l554_0f472eb6b2_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l554_0f472eb6b2_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l554_0f472eb6b2_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolve"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l555_dfdcbc3755_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l555_dfdcbc3755_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l554_0f472eb6b2_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l555_dfdcbc3755_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l556_15b400df29_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l556_15b400df29_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l556_15b400df29_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l554_0f472eb6b2_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l555_dfdcbc3755_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l553_2a47907632_1.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("id_6286")
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l557_e2803761bd_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l557_e2803761bd_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_23, value_25, value_27, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l553_2a47907632_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l552_26016538c9_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c(state, capture0, _Cell(argument1))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c), (state, capture0,))
                value_49 = _roots.keep(value_46(value_45))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_50)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb(state, local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b871d4fecb = True
    with state._heap.frame(state, (local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l565_579a05e406_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("parent_6342")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l565_579a05e406_1.get()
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
                value_11 = local_t2p_l565_579a05e406_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l564_efa1141083_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531(state, local_t2p_l623_9ee99d117b_0, local_t2p_l624_a8286437f2_1, local_t2p_l625_0c37b66775_2, local_t2p_l626_61cc1c48af_3, local_t2p_l627_ec02110cf1_4, local_t2p_l628_7e537a3793_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531 = True
    with state._heap.frame(state, (local_t2p_l623_9ee99d117b_0, local_t2p_l624_a8286437f2_1, local_t2p_l625_0c37b66775_2, local_t2p_l626_61cc1c48af_3, local_t2p_l627_ec02110cf1_4, local_t2p_l628_7e537a3793_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l628_7e537a3793_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l628_7e537a3793_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, local_t2p_l689_b1b645e8d3_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793, unit_940be905919c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793 = True
    with state._heap.frame(state, (local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, local_t2p_l689_b1b645e8d3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l689_b1b645e8d3_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l684_6b13b4dad6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l685_bed57af6b0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l686_92366ffb5a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l687_bc56bf406b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l688_493fa9e565_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_1aae260824799b(value_20, True)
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
                    return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d), (state, capture0, capture1, capture2, capture3, capture4,))
                value_31 = _roots.keep(value_19(value_10, value_12, value_14, value_16, value_18))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_8, value_32, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c(state, local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3, local_t2p_l719_923b901014_4, local_t2p_l720_5eb1284116_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_11ed065d1c = True
    with state._heap.frame(state, (local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3, local_t2p_l719_923b901014_4, local_t2p_l720_5eb1284116_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l720_5eb1284116_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("error_9637")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l720_5eb1284116_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_8, value_9, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l720_5eb1284116_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l715_cfe8407563_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l716_627dc18c6e_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l717_52e2ccf3b4_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l718_7619bdef54_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l719_923b901014_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_1aae260824799b(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture3.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        return value_27(value_30, value_32, value_34, value_36, value_38)
                    return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe), (state, capture0, capture1, capture2, capture3, capture4,))
                value_39 = _roots.keep(value_27(value_18, value_20, value_22, value_24, value_26))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_40)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494 = False
def fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494(state, local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3, local_t2p_l879_00509f165a_4, local_t2p_l880_52670afae0_5, local_t2p_l881_b4a7eb71be_6, local_t2p_l882_9d551eadc5_7, local_t2p_l883_04753322ef_8):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494, unit_015e0cf98f5c, unit_02e8c38ac988, unit_4389df72674e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494 = True
    with state._heap.frame(state, (local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3, local_t2p_l879_00509f165a_4, local_t2p_l880_52670afae0_5, local_t2p_l881_b4a7eb71be_6, local_t2p_l882_9d551eadc5_7, local_t2p_l883_04753322ef_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("notFound")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l884_c044311f5f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l884_c044311f5f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("result")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l885_4a798794b6_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("frames")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l886_1e2d09f06c_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l884_c044311f5f_12
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("vendor_loader_src_config_tree_ts:623")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("parseNotFound")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                def value_30():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_30()
                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda), (state, ))
                value_31 = _roots.keep(value_30())
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_3ebdab37b0(state, value_24, value_25, value_26, value_27, value_28, value_29, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l883_04753322ef_8.get()
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_38], 1)
                        local_t2p_l887_cde8f3ad78_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l887_cde8f3ad78_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("parseNotFound")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_34, value_36, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l884_c044311f5f_12
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_52)
                value_54 = not (value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_55,))
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_57)
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l883_04753322ef_8.get()
                        _stmt_stack[-1].append(value_59)
                        raise _Thrown("_exception_1aae260824799b", value_59, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_60 = local_t2p_l883_04753322ef_8.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l879_00509f165a_4.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_61, value_65)
                        value_67 = not (value_66)
                        value_68 = value_67
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l888_2e85d73c00_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l888_2e85d73c00_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = local_t2p_l888_2e85d73c00_69
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_72)
                    if value_73:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_75 = local_t2p_l878_8a378dbd45_3.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_78)
                                value_80 = not (value_79)
                                value_81 = value_80
                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_81,))
                                _stmt_stack[-1].append(value_82)
                                local_t2p_l889_49782b2e23_82 = value_82
                                _roots.scopes[-1].append(local_t2p_l889_49782b2e23_82)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_84 = local_t2p_l889_49782b2e23_82
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_85)
                            if value_86:
                                value_88 = local_t2p_l889_49782b2e23_82
                                value_87 = value_88
                            else:
                                value_89 = local_t2p_l884_c044311f5f_12
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell("parent")
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_92, value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell("vendor_loader_src_config_tree_ts:1043")
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell("toPath")
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(1.0)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("")
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(True)
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(True)
                                _stmt_stack[-1].append(value_101)
                                def value_102():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_102()
                                    return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_cal_b76d053c33), (state, ))
                                value_103 = _roots.keep(value_102())
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_3ebdab37b0(state, value_96, value_97, value_98, value_99, value_100, value_101, value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_109 = local_t2p_l878_8a378dbd45_3.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _roots.keep(_Vector([value_112], 1))
                                        local_t2p_l890_81eec5714b_113 = _roots.bind(_Cell(value_113))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_115 = _roots.keep(local_t2p_l890_81eec5714b_113)
                                    value_116 = value_115
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell("toPath")
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(True)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_106, value_108, value_117, value_118, value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_95, value_121)
                                value_123 = not (value_122)
                                value_124 = value_123
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_124,))
                                _stmt_stack[-1].append(value_125)
                                value_87 = value_125
                            value_126 = _roots.keep(value_87)
                        value_74 = value_126
                    else:
                        value_127 = local_t2p_l888_2e85d73c00_69
                        value_74 = value_127
                    value_128 = _roots.keep(value_74)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_129)
                if value_130:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l883_04753322ef_8.get()
                        _stmt_stack[-1].append(value_131)
                        raise _Thrown("_exception_1aae260824799b", value_131, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_132 = local_t2p_l885_4a798794b6_16.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("ModuleNotFoundError")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l876_47a0f54ff9_1.get()
                        _stmt_stack[-1].append(value_139)
                        if value_139 is None:
                            raise PortableFault(1, None)
                        value_140 = value_139.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_142 = _Vector([], 0)
                                        local_t2p_l891_d1382abcb2_142 = _roots.bind(_Cell(value_142))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_144 = local_t2p_l891_d1382abcb2_142.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l884_c044311f5f_12
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _Cell("description")
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_148, value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = value_144.capacity
                                        try:
                                            value_144.cells.append(_Cell(value_150))
                                            value_152 = len(value_144.cells)
                                            value_144.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                                            if value_144.capacity != value_151:
                                                value_144.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_153 = _roots.keep(local_t2p_l891_d1382abcb2_142)
                                        value_154 = _Cell(value_153)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = local_t2p_l884_c044311f5f_12
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell("hints")
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_158, value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_286156____6d2f5dbcf9(state, value_154, value_161)
                                    value_163 = _roots.keep(local_t2p_l891_d1382abcb2_142)
                                    value_164 = value_163
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_63846____2787535973(state, value_165)
                                _stmt_stack[-1].append(value_166)
                                local_t2p_l892_9fa616feda_166 = value_166
                                _roots.scopes[-1].append(local_t2p_l892_9fa616feda_166)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_168 = local_t2p_l892_9fa616feda_166
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = "join"
                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_170,))
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_169, value_172)
                                _stmt_stack[-1].append(value_173)
                                local_t2p_l893_e4f1de5e53_173 = value_173
                                _roots.scopes[-1].append(local_t2p_l893_e4f1de5e53_173)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_175 = local_t2p_l892_9fa616feda_166
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = local_t2p_l893_e4f1de5e53_173
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_176, value_178)
                                _stmt_stack[-1].append(value_179)
                                local_t2p_l894_2801a66eb1_179 = value_179
                                _roots.scopes[-1].append(local_t2p_l894_2801a66eb1_179)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_181 = local_t2p_l894_2801a66eb1_179
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l892_9fa616feda_166
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l893_e4f1de5e53_173
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            with _roots.heap.scope_context:
                                try:
                                    value_187 = "\n"
                                    value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_187,))
                                    value_189 = _Cell(value_188)
                                    value_190 = _Vector([value_189], 1)
                                    local_t2p_l895_a5e669fba9_190 = _roots.bind(_Cell(value_190))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_192 = _roots.keep(local_t2p_l895_a5e669fba9_190)
                                value_193 = value_192
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_182, value_184, value_186, value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = value_195
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _roots.keep(_Vector([value_141, value_197], 2))
                        local_t2p_l896_cb333022e9_198 = _roots.bind(_Cell(value_198))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_200 = _roots.keep(local_t2p_l896_cb333022e9_198)
                    value_201 = value_200
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_138, value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_204)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_206 = local_t2p_l886_1e2d09f06c_20.get()
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_208 = local_t2p_l877_419d30831f_2.get()
                                local_t2p_l897_3dd52b6d85_208 = value_208
                                _roots.scopes[-1].append(local_t2p_l897_3dd52b6d85_208)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_210 = local_t2p_l897_3dd52b6d85_208
                            value_211 = value_210.tag
                            value_212 = value_211 == 0
                            value_213 = value_212
                            if not value_212:
                                value_214 = local_t2p_l897_3dd52b6d85_208
                                value_215 = value_214.tag
                                value_216 = value_215 == 1
                                value_213 = value_216
                            if value_213:
                                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_218)
                                value_217 = value_218
                            else:
                                value_219 = local_t2p_l897_3dd52b6d85_208
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                with _roots.heap.scope_context:
                                    try:
                                        value_223 = _Vector([], 0)
                                        local_t2p_l898_3a443874b5_223 = _roots.bind(_Cell(value_223))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_225 = _roots.keep(local_t2p_l898_3a443874b5_223)
                                    value_226 = value_225
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = _Cell("getOuterStack")
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(True)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_220, value_222, value_227, value_228, value_229)
                                _stmt_stack[-1].append(value_230)
                                value_217 = value_230
                            value_231 = _roots.keep(value_217)
                        local_t2p_l899_4fde799f57_231 = value_231
                        _roots.scopes[-1].append(local_t2p_l899_4fde799f57_231)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_233 = local_t2p_l899_4fde799f57_231
                    value_234 = value_233.tag
                    value_235 = value_234 == 0
                    value_236 = value_235
                    if not value_235:
                        value_237 = local_t2p_l899_4fde799f57_231
                        value_238 = value_237.tag
                        value_239 = value_238 == 1
                        value_236 = value_239
                    if value_236:
                        with _roots.heap.scope_context:
                            try:
                                value_241 = _Vector([], 0)
                                local_t2p_l900_89fe1ccc52_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l900_89fe1ccc52_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_63846____2787535973(state, value_245)
                        _stmt_stack[-1].append(value_246)
                        value_240 = value_246
                    else:
                        value_247 = local_t2p_l899_4fde799f57_231
                        value_240 = value_247
                    value_248 = _roots.keep(value_240)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_207, value_249)
            except (_Return, _Thrown) as _stmt_error:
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
                value_251 = local_t2p_l886_1e2d09f06c_20.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell("length")
                _stmt_stack[-1].append(value_255)
                value_256 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_254, value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_257)
                if value_258:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_259 = local_t2p_l885_4a798794b6_16.get()
                                _stmt_stack[-1].append(value_259)
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                                _stmt_stack[-1].append(value_261)
                                local_t2p_l901_5009d65922_261 = value_261
                                _roots.scopes[-1].append(local_t2p_l901_5009d65922_261)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_263 = "stack"
                                value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_263,))
                                local_t2p_l902_a41dcfb6d4_264 = value_264
                                _roots.scopes[-1].append(local_t2p_l902_a41dcfb6d4_264)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_266():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_267 = _Vector([], 0)
                                                        local_t2p_l903_d57d2019b6_267 = _roots.bind(_Cell(value_267))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_269 = local_t2p_l903_d57d2019b6_267.get()
                                                        _stmt_stack[-1].append(value_269)
                                                        value_270 = ""
                                                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_270,))
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = local_t2p_l885_4a798794b6_16.get()
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = _Cell("name")
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_276, value_277)
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = _Cell(value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = _Cell(value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_272, value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = _Cell(value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = ": "
                                                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_284,))
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = _Cell(value_285)
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = local_t2p_l885_4a798794b6_16.get()
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = _Cell(value_287)
                                                        _stmt_stack[-1].append(value_288)
                                                        value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = _Cell(value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = _Cell("message")
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_290, value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _Cell(value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = ""
                                                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_296,))
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_295, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_286, value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        value_302 = _Cell(value_301)
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_283, value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = value_269.capacity
                                                        try:
                                                            value_269.cells.append(_Cell(value_303))
                                                            value_305 = len(value_269.cells)
                                                            value_269.capacity = value_304 if value_305 <= value_304 else max(value_305, max(1, value_304 * 2))
                                                            if value_269.capacity != value_304:
                                                                value_269.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                    with _roots.heap.statement_context:
                                                        value_306 = _roots.keep(local_t2p_l903_d57d2019b6_267)
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = local_t2p_l886_1e2d09f06c_20.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = _Cell(value_308)
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = _Cell(value_310)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_286156____6d2f5dbcf9(state, value_307, value_311)
                                                    value_313 = _roots.keep(local_t2p_l903_d57d2019b6_267)
                                                    value_314 = value_313
                                                return value_314
                                            value_315 = _roots.keep(value_266())
                                            value_316 = _Cell(value_315)
                                            _stmt_stack[-1].append(value_316)
                                            value_317 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_63846____2787535973(state, value_316)
                                            _stmt_stack[-1].append(value_317)
                                            local_t2p_l904_e7b9d7ae21_317 = value_317
                                            _roots.scopes[-1].append(local_t2p_l904_e7b9d7ae21_317)
                                        _stmt_stack.append([])
                                        try:
                                            value_319 = local_t2p_l904_e7b9d7ae21_317
                                            value_320 = _Cell(value_319)
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = "join"
                                            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_321,))
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = _Cell(value_322)
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_320, value_323)
                                            _stmt_stack[-1].append(value_324)
                                            local_t2p_l905_9650a0a178_324 = value_324
                                            _roots.scopes[-1].append(local_t2p_l905_9650a0a178_324)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_326 = local_t2p_l904_e7b9d7ae21_317
                                            value_327 = _Cell(value_326)
                                            _stmt_stack[-1].append(value_327)
                                            value_328 = local_t2p_l905_9650a0a178_324
                                            value_329 = _Cell(value_328)
                                            _stmt_stack[-1].append(value_329)
                                            value_330 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_327, value_329)
                                            _stmt_stack[-1].append(value_330)
                                            local_t2p_l906_90092b2cc7_330 = value_330
                                            _roots.scopes[-1].append(local_t2p_l906_90092b2cc7_330)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_332 = local_t2p_l906_90092b2cc7_330
                                        value_333 = _Cell(value_332)
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = local_t2p_l904_e7b9d7ae21_317
                                        value_335 = _Cell(value_334)
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = local_t2p_l905_9650a0a178_324
                                        value_337 = _Cell(value_336)
                                        _stmt_stack[-1].append(value_337)
                                        def value_338():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_339 = "\n"
                                                    value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_339,))
                                                    value_341 = _Cell(value_340)
                                                    value_342 = _Vector([value_341], 1)
                                                    local_t2p_l907_a3437a993c_342 = _roots.bind(_Cell(value_342))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_344 = _roots.keep(local_t2p_l907_a3437a993c_342)
                                                value_345 = value_344
                                            return value_345
                                        value_346 = _roots.keep(value_338())
                                        value_347 = _Cell(value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_333, value_335, value_337, value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = value_348
                                    local_t2p_l908_7db36b2428_349 = value_349
                                    _roots.scopes[-1].append(local_t2p_l908_7db36b2428_349)
                                _stmt_stack.append([])
                                try:
                                    value_351 = local_t2p_l901_5009d65922_261
                                    value_352 = _Cell(value_351)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = local_t2p_l902_a41dcfb6d4_264
                                    value_354 = _Cell(value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = local_t2p_l908_7db36b2428_349
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = _Cell(True)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_352, value_354, value_356, value_357)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_359 = local_t2p_l908_7db36b2428_349
                                value_360 = value_359
                            value_361 = _roots.keep(value_360)
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_362 = local_t2p_l885_4a798794b6_16.get()
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363)
                _stmt_stack[-1].append(value_364)
                raise _Thrown("_exception_1aae260824799b", value_364, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_365)
                raise _Return(value_365)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3(state, local_t2p_l909_909fbe256a_0, local_t2p_l910_a5cac83124_1, local_t2p_l911_219720eed0_2, local_t2p_l912_0f23a44815_3, local_t2p_l913_fad8ad5d81_4, local_t2p_l914_cc39e8f058_5, local_t2p_l915_8f4ac80bf9_6, local_t2p_l916_39a91f0ae6_7, local_t2p_l917_2f1829726b_8):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3 = True
    with state._heap.frame(state, (local_t2p_l909_909fbe256a_0, local_t2p_l910_a5cac83124_1, local_t2p_l911_219720eed0_2, local_t2p_l912_0f23a44815_3, local_t2p_l913_fad8ad5d81_4, local_t2p_l914_cc39e8f058_5, local_t2p_l915_8f4ac80bf9_6, local_t2p_l916_39a91f0ae6_7, local_t2p_l917_2f1829726b_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l909_909fbe256a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l910_a5cac83124_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l911_219720eed0_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l912_0f23a44815_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l913_fad8ad5d81_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l917_2f1829726b_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l914_cc39e8f058_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l915_8f4ac80bf9_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l917_2f1829726b_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_vendor_loader_src_config_tree_ts_t2p_fn__a0fbe23494(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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
