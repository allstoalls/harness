# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc(state, local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc, unit_4ff413ae5149
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_35d6f883bc = True
    with state._heap.frame(state, (local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l92_887e886a3b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l93_bae8f70828_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_met_11ac52bc16(state, value_5, value_7)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0, unit_0562ff66fac8, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0 = True
    with state._heap.frame(state, (local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l324_b4cf9a5979_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("group_5563")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("group")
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
                value_9 = local_t2p_l324_b4cf9a5979_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("issues_5607")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("issues")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l324_b4cf9a5979_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("id_5734")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("id")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_16, value_17, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l324_b4cf9a5979_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l323_ed570822ba_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0):
                    def invoke(argument1):
                        return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4(state, capture0, _Cell(argument1))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        return value_25(value_27)
                    return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_6588b39ac4), (state, capture0,))
                value_28 = _roots.keep(value_25(value_24))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9(state, local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9 = True
    with state._heap.frame(state, (local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l393_684f42a4bb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l392_0156687b58_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_ea1348ad7b), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d(state, local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ac21c5ab8d = True
    with state._heap.frame(state, (local_t2p_l488_78b76163f2_0, local_t2p_l489_42336b02b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l489_42336b02b8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("id_6850")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("id")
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
                value_9 = local_t2p_l489_42336b02b8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l488_78b76163f2_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_dfe8166eac), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf(state, local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf, unit_76d469c7caf5, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf = True
    with state._heap.frame(state, (local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l530_ba9203539e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l530_ba9203539e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("issues_6504")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("length")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l530_ba9203539e_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l529_e1ecbfe862_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3(state, local_t2p_l562_5ff29ab6b7_0, local_t2p_l563_4270d02cdb_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3, unit_3e7029cebb62, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7709d420e3 = True
    with state._heap.frame(state, (local_t2p_l562_5ff29ab6b7_0, local_t2p_l563_4270d02cdb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l563_4270d02cdb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l563_4270d02cdb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:6366:6383:parameterInput")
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
                value_11 = local_t2p_l563_4270d02cdb_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l562_5ff29ab6b7_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8(state, local_t2p_l599_5709d435a3_0, local_t2p_l600_fe6a3b0fe8_1, local_t2p_l601_17bd24895f_2, local_t2p_l602_35ad8f350d_3, local_t2p_l603_659002e41b_4, local_t2p_l604_5c73495b6a_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8, unit_285ef597c7ac, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8 = True
    with state._heap.frame(state, (local_t2p_l599_5709d435a3_0, local_t2p_l600_fe6a3b0fe8_1, local_t2p_l601_17bd24895f_2, local_t2p_l602_35ad8f350d_3, local_t2p_l603_659002e41b_4, local_t2p_l604_5c73495b6a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l604_5c73495b6a_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l604_5c73495b6a_5.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("ctx")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("loader")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("internal")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l605_f3210bc4db_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l605_f3210bc4db_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "import"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l606_548bfca67e_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l606_548bfca67e_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l605_f3210bc4db_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l606_548bfca67e_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l607_d1388aeabe_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l607_d1388aeabe_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l607_d1388aeabe_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l605_f3210bc4db_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l606_548bfca67e_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l600_fe6a3b0fe8_1.get()
                            _stmt_stack[-1].append(value_41)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l601_17bd24895f_2.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l608_0813a5c274_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l608_0813a5c274_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l608_0813a5c274_48
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _roots.keep(_Vector([value_43, value_47, value_52], 3))
                            local_t2p_l609_8eb6f84026_53 = _roots.bind(_Cell(value_53))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l609_8eb6f84026_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_36, value_38, value_40, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l604_5c73495b6a_5.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l599_5709d435a3_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l600_fe6a3b0fe8_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l601_17bd24895f_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l602_35ad8f350d_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l603_659002e41b_4.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _storage._copy_e18b50ad06c684(value_75, True)
                        value_77 = _Cell(value_76)
                        value_78 = capture1.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture2.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture3.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture4.get()
                        value_85 = _Cell(value_84)
                        return value_74(value_77, value_79, value_81, value_83, value_85)
                    return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e), (state, capture0, capture1, capture2, capture3, capture4,))
                value_86 = _roots.keep(value_74(value_65, value_67, value_69, value_71, value_73))
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_63, value_87)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_27a9638ffe = True
    with state._heap.frame(state, (local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l714_8cfc59fefb_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l709_b1faa52625_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l710_4392852b6a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l711_e6ca9a797e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l712_bf83713cf2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l713_5ca124dbfe_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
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
                    return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71), (state, capture0, capture1, capture2, capture3, capture4,))
                value_31 = _roots.keep(value_19(value_10, value_12, value_14, value_16, value_18))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380(state, local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3, local_t2p_l731_e461b371ea_4, local_t2p_l732_e28acc78b3_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380, unit_4ff413ae5149, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_21094a3380 = True
    with state._heap.frame(state, (local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3, local_t2p_l731_e461b371ea_4, local_t2p_l732_e28acc78b3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_7 = local_t2p_l732_e28acc78b3_5.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("resolve_9476")
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l728_caa1846780_1.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = _Cell(value_15)
                                    value_17 = _Vector([value_16], 1)
                                    local_t2p_l733_6213e045f8_17 = _roots.bind(_Cell(value_17))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_19 = _roots.keep(local_t2p_l733_6213e045f8_17)
                                value_20 = value_19
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("resolve")
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_11, value_13, value_21, value_22, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l734_5594816b35_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l734_5594816b35_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l732_e28acc78b3_5.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("url_9536")
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_27, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l734_5594816b35_24
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_30, value_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = local_t2p_l734_5594816b35_24
                        value_35 = value_34
                    value_36 = _roots.keep(value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l732_e28acc78b3_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l727_e2574c6b2b_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l728_caa1846780_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l729_b24802e782_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l730_a369769739_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l731_e461b371ea_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture3.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture4.get()
                        value_60 = _Cell(value_59)
                        return value_49(value_52, value_54, value_56, value_58, value_60)
                    return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_abd387b793), (state, capture0, capture1, capture2, capture3, capture4,))
                value_61 = _roots.keep(value_49(value_40, value_42, value_44, value_46, value_48))
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_62)
            except (_Return, _Thrown) as _stmt_error:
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
