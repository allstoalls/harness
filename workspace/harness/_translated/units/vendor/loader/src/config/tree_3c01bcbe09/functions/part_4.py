# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b = True
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l96_15cb31a92e_1.get()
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68 = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("entry_3582")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0, unit_1aaeea0ca1e1, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0 = True
    with state._heap.frame(state, (local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l193_447a231ebb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l193_447a231ebb_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l194_cfeac37c04_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l194_cfeac37c04_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "getTasks"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l195_c327a541d6_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l195_c327a541d6_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l194_cfeac37c04_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l195_c327a541d6_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l196_c7afb23433_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l196_c7afb23433_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l196_c7afb23433_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l194_cfeac37c04_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l195_c327a541d6_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l197_205f8a75d2_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l197_205f8a75d2_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l193_447a231ebb_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l192_b4c235048b_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232(state, capture0, _Cell(argument1))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232), (state, capture0,))
                value_44 = _roots.keep(value_41(value_40))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd(state, local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd, unit_76d469c7caf5, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd = True
    with state._heap.frame(state, (local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l369_94f30f14f9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l370_2b87c65c33_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l371_6ecd3c440e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0(state, value_5, value_7, value_12)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1(state, local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1 = True
    with state._heap.frame(state, (local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l373_fd1ef3ff75_1.get()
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249, unit_51fda80c043a, unit_a28d0c353178, unit_b3bec980459e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249 = True
    with state._heap.frame(state, (local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l451_be64301109_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("entry_6397")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l452_bb5b1c697e_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l452_bb5b1c697e_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = "parent"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_8,))
                        local_t2p_l453_89415d9cf4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l451_be64301109_1.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("target_6693")
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                            _stmt_stack[-1].append(value_14)
                            local_t2p_l454_5c168e2a85_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l454_5c168e2a85_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l452_bb5b1c697e_6
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l453_89415d9cf4_9
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l454_5c168e2a85_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_17, value_19, value_21, value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_24 = local_t2p_l454_5c168e2a85_14
                        value_25 = value_24
                    value_26 = _roots.keep(value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l451_be64301109_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l450_ac16e4845a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6(state, local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, local_t2p_l646_9f9576e58c_2, local_t2p_l647_f7fab69391_3, local_t2p_l648_ad779565a6_4, local_t2p_l649_05842a0753_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6, unit_02e8c38ac988, unit_a28d0c353178, unit_b3bec980459e, unit_d8d0bbb06088, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6 = True
    with state._heap.frame(state, (local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, local_t2p_l646_9f9576e58c_2, local_t2p_l647_f7fab69391_3, local_t2p_l648_ad779565a6_4, local_t2p_l649_05842a0753_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_7 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("vendor/loader/src/config/tree.ts")
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_8, value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("url")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l650_18d74559bc_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l650_18d74559bc_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l646_9f9576e58c_2.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l650_18d74559bc_13
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_18)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_20 = local_t2p_l650_18d74559bc_13
                        value_21 = value_20
                    value_22 = _roots.keep(value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l649_05842a0753_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l644_1fb6468999_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l645_e74e9d1d11_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l646_9f9576e58c_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l647_f7fab69391_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l648_ad779565a6_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _storage._copy_1aae260824799b(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture4.get()
                        value_46 = _Cell(value_45)
                        return value_35(value_38, value_40, value_42, value_44, value_46)
                    return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6), (state, capture0, capture1, capture2, capture3, capture4,))
                value_47 = _roots.keep(value_35(value_26, value_28, value_30, value_32, value_34))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_48)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d(state, local_t2p_l671_de96e09137_0, local_t2p_l672_cebd02ed0f_1, local_t2p_l673_c96414d41c_2, local_t2p_l674_d1ce2788bf_3, local_t2p_l675_4094721b58_4, local_t2p_l676_0cbaeab165_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d, unit_083d643c8e34, unit_285ef597c7ac, unit_76d469c7caf5, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d:
        from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d = True
    with state._heap.frame(state, (local_t2p_l671_de96e09137_0, local_t2p_l672_cebd02ed0f_1, local_t2p_l673_c96414d41c_2, local_t2p_l674_d1ce2788bf_3, local_t2p_l675_4094721b58_4, local_t2p_l676_0cbaeab165_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l676_0cbaeab165_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l676_0cbaeab165_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("url_9536")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_16()
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_083d643c8e34.fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, value_13, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l676_0cbaeab165_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l671_de96e09137_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l672_cebd02ed0f_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l673_c96414d41c_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l674_d1ce2788bf_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l675_4094721b58_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _storage._copy_1aae260824799b(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture3.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture4.get()
                        value_45 = _Cell(value_44)
                        return value_34(value_37, value_39, value_41, value_43, value_45)
                    return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37), (state, capture0, capture1, capture2, capture3, capture4,))
                value_46 = _roots.keep(value_34(value_25, value_27, value_29, value_31, value_33))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467(state, local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1, local_t2p_l804_35ac0914a3_2, local_t2p_l805_7b21692dbc_3, local_t2p_l806_16615175a1_4, local_t2p_l807_11a7516021_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467, unit_11f35dc89608, unit_3d0c4d3b503e, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467 = True
    with state._heap.frame(state, (local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1, local_t2p_l804_35ac0914a3_2, local_t2p_l805_7b21692dbc_3, local_t2p_l806_16615175a1_4, local_t2p_l807_11a7516021_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l807_11a7516021_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l807_11a7516021_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l802_ff0ab0d4d6_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l803_d977491218_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l804_35ac0914a3_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l805_7b21692dbc_3.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l806_16615175a1_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _storage._copy_1aae260824799b(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture1.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture2.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture3.get()
                                value_33 = _Cell(value_32)
                                value_34 = capture4.get()
                                value_35 = _Cell(value_34)
                                return value_24(value_27, value_29, value_31, value_33, value_35)
                            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_36 = _roots.keep(value_24(value_15, value_17, value_19, value_21, value_23))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l807_11a7516021_5.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l802_ff0ab0d4d6_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l803_d977491218_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l804_35ac0914a3_2.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l805_7b21692dbc_3.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l806_16615175a1_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _storage._copy_1aae260824799b(value_52, True)
                                value_54 = _Cell(value_53)
                                value_55 = capture1.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture2.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture3.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture4.get()
                                value_62 = _Cell(value_61)
                                return value_51(value_54, value_56, value_58, value_60, value_62)
                            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_63 = _roots.keep(value_51(value_42, value_44, value_46, value_48, value_50))
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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
