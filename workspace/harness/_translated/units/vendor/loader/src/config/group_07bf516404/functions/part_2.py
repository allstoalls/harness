# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c = False
def fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c, unit_22183e80031a, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("issues_941")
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
                value_14 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3, unit_22183e80031a, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3 = True
    with state._heap.frame(state, (local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l198_da5bf2b888_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l199_7c77063e68_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l199_7c77063e68_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f(state, local_t2p_l222_6f0d581dde_0, local_t2p_l223_5ab93ccfa9_1, local_t2p_l224_cf6aece5de_2, local_t2p_l225_a8efe57cb0_3, local_t2p_l226_6c9e9c148d_4, local_t2p_l227_2d4d13c241_5):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f, unit_a08a743a62ea, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f = True
    with state._heap.frame(state, (local_t2p_l222_6f0d581dde_0, local_t2p_l223_5ab93ccfa9_1, local_t2p_l224_cf6aece5de_2, local_t2p_l225_a8efe57cb0_3, local_t2p_l226_6c9e9c148d_4, local_t2p_l227_2d4d13c241_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l222_6f0d581dde_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l223_5ab93ccfa9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l227_2d4d13c241_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l224_cf6aece5de_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l225_a8efe57cb0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l227_2d4d13c241_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6, unit_a28d0c353178, unit_eb8db7198736
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_d as unit_eb8db7198736
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6 = True
    with state._heap.frame(state, (local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l413_db0194291d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l413_db0194291d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l412_d6f2a82f83_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde, invoke, clone, state._function_code(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5 = False
def fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5(state, local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, local_t2p_l458_738c2d6f83_2, local_t2p_l459_f025a8fe43_3, local_t2p_l460_9b507ad7c4_4, local_t2p_l461_2459c399db_5) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eb8db7198736, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_d as unit_eb8db7198736
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5 = True
    with state._heap.frame(state, (local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, local_t2p_l458_738c2d6f83_2, local_t2p_l459_f025a8fe43_3, local_t2p_l460_9b507ad7c4_4, local_t2p_l461_2459c399db_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l458_738c2d6f83_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l457_5c93c63624_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l459_f025a8fe43_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l459_f025a8fe43_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("fiber")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("entry")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("parent")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("tree")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_12, value_26], 2))
                        local_t2p_l462_8dbc4a143e_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l462_8dbc4a143e_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l461_2459c399db_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructAt_96999__e1a01963c5(state, value_8, value_10, value_31, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l457_5c93c63624_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("ctx")
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l459_f025a8fe43_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_36, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l457_5c93c63624_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("config")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l460_9b507ad7c4_4.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_42, value_43, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_47 = local_t2p_l459_f025a8fe43_3.get()
                        local_t2p_l463_04970c883d_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l463_04970c883d_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l463_04970c883d_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "on"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l464_06b95a23fa_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l464_06b95a23fa_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l463_04970c883d_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l464_06b95a23fa_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l465_674f3ec0aa_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l465_674f3ec0aa_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l463_04970c883d_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l464_06b95a23fa_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_68 = "internal/update"
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("")
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(1.0)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(False)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l456_b9221b7e47_0.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l457_5c93c63624_1.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            def value_80(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_81 = capture0.get()
                                    value_82 = _Cell(value_81)
                                    value_83 = capture1.get()
                                    value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                                    value_85 = _Cell(value_84)
                                    return value_80(value_82, value_85)
                                return _Function(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15, invoke, clone, state._function_code(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15), (state, capture0, capture1,))
                            value_86 = _roots.keep(value_80(value_77, value_79))
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_71, value_72, value_73, value_74, value_75, value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _roots.keep(_Vector([value_70, value_89], 2))
                            local_t2p_l466_b2a921a891_90 = _roots.bind(_Cell(value_90))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l466_b2a921a891_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2 = False
def fn_vendor_loader_src_config_group_ts_Group__009f6395d2(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_Group__009f6395d2"
    global _linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Group")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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
