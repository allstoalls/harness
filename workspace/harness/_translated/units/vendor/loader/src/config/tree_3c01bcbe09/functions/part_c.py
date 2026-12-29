# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659, unit_c5fed1039dd5, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659 = True
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l87_b8501ed3b0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l89_8ab40717a2_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l86_e42fdd540d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l89_8ab40717a2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_members_6fbd0fd69f(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8(state, local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8, unit_015e0cf98f5c, unit_11f35dc89608, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8 = True
    with state._heap.frame(state, (local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l187_a8ac76b31e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l187_a8ac76b31e_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l186_9ff616a9ae_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_a730e33c95), (state, capture0,))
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
                        value_18 = local_t2p_l187_a8ac76b31e_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l186_9ff616a9ae_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d(state, local_t2p_l303_3e82642130_0, local_t2p_l304_f7bf752b09_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d, unit_1aaeea0ca1e1, unit_5f1acd6a945c, unit_a28d0c353178, unit_f0ba9b9a908a, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_243d68e60d = True
    with state._heap.frame(state, (local_t2p_l303_3e82642130_0, local_t2p_l304_f7bf752b09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l304_f7bf752b09_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("EntryValidationError")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("EntryValidationError")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l304_f7bf752b09_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("issues_5607")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l305_b60955803d_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l305_b60955803d_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_10, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l304_f7bf752b09_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l303_3e82642130_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0):
                    def invoke(argument1):
                        return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc(state, capture0, _Cell(argument1))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041, unit_a28d0c353178, unit_ac73ed8aef22, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_606e8a7041 = True
    with state._heap.frame(state, (local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l309_1a90556cb8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l309_1a90556cb8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("issues_5607")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("length")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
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
                value_14 = local_t2p_l309_1a90556cb8_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l308_3e54626ab3_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_42e1e3046d), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b53a5ebdab = True
    with state._heap.frame(state, (local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l316_152145f1e3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("group_5563")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l316_152145f1e3_1.get()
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
                value_11 = local_t2p_l316_152145f1e3_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l315_124c45f2b1_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_34be2ec663), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32(state, local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32, unit_3839177a7474, unit_978244ecfe9e, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32 = True
    with state._heap.frame(state, (local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l408_0278637f05_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l408_0278637f05_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l407_abe4c55afc_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_7241a3f9d9), (state, capture0,))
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
                        value_18 = local_t2p_l408_0278637f05_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l407_abe4c55afc_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_3d04fffbc1), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46(state, local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_925f96fc46 = True
    with state._heap.frame(state, (local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l410_988862de5b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l410_988862de5b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("entry_6397")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("parent")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("tree")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l410_988862de5b_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("source_6432")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("tree")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_23)
                value_25 = not (value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l410_988862de5b_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l409_9f61996219_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32(state, capture0, _Cell(argument1))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_1722d0fe32), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4(state, local_t2p_l455_0676711305_0, local_t2p_l456_b9221b7e47_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ebc3f4144a38, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4 = True
    with state._heap.frame(state, (local_t2p_l455_0676711305_0, local_t2p_l456_b9221b7e47_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l456_b9221b7e47_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("target_6693")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("data")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l457_5c93c63624_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l457_5c93c63624_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l457_5c93c63624_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "splice"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l458_738c2d6f83_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l457_5c93c63624_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l458_738c2d6f83_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l459_f025a8fe43_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l459_f025a8fe43_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l457_5c93c63624_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l458_738c2d6f83_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l456_b9221b7e47_1.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("position_6366")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l460_9b507ad7c4_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = local_t2p_l460_9b507ad7c4_33
                                value_36 = value_35.tag
                                value_37 = value_36 == 0
                                value_38 = value_37
                                if not value_37:
                                    value_39 = local_t2p_l460_9b507ad7c4_33
                                    value_40 = value_39.tag
                                    value_41 = value_40 == 1
                                    value_38 = value_41
                                if value_38:
                                    value_43 = _Cell("Infinity")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(True)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_42 = value_45
                                else:
                                    value_46 = local_t2p_l460_9b507ad7c4_33
                                    value_42 = value_46
                                value_47 = _roots.keep(value_42)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = 0.0
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l456_b9221b7e47_1.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("entry_6397")
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_53, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("options")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_48, value_51, value_59], 3))
                            local_t2p_l461_2459c399db_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l461_2459c399db_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l456_b9221b7e47_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l455_0676711305_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0):
                    def invoke(argument1):
                        return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249(state, capture0, _Cell(argument1))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _Cell(value_72)
                        return value_71(value_73)
                    return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249), (state, capture0,))
                value_74 = _roots.keep(value_71(value_70))
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_68, value_75)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29(state, local_t2p_l477_c38470c0d3_0, local_t2p_l478_ae37251f97_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29 = True
    with state._heap.frame(state, (local_t2p_l477_c38470c0d3_0, local_t2p_l478_ae37251f97_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l478_ae37251f97_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("id_6850")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l478_ae37251f97_1.get()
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
                value_11 = local_t2p_l478_ae37251f97_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l477_c38470c0d3_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c4b6ed3e80), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba, unit_232313f05355, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba = True
    with state._heap.frame(state, (local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l481_b96326ab50_7 = value_7
                _roots.scopes[-1].append(local_t2p_l481_b96326ab50_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("@t2:async:6848:6854:excludedKeys")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l481_b96326ab50_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("@t2:async:6848:6854:objectPattern")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l481_b96326ab50_7
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_16, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l479_05409d6a8c_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_5568761c29), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268(state, local_t2p_l492_e3178678e3_0, local_t2p_l493_fa8f39ed4f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268 = True
    with state._heap.frame(state, (local_t2p_l492_e3178678e3_0, local_t2p_l493_fa8f39ed4f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l493_fa8f39ed4f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("member_6815")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("member")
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
                value_9 = local_t2p_l493_fa8f39ed4f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l492_e3178678e3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_be792a3fb7), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b = True
    with state._heap.frame(state, (local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l523_dc52ff6926_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l523_dc52ff6926_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb(state, local_t2p_l524_fe15ee999e_0, local_t2p_l525_a3d70e171d_1) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb, unit_5f1acd6a945c, unit_a28d0c353178, unit_f0ba9b9a908a, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb = True
    with state._heap.frame(state, (local_t2p_l524_fe15ee999e_0, local_t2p_l525_a3d70e171d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l525_a3d70e171d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("EntryValidationError")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("EntryValidationError")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l525_a3d70e171d_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("issues_6504")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l526_573d1a5220_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l526_573d1a5220_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_10, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l525_a3d70e171d_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l524_fe15ee999e_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b(state, capture0, _Cell(argument1))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_6ed0c6340b), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952(state, local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5044ccc952 = True
    with state._heap.frame(state, (local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l752_f592c34038_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l747_6887dac200_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l748_c69dc87999_1.get()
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
                value_17 = local_t2p_l751_0ff01b33b6_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
                    return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_64321a3855), (state, capture0, capture1, capture2, capture3, capture4,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff(state, local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3, local_t2p_l781_c47e86511d_4, local_t2p_l782_9fb05ece17_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff, unit_3e7029cebb62, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff = True
    with state._heap.frame(state, (local_t2p_l777_73013fae5a_0, local_t2p_l778_53aa33fb10_1, local_t2p_l779_c8c1da2317_2, local_t2p_l780_fbfd6948bc_3, local_t2p_l781_c47e86511d_4, local_t2p_l782_9fb05ece17_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l782_9fb05ece17_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("resolve_9476")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l782_9fb05ece17_5.get()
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
                value_15 = local_t2p_l782_9fb05ece17_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l777_73013fae5a_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l778_53aa33fb10_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l779_c8c1da2317_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l780_fbfd6948bc_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l781_c47e86511d_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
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
                    return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55), (state, capture0, capture1, capture2, capture3, capture4,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4, local_t2p_l823_f61a35aebc_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034, unit_0562ff66fac8, unit_940be905919c, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034 = True
    with state._heap.frame(state, (local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4, local_t2p_l823_f61a35aebc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l823_f61a35aebc_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l823_f61a35aebc_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l818_9c61db4393_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l819_ac1b72ef0e_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l820_155c17c366_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l821_1fd1a58e33_3.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l822_2e65f76d5d_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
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
                            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_5698440053), (state, capture0, capture1, capture2, capture3, capture4,))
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
                        value_39 = local_t2p_l823_f61a35aebc_5.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l818_9c61db4393_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l819_ac1b72ef0e_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l820_155c17c366_2.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l821_1fd1a58e33_3.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l822_2e65f76d5d_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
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
                            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf), (state, capture0, capture1, capture2, capture3, capture4,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822(state, local_t2p_l852_424eb2d74c_0, local_t2p_l853_a16b08583d_1, local_t2p_l854_15d1a88b43_2, local_t2p_l855_9448e4b991_3, local_t2p_l856_5b0935ece8_4, local_t2p_l857_d26d744a14_5) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822 = True
    with state._heap.frame(state, (local_t2p_l852_424eb2d74c_0, local_t2p_l853_a16b08583d_1, local_t2p_l854_15d1a88b43_2, local_t2p_l855_9448e4b991_3, local_t2p_l856_5b0935ece8_4, local_t2p_l857_d26d744a14_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l857_d26d744a14_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l857_d26d744a14_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("@t2:async:9022:9026:parameterInput")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l857_d26d744a14_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l852_424eb2d74c_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l853_a16b08583d_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l854_15d1a88b43_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l855_9448e4b991_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l856_5b0935ece8_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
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
                    return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2edc332a9d), (state, capture0, capture1, capture2, capture3, capture4,))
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda(state, local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1, local_t2p_l869_068c6b426f_2, local_t2p_l870_1c97df3b8c_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda, unit_940be905919c, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_d6fd03fdda = True
    with state._heap.frame(state, (local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1, local_t2p_l869_068c6b426f_2, local_t2p_l870_1c97df3b8c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l868_2819ecb2dc_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l870_1c97df3b8c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l867_d5f4830ac0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l870_1c97df3b8c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_940be905919c.fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc(state, local_t2p_l918_0317907e44_0, local_t2p_l919_656cf0cafa_1, local_t2p_l920_69fd72e8f7_2, local_t2p_l921_7b8cf40a5a_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc, unit_02e8c38ac988, unit_232313f05355, unit_285ef597c7ac, unit_4d89f1d7a209, unit_4ff413ae5149, unit_51fda80c043a, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8bbb157562b1, unit_8cf71d0a5c1d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_b397ea5dd3 as unit_8cf71d0a5c1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc = True
    with state._heap.frame(state, (local_t2p_l918_0317907e44_0, local_t2p_l919_656cf0cafa_1, local_t2p_l920_69fd72e8f7_2, local_t2p_l921_7b8cf40a5a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("parent")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l922_ec6882db8b_7 = value_7
                _roots.scopes[-1].append(local_t2p_l922_ec6882db8b_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("unresolved")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l923_8eaca52f49_11 = value_11
                _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_13 = local_t2p_l920_69fd72e8f7_2.get()
                        local_t2p_l924_90476d8159_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l924_90476d8159_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l924_90476d8159_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "startsWith"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l925_62f5dd8f2e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l924_90476d8159_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l925_62f5dd8f2e_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l926_b296909323_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l926_b296909323_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l924_90476d8159_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l925_62f5dd8f2e_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = "cordis:"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l927_7bd715d3ff_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l927_7bd715d3ff_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l919_656cf0cafa_1.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("ctx")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("loader")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("builtins")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        with _roots.heap.scope_context:
                            try:
                                value_57 = local_t2p_l920_69fd72e8f7_2.get()
                                local_t2p_l928_9ea648a8e3_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_57)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_59 = local_t2p_l928_9ea648a8e3_57
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = "slice"
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                                _stmt_stack[-1].append(value_64)
                                local_t2p_l929_04d031ed53_64 = value_64
                                _roots.scopes[-1].append(local_t2p_l929_04d031ed53_64)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_66 = local_t2p_l928_9ea648a8e3_57
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l929_04d031ed53_64
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l930_8fc8a77fd2_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l930_8fc8a77fd2_70)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_72 = local_t2p_l930_8fc8a77fd2_70
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l928_9ea648a8e3_57
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l929_04d031ed53_64
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            with _roots.heap.scope_context:
                                try:
                                    value_78 = 7.0
                                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_78,))
                                    value_80 = _Cell(value_79)
                                    value_81 = _Vector([value_80], 1)
                                    local_t2p_l931_ee078de018_81 = _roots.bind(_Cell(value_81))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_83 = _roots.keep(local_t2p_l931_ee078de018_81)
                                value_84 = value_83
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = value_86
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_56, value_88)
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
                        value_90 = "browser"
                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = "win32"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_92, value_95)
                        value_97 = value_96
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l932_91bedf4b7a_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l932_91bedf4b7a_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l932_91bedf4b7a_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                    if value_102:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_104 = state.global_vendor_loader_src_config_tree_ts_driveLe_7b0bf06918.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("driveLetter")
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_105, value_106)
                                _stmt_stack[-1].append(value_107)
                                local_t2p_l933_33669da8e1_107 = value_107
                                _roots.scopes[-1].append(local_t2p_l933_33669da8e1_107)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l933_33669da8e1_107
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = "test"
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                                _stmt_stack[-1].append(value_114)
                                local_t2p_l934_aad8be63d6_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l934_aad8be63d6_114)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l933_33669da8e1_107
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l934_aad8be63d6_114
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l935_a115a2bb49_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l935_a115a2bb49_120)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_122 = local_t2p_l935_a115a2bb49_120
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l933_33669da8e1_107
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l934_aad8be63d6_114
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            with _roots.heap.scope_context:
                                try:
                                    value_128 = local_t2p_l920_69fd72e8f7_2.get()
                                    value_129 = _Cell(value_128)
                                    value_130 = _Vector([value_129], 1)
                                    local_t2p_l936_06c9f58fca_130 = _roots.bind(_Cell(value_130))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_132 = _roots.keep(local_t2p_l936_06c9f58fca_130)
                                value_133 = value_132
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = value_135
                        value_103 = value_136
                    else:
                        value_137 = local_t2p_l932_91bedf4b7a_98
                        value_103 = value_137
                    value_138 = _roots.keep(value_103)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_139)
                if value_140:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_141 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell("default")
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell("url")
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_142, value_143, value_144)
                                            _stmt_stack[-1].append(value_145)
                                            local_t2p_l937_05a72c8605_145 = value_145
                                            _roots.scopes[-1].append(local_t2p_l937_05a72c8605_145)
                                        with _roots.heap.statement_context:
                                            value_147 = local_t2p_l937_05a72c8605_145
                                            value_148 = _Cell(value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = "pathToFileURL"
                                            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = _Cell(value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_148, value_151)
                                            _stmt_stack[-1].append(value_152)
                                            local_t2p_l938_4acf75f896_152 = value_152
                                            _roots.scopes[-1].append(local_t2p_l938_4acf75f896_152)
                                        with _roots.heap.statement_context:
                                            value_154 = local_t2p_l937_05a72c8605_145
                                            value_155 = _Cell(value_154)
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = local_t2p_l938_4acf75f896_152
                                            value_157 = _Cell(value_156)
                                            _stmt_stack[-1].append(value_157)
                                            value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_155, value_157)
                                            _stmt_stack[-1].append(value_158)
                                            local_t2p_l939_cbe7f05893_158 = value_158
                                            _roots.scopes[-1].append(local_t2p_l939_cbe7f05893_158)
                                        value_160 = local_t2p_l939_cbe7f05893_158
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = local_t2p_l937_05a72c8605_145
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = local_t2p_l938_4acf75f896_152
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        def value_166():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_167 = local_t2p_l920_69fd72e8f7_2.get()
                                                    value_168 = _Cell(value_167)
                                                    value_169 = _Vector([value_168], 1)
                                                    local_t2p_l940_d44095e315_169 = _roots.bind(_Cell(value_169))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_171 = _roots.keep(local_t2p_l940_d44095e315_169)
                                                value_172 = value_171
                                            return value_172
                                        value_173 = _roots.keep(value_166())
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_161, value_163, value_165, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = value_175
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("href")
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                                    _stmt_stack[-1].append(value_179)
                                    local_t2p_l941_c4eb588b19_179 = value_179
                                    _roots.scopes[-1].append(local_t2p_l941_c4eb588b19_179)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_181 = local_t2p_l941_c4eb588b19_179
                                    local_t2p_l920_69fd72e8f7_2.value = value_181
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_182 = local_t2p_l941_c4eb588b19_179
                                value_183 = value_182
                            value_184 = _roots.keep(value_183)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_185 = local_t2p_l922_ec6882db8b_7
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l923_8eaca52f49_11
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_193)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_195 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("composeError")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("composeError")
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_196, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_203 = _Cell("")
                                _stmt_stack[-1].append(value_203)
                                value_204 = _Cell(1.0)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l919_656cf0cafa_1.get()
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = _roots.keep(local_t2p_l920_69fd72e8f7_2)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = local_t2p_l922_ec6882db8b_7
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = local_t2p_l923_8eaca52f49_11
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l918_0317907e44_0.get()
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                def value_215(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_216 = capture0.get()
                                        value_217 = _storage._copy_e18b50ad06c684(value_216, True)
                                        value_218 = _Cell(value_217)
                                        value_219 = capture1.get()
                                        value_220 = _Cell(value_219)
                                        value_221 = capture2.get()
                                        value_222 = _Cell(value_221)
                                        value_223 = capture3.get()
                                        value_224 = _Cell(value_223)
                                        value_225 = capture4.get()
                                        value_226 = _Cell(value_225)
                                        return value_215(value_218, value_220, value_222, value_224, value_226)
                                    return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_227 = _roots.keep(value_215(value_206, value_208, value_210, value_212, value_214))
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_203, value_204, value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = local_t2p_l921_7b8cf40a5a_3.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = _roots.keep(_Vector([value_230, value_232], 2))
                                local_t2p_l942_ac09700e8a_233 = _roots.bind(_Cell(value_233))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_235 = _roots.keep(local_t2p_l942_ac09700e8a_233)
                            value_236 = value_235
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell("composeError")
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(True)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_200, value_202, value_237, value_238, value_239)
                        _stmt_stack[-1].append(value_240)
                        local_t2p_l943_4bfd2f2df0_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l943_4bfd2f2df0_240)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l943_4bfd2f2df0_240
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = "catch"
                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_243, value_246)
                        _stmt_stack[-1].append(value_247)
                        local_t2p_l944_216d3a158f_247 = value_247
                        _roots.scopes[-1].append(local_t2p_l944_216d3a158f_247)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_249 = local_t2p_l943_4bfd2f2df0_240
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = local_t2p_l944_216d3a158f_247
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_250, value_252)
                        _stmt_stack[-1].append(value_253)
                        local_t2p_l945_8ae1cd3c16_253 = value_253
                        _roots.scopes[-1].append(local_t2p_l945_8ae1cd3c16_253)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_255 = local_t2p_l945_8ae1cd3c16_253
                    value_256 = _Cell(value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = local_t2p_l943_4bfd2f2df0_240
                    value_258 = _Cell(value_257)
                    _stmt_stack[-1].append(value_258)
                    value_259 = local_t2p_l944_216d3a158f_247
                    value_260 = _Cell(value_259)
                    _stmt_stack[-1].append(value_260)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_261 = _Cell("")
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(1.0)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell("")
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(False)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(True)
                            _stmt_stack[-1].append(value_265)
                            value_266 = local_t2p_l918_0317907e44_0.get()
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = _roots.keep(local_t2p_l920_69fd72e8f7_2)
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = local_t2p_l921_7b8cf40a5a_3.get()
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = local_t2p_l922_ec6882db8b_7
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = local_t2p_l923_8eaca52f49_11
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            def value_276(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_277 = capture0.get()
                                    value_278 = _Cell(value_277)
                                    value_279 = capture1.get()
                                    value_280 = _Cell(value_279)
                                    value_281 = capture2.get()
                                    value_282 = _storage._copy_e18b50ad06c684(value_281, True)
                                    value_283 = _Cell(value_282)
                                    value_284 = capture3.get()
                                    value_285 = _Cell(value_284)
                                    value_286 = capture4.get()
                                    value_287 = _Cell(value_286)
                                    return value_276(value_278, value_280, value_283, value_285, value_287)
                                return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cal_4ddc3269f3), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_288 = _roots.keep(value_276(value_267, value_269, value_271, value_273, value_275))
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_261, value_262, value_263, value_264, value_265, value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _roots.keep(_Vector([value_291], 1))
                            local_t2p_l946_98d75d0a2a_292 = _roots.bind(_Cell(value_292))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_294 = _roots.keep(local_t2p_l946_98d75d0a2a_292)
                        value_295 = value_294
                    value_296 = _Cell(value_295)
                    _stmt_stack[-1].append(value_296)
                    value_297 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_256, value_258, value_260, value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = value_297
                _roots.operands[0].append(value_298)
                return value_298
            except (_Return, _Thrown) as _stmt_error:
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
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_299)
                return value_299
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d(state, local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0bcce3f94d = True
    with state._heap.frame(state, (local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l947_dfaeb78d22_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l948_6a49b6293e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l949_8b2ab5495f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l949_8b2ab5495f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_loader_src_config_tree_ts_t2p_met_27999aafbc(state, value_5, value_7, value_12, value_17)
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
