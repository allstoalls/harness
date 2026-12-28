# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e, unit_5f1acd6a945c, unit_74c57addc6ff, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_21b8e31e7e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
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
                value_4 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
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
                value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05(state, local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05, unit_a28d0c353178, unit_d7b471c6ca99, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_85a44f7a05 = True
    with state._heap.frame(state, (local_t2p_l203_4e0e49947a_0, local_t2p_l204_5d2babe075_1, local_t2p_l205_1523613f66_2, local_t2p_l206_5d7f623191_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l206_5d7f623191_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l206_5d7f623191_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l203_4e0e49947a_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l204_5d2babe075_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l205_1523613f66_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_ed481dfaf7(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _storage._copy_1aae260824799b(value_17, True)
                                value_19 = _Cell(value_18)
                                value_20 = capture1.get()
                                value_21 = _Cell(value_20)
                                value_22 = capture2.get()
                                value_23 = _Cell(value_22)
                                return value_16(value_19, value_21, value_23)
                            return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_ed481dfaf7, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_ed481dfaf7), (state, capture0, capture1, capture2,))
                        value_24 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l206_5d7f623191_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l203_4e0e49947a_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l204_5d2babe075_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l205_1523613f66_2.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        def value_35(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_83f142a345(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_36 = capture0.get()
                                value_37 = _storage._copy_1aae260824799b(value_36, True)
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture2.get()
                                value_42 = _Cell(value_41)
                                return value_35(value_38, value_40, value_42)
                            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_83f142a345, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_83f142a345), (state, capture0, capture1, capture2,))
                        value_43 = _roots.keep(value_35(value_30, value_32, value_34))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_44)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de9cf03b56cf, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5 = True
    with state._heap.frame(state, (local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l336_38fbb941ca_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l336_38fbb941ca_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("pending_5616")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("length")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_12)
                        value_14 = not (value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l337_e2a8cb9c5b_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l337_e2a8cb9c5b_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l337_e2a8cb9c5b_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l336_38fbb941ca_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("force_4592")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_26)
                        value_28 = not (value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_21 = value_30
                    else:
                        value_31 = local_t2p_l337_e2a8cb9c5b_16
                        value_21 = value_31
                    value_32 = _roots.keep(value_21)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l336_38fbb941ca_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l335_a902c26e78_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0):
                    def invoke(argument1):
                        return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_4138f8dad7(state, capture0, _Cell(argument1))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        return value_39(value_41)
                    return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_4138f8dad7, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_4138f8dad7), (state, capture0,))
                value_42 = _roots.keep(value_39(value_38))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_43)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_14447af54d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_14447af54d(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_14447af54d"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_14447af54d, unit_4510969f2f81, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_14447af54d:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_14447af54d = True
    with state._heap.frame(state, (local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l349_5e2d6d5316_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("fiber")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l350_8dda48208b_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l350_8dda48208b_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = "rawConfig"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        local_t2p_l351_b2d5fd1391_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l349_5e2d6d5316_1.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell("options")
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("config")
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_19, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l352_a99d0414e6_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l352_a99d0414e6_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l350_8dda48208b_8
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l351_b2d5fd1391_11
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l352_a99d0414e6_21
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(True)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_24, value_26, value_28, value_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = local_t2p_l352_a99d0414e6_21
                        value_32 = value_31
                    value_33 = _roots.keep(value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l349_5e2d6d5316_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l348_5ae7dcd2e8_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0):
                    def invoke(argument1):
                        return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_79dad06447(state, capture0, _Cell(argument1))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _Cell(value_39)
                        return value_38(value_40)
                    return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_79dad06447, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_79dad06447), (state, capture0,))
                value_41 = _roots.keep(value_38(value_37))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127, unit_232313f05355, unit_4d89f1d7a209, unit_5050791fda55, unit_5f1acd6a945c, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b6c9d80ab5be, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config import diff_7af47fbe1c as unit_b6c9d80ab5be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_abf2b77127 = True
    with state._heap.frame(state, (local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l360_0fb3d2e78f_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("changes_5015")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("length")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = 1.0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_12, value_15)
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l361_5f6d7b4964_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_20 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_20:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_22)
                                    if value_23:
                                        def value_24():
                                            _stmt_stack.append([])
                                            try:
                                                value_25 = local_t2p_l360_0fb3d2e78f_1.get()
                                                _stmt_stack[-1].append(value_25)
                                                value_26 = _Cell(value_25)
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell("changes_5015")
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = _Cell(value_28)
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = 0.0
                                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_30,))
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell(value_31)
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_29, value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = "config"
                                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_35,))
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_34, value_37)
                                                value_39 = value_38
                                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_39,))
                                                _stmt_stack[-1].append(value_40)
                                                local_t2p_l361_5f6d7b4964_18.value = value_40
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_24()
                                    else:
                                        def value_41():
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
                                        value_41()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_43)
                                    if value_44:
                                        def value_45():
                                            _stmt_stack.append([])
                                            try:
                                                value_46 = local_t2p_l360_0fb3d2e78f_1.get()
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell(value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell("fiber")
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_49, value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell("state")
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_52, value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = 2.0
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_55, value_58)
                                                value_60 = value_59
                                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_60,))
                                                _stmt_stack[-1].append(value_61)
                                                local_t2p_l361_5f6d7b4964_18.value = value_61
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_45()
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
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_63 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_64)
                                    if value_65:
                                        def value_66():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_67 = _Cell("Object")
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(True)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        local_t2p_l362_879b73cb89_69 = value_69
                                                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_69)
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l362_879b73cb89_69
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = "getPrototypeOf"
                                                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_73,))
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_72, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        local_t2p_l363_609a962c3d_76 = value_76
                                                        _roots.scopes[-1].append(local_t2p_l363_609a962c3d_76)
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l362_879b73cb89_69
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l363_609a962c3d_76
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_79, value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        local_t2p_l364_986e6144f4_82 = value_82
                                                        _roots.scopes[-1].append(local_t2p_l364_986e6144f4_82)
                                                    value_84 = local_t2p_l364_986e6144f4_82
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l362_879b73cb89_69
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l363_609a962c3d_76
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_90 = local_t2p_l360_0fb3d2e78f_1.get()
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell("ctx")
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_93, value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _roots.keep(_Vector([value_96], 1))
                                                            local_t2p_l365_dc11485d25_97 = _roots.bind(_Cell(value_97))
                                                        value_99 = _roots.keep(local_t2p_l365_dc11485d25_97)
                                                        value_100 = value_99
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_85, value_87, value_89, value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = value_102
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = local_t2p_l360_0fb3d2e78f_1.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _Cell("parent")
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_108, value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell("ctx")
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_111, value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_104, value_114)
                                                value_116 = value_115
                                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_116,))
                                                _stmt_stack[-1].append(value_117)
                                                local_t2p_l361_5f6d7b4964_18.value = value_117
                                        value_66()
                                    else:
                                        def value_118():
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
                                        value_118()
                                with _roots.heap.statement_context:
                                    value_119 = local_t2p_l361_5f6d7b4964_18.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_120)
                                    if value_121:
                                        def value_122():
                                            with _roots.heap.statement_context:
                                                value_123 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = _Cell("equalExceptVolatile")
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _Cell("equalExceptVolatile")
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_124, value_125, value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_131 = local_t2p_l360_0fb3d2e78f_1.get()
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell("legacy_4619")
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_132, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell("config")
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_135, value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = local_t2p_l360_0fb3d2e78f_1.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell("options")
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_142, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = _Cell("config")
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_145, value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l360_0fb3d2e78f_1.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell("fiber")
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_152, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell("runtime")
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_155, value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                local_t2p_l366_a68c10f84e_157 = value_157
                                                                _roots.scopes[-1].append(local_t2p_l366_a68c10f84e_157)
                                                            value_159 = local_t2p_l366_a68c10f84e_157
                                                            value_160 = value_159.tag
                                                            value_161 = value_160 == 0
                                                            value_162 = value_161
                                                            if not value_161:
                                                                value_163 = local_t2p_l366_a68c10f84e_157
                                                                value_164 = value_163.tag
                                                                value_165 = value_164 == 1
                                                                value_162 = value_165
                                                            if value_162:
                                                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                _stmt_stack[-1].append(value_167)
                                                                value_166 = value_167
                                                            else:
                                                                value_168 = local_t2p_l366_a68c10f84e_157
                                                                value_169 = _Cell(value_168)
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _Cell("Config")
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_169, value_170)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_166 = value_171
                                                            value_172 = _roots.keep(value_166)
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _roots.keep(_Vector([value_138, value_148, value_173], 3))
                                                        local_t2p_l367_14d9630820_174 = _roots.bind(_Cell(value_174))
                                                    value_176 = _roots.keep(local_t2p_l367_14d9630820_174)
                                                    value_177 = value_176
                                                value_178 = _Cell(value_177)
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = _Cell("equalExceptVolatile")
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = _Cell(True)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_128, value_130, value_178, value_179, value_180)
                                                _stmt_stack[-1].append(value_181)
                                                local_t2p_l361_5f6d7b4964_18.value = value_181
                                        value_122()
                                    else:
                                        def value_182():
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
                                        value_182()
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
                    value_183 = local_t2p_l361_5f6d7b4964_18.get()
                    _stmt_stack[-1].append(value_183)
                    value_184 = value_183
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_185)
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l360_0fb3d2e78f_1.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l359_4d42653e51_0.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                def value_191(capture0):
                    def invoke(argument1):
                        return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_f5265a230f(state, capture0, _Cell(argument1))
                    def clone():
                        value_192 = capture0.get()
                        value_193 = _Cell(value_192)
                        return value_191(value_193)
                    return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_f5265a230f, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_f5265a230f), (state, capture0,))
                value_194 = _roots.keep(value_191(value_190))
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_188, value_195)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d5325cef52 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_d5325cef52(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_d5325cef52"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d5325cef52, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d5325cef52:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d5325cef52 = True
    with state._heap.frame(state, (local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l414_2e85eb511f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_372a627e66 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_372a627e66(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_372a627e66"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_372a627e66, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_372a627e66:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_372a627e66 = True
    with state._heap.frame(state, (local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l451_be64301109_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l450_ac16e4845a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_680fc05337(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_680fc05337, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_680fc05337), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5, unit_a28d0c353178, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3404d8d6c5 = True
    with state._heap.frame(state, (local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l462_8dbc4a143e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("legacy_4619")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("legacy")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l462_8dbc4a143e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l461_2459c399db_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_fae5cac30f(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_fae5cac30f, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_fae5cac30f), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba29b18f79 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ba29b18f79(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ba29b18f79"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba29b18f79, unit_2ba5cc3acfc5, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba29b18f79:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ba29b18f79 = True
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
                value_5 = False
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l474_1c07885d0b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l473_c953517ffb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_41fe398e9b(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_41fe398e9b, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_41fe398e9b), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b(state, local_t2p_l541_21c83f85b0_0, local_t2p_l542_38d677de85_1, local_t2p_l543_2f6cc98940_2, local_t2p_l544_4bfd037262_3, local_t2p_l545_923cc8f8e1_4, local_t2p_l546_a6850d7b55_5):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b, unit_28da8ff7f522, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9287c8f11b = True
    with state._heap.frame(state, (local_t2p_l541_21c83f85b0_0, local_t2p_l542_38d677de85_1, local_t2p_l543_2f6cc98940_2, local_t2p_l544_4bfd037262_3, local_t2p_l545_923cc8f8e1_4, local_t2p_l546_a6850d7b55_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l541_21c83f85b0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l542_38d677de85_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l546_a6850d7b55_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l543_2f6cc98940_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l544_4bfd037262_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l546_a6850d7b55_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_fn_6c3eb833f2(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c(state, local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_0aec28be9c = True
    with state._heap.frame(state, (local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l595_702cd2a90c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l596_a29b823e1a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_me_34bf65ef7c(state, value_5, value_7)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_41d2db5a2a = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_41d2db5a2a(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_41d2db5a2a"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_41d2db5a2a, unit_5050791fda55, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_41d2db5a2a:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_41d2db5a2a = True
    with state._heap.frame(state, (local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, local_t2p_l659_baca5b472a_4, local_t2p_l660_4f8a1c8e3f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l655_353af15445_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l656_cd98ff9fb5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l660_4f8a1c8e3f_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l657_7d4f4a1a81_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l658_63d3135f75_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l660_4f8a1c8e3f_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_fn_70443480b0(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_af991b4858 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_af991b4858(state, local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_af991b4858"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_af991b4858, unit_2ba5cc3acfc5
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_af991b4858:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_af991b4858 = True
    with state._heap.frame(state, (local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l747_6887dac200_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l748_c69dc87999_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l752_f592c34038_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l749_43b5bcfde9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l750_a99328a5cb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_fn_3e9da0664b(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d(state, local_t2p_l797_4bfa0013d6_0, local_t2p_l798_4cfe301086_1, local_t2p_l799_63244c57b8_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3a4b69674d = True
    with state._heap.frame(state, (local_t2p_l797_4bfa0013d6_0, local_t2p_l798_4cfe301086_1, local_t2p_l799_63244c57b8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l798_4cfe301086_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l799_63244c57b8_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l800_01416cdfca_8 = value_8
                _roots.scopes[-1].append(local_t2p_l800_01416cdfca_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_12 = local_t2p_l800_01416cdfca_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l797_4bfa0013d6_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            def value_16(capture0):
                                def invoke(argument1):
                                    return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79(state, capture0, _Cell(argument1))
                                def clone():
                                    value_17 = capture0.get()
                                    value_18 = _Cell(value_17)
                                    return value_16(value_18)
                                return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79), (state, capture0,))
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
                                local_t2p_l801_04995216b3_21 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l800_01416cdfca_8
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l801_04995216b3_21.get()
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
                                    value_28 = local_t2p_l800_01416cdfca_8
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_744dcf4861 = True
    with state._heap.frame(state, (local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l854_15d1a88b43_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("error_9732")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l854_15d1a88b43_1.get()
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
                value_11 = local_t2p_l854_15d1a88b43_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l853_a16b08583d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746), (state, capture0,))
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
