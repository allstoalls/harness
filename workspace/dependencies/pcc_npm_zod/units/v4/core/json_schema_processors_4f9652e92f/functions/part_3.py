# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33, unit_0ff292b212bb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d74416e33 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df0fd954ed = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd(state, local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1, local_t2p_l554_0f472eb6b2_2, local_t2p_l555_dfdcbc3755_3, local_t2p_l556_15b400df29_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd, unit_0ff292b212bb, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9f323e2fd = True
    with state._heap.frame(state, (local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1, local_t2p_l554_0f472eb6b2_2, local_t2p_l555_dfdcbc3755_3, local_t2p_l556_15b400df29_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l555_dfdcbc3755_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l556_15b400df29_4.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("inclusive")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                        if value_20:
                            value_22 = "maximum"
                            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                            _stmt_stack[-1].append(value_23)
                            value_21 = value_23
                        else:
                            value_24 = "exclusiveMaximum"
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                            _stmt_stack[-1].append(value_25)
                            value_21 = value_25
                        value_26 = _Cell(value_21)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l556_15b400df29_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("value")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_14, value_26, value_31], 3))
                        local_t2p_l557_e2803761bd_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l557_e2803761bd_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb = False
def fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb(state, local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1, local_t2p_l1270_8ea8a6f395_2, local_t2p_l1271_b9456dd8da_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb, unit_c5fed1039dd5, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb = True
    with state._heap.frame(state, (local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1, local_t2p_l1270_8ea8a6f395_2, local_t2p_l1271_b9456dd8da_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1268_099379b84d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1269_3d3f5a42c0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_038857edd4(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e(state, local_t2p_l1484_3f2dd37de8_0, local_t2p_l1485_573a8904c7_1, local_t2p_l1486_be99b795f5_2, local_t2p_l1487_b1015d86fd_3, local_t2p_l1488_22110936e9_4, local_t2p_l1489_0387b22330_5, local_t2p_l1490_39ba8a5477_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e, unit_1cd8e40752bf, unit_232313f05355, unit_2e1e15b8e991, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b4c1e60142c7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c76d8b27e = True
    with state._heap.frame(state, (local_t2p_l1484_3f2dd37de8_0, local_t2p_l1485_573a8904c7_1, local_t2p_l1486_be99b795f5_2, local_t2p_l1487_b1015d86fd_3, local_t2p_l1488_22110936e9_4, local_t2p_l1489_0387b22330_5, local_t2p_l1490_39ba8a5477_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1491_dd7adf9f24_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("def")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1492_348720cefc_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("prefixPath")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1493_3e03d262cd_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1493_3e03d262cd_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("restPath")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1494_94e871ed7a_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("prefixItems")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1495_4f1b626b35_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("rest")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1496_8947c97303_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("minItems")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1497_9cb091352b_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("maxItems")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l1498_b2674d39a4_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("isClosed")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l1499_42784488eb_42 = value_42
                _roots.scopes[-1].append(local_t2p_l1499_42784488eb_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = _Cell("minimum")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l1500_256fbf4309_46 = value_46
                _roots.scopes[-1].append(local_t2p_l1500_256fbf4309_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell("maximum")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1501_29f929da22_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1501_29f929da22_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1491_dd7adf9f24_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1489_0387b22330_5.get()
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
                value_57 = local_t2p_l1492_348720cefc_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1487_b1015d86fd_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("_zod")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("def")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_68 = local_t2p_l1491_dd7adf9f24_10.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1502_4282b984c5_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1502_4282b984c5_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = "type"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        local_t2p_l1503_c15165fe78_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1503_c15165fe78_73)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_75 = "array"
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                            local_t2p_l1504_5bcf5dec1c_76 = value_76
                            _roots.scopes[-1].append(local_t2p_l1504_5bcf5dec1c_76)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_78 = local_t2p_l1502_4282b984c5_70
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l1503_c15165fe78_73
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l1504_5bcf5dec1c_76
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(True)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_79, value_81, value_83, value_84)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_86 = local_t2p_l1504_5bcf5dec1c_76
                        value_87 = value_86
                    value_88 = _roots.keep(value_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l1493_3e03d262cd_18
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l1488_22110936e9_4.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("target")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = "draft-2020-12"
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_95, value_98)
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                if value_103:
                    value_105 = "prefixItems"
                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                    _stmt_stack[-1].append(value_106)
                    value_104 = value_106
                else:
                    value_107 = "items"
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                    _stmt_stack[-1].append(value_108)
                    value_104 = value_108
                value_109 = _Cell(value_104)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l1494_94e871ed7a_22
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l1488_22110936e9_4.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("target")
                _stmt_stack[-1].append(value_115)
                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = "draft-2020-12"
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_117, value_120)
                value_122 = value_121
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                if value_125:
                    value_127 = "items"
                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                    _stmt_stack[-1].append(value_128)
                    value_126 = value_128
                else:
                    value_129 = local_t2p_l1488_22110936e9_4.get()
                    _stmt_stack[-1].append(value_129)
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = _Cell("target")
                    _stmt_stack[-1].append(value_131)
                    value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = "openapi-3.0"
                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                    _stmt_stack[-1].append(value_135)
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_133, value_136)
                    value_138 = value_137
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_140)
                    if value_141:
                        value_143 = "items"
                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                        _stmt_stack[-1].append(value_144)
                        value_142 = value_144
                    else:
                        value_145 = "additionalItems"
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        value_142 = value_146
                    value_126 = value_142
                value_147 = _Cell(value_126)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_147)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = local_t2p_l1495_4f1b626b35_26.get()
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l1492_348720cefc_14.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("items")
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_154, value_155)
                        _stmt_stack[-1].append(value_156)
                        local_t2p_l1505_d5ef840ef8_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l1505_d5ef840ef8_156)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l1505_d5ef840ef8_156
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = "map"
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_159, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l1506_64be332e84_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l1506_64be332e84_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l1505_d5ef840ef8_156
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = local_t2p_l1506_64be332e84_163
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_166, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l1507_9728d5a870_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l1507_9728d5a870_169)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = local_t2p_l1507_9728d5a870_169
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l1505_d5ef840ef8_156
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = local_t2p_l1506_64be332e84_163
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_177 = _Cell("")
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(2.0)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell("(x, i) => processSchema(x, ctx, {\n        ...params,\n        path: [...params.path, prefixPath, i],\n    })")
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(False)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(True)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l1488_22110936e9_4.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l1490_39ba8a5477_6.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l1493_3e03d262cd_18
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            def value_188(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_189 = capture0.get()
                                    value_190 = _storage._copy_e18b50ad06c684(value_189, True)
                                    value_191 = _Cell(value_190)
                                    value_192 = capture1.get()
                                    value_193 = _storage._copy_e18b50ad06c684(value_192, True)
                                    value_194 = _Cell(value_193)
                                    value_195 = capture2.get()
                                    value_196 = _Cell(value_195)
                                    return value_188(value_191, value_194, value_196)
                                return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c), (state, capture0, capture1, capture2,))
                            value_197 = _roots.keep(value_188(value_183, value_185, value_187))
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_177, value_178, value_179, value_180, value_181, value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _roots.keep(_Vector([value_200], 1))
                            local_t2p_l1508_b6b480bde9_201 = _roots.bind(_Cell(value_201))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_203 = _roots.keep(local_t2p_l1508_b6b480bde9_201)
                        value_204 = value_203
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_172, value_174, value_176, value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = value_206
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_150, value_208)
            except (_Return, _Thrown) as _stmt_error:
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
                value_210 = local_t2p_l1496_8947c97303_30.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l1492_348720cefc_14.get()
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("rest")
                _stmt_stack[-1].append(value_216)
                value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_218)
                if value_219:
                    value_221 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                    _stmt_stack[-1].append(value_221)
                    value_222 = _Cell(value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = _Cell("processSchema")
                    _stmt_stack[-1].append(value_223)
                    value_224 = _Cell("processSchema")
                    _stmt_stack[-1].append(value_224)
                    value_225 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_222, value_223, value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_227)
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_229 = local_t2p_l1492_348720cefc_14.get()
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell("rest")
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l1488_22110936e9_4.get()
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_238 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_238)
                                    local_t2p_l1509_b53483743d_238 = value_238
                                    _roots.scopes[-1].append(local_t2p_l1509_b53483743d_238)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_240 = local_t2p_l1509_b53483743d_238
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = local_t2p_l1490_39ba8a5477_6.get()
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_241, value_243)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_245 = local_t2p_l1509_b53483743d_238
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell("path")
                                    _stmt_stack[-1].append(value_247)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_248 = _Vector([], 0)
                                            local_t2p_l1510_6138a3bfe8_248 = _roots.bind(_Cell(value_248))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_250 = _roots.keep(local_t2p_l1510_6138a3bfe8_248)
                                            value_251 = _Cell(value_250)
                                            _stmt_stack[-1].append(value_251)
                                            value_252 = local_t2p_l1490_39ba8a5477_6.get()
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = _Cell("path")
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_253, value_254)
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = _Cell(value_255)
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_251, value_256)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_258 = local_t2p_l1510_6138a3bfe8_248.get()
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = local_t2p_l1494_94e871ed7a_22
                                            value_260 = _Cell(value_259)
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = value_258.capacity
                                            try:
                                                value_258.cells.append(_Cell(value_261))
                                                value_263 = len(value_258.cells)
                                                value_258.capacity = value_262 if value_263 <= value_262 else max(value_263, max(1, value_262 * 2))
                                                if value_258.capacity != value_262:
                                                    value_258.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_264 = _roots.keep(local_t2p_l1510_6138a3bfe8_248)
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = local_t2p_l1488_22110936e9_4.get()
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _Cell(value_266)
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = _Cell("target")
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_267, value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = _Cell(value_269)
                                            _stmt_stack[-1].append(value_270)
                                            value_271 = "openapi-3.0"
                                            value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = _Cell(value_272)
                                            _stmt_stack[-1].append(value_273)
                                            value_274 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_270, value_273)
                                            value_275 = value_274
                                            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                                            _stmt_stack[-1].append(value_276)
                                            value_277 = _Cell(value_276)
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_277)
                                            if value_278:
                                                def value_280():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_281 = local_t2p_l1492_348720cefc_14.get()
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = _Cell(value_281)
                                                            _stmt_stack[-1].append(value_282)
                                                            value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = _Cell("items")
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_284, value_285)
                                                            _stmt_stack[-1].append(value_286)
                                                            value_287 = _Cell(value_286)
                                                            _stmt_stack[-1].append(value_287)
                                                            value_288 = _Cell("length")
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_287, value_288)
                                                            _stmt_stack[-1].append(value_289)
                                                            value_290 = _Cell(value_289)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = _roots.keep(_Vector([value_290], 1))
                                                            local_t2p_l1511_ccf4a2c3c8_291 = _roots.bind(_Cell(value_291))
                                                        value_293 = _roots.keep(local_t2p_l1511_ccf4a2c3c8_291)
                                                        value_294 = value_293
                                                    return value_294
                                                value_295 = _roots.keep(value_280())
                                                value_296 = _Cell(value_295)
                                                _stmt_stack[-1].append(value_296)
                                                value_297 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_296)
                                                _stmt_stack[-1].append(value_297)
                                                value_279 = value_297
                                            else:
                                                def value_298():
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_299 = _Vector([], 0)
                                                            local_t2p_l1512_9bdb08a4b7_299 = _roots.bind(_Cell(value_299))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_301 = _roots.keep(local_t2p_l1512_9bdb08a4b7_299)
                                                        value_302 = value_301
                                                    return value_302
                                                value_303 = _roots.keep(value_298())
                                                value_304 = _Cell(value_303)
                                                _stmt_stack[-1].append(value_304)
                                                value_305 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_304)
                                                _stmt_stack[-1].append(value_305)
                                                value_279 = value_305
                                            value_306 = _Cell(value_279)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_265, value_306)
                                        value_308 = _roots.keep(local_t2p_l1510_6138a3bfe8_248)
                                        value_309 = value_308
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _Cell(value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_246, value_247, value_312)
                                value_314 = local_t2p_l1509_b53483743d_238
                                value_315 = value_314
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = _roots.keep(_Vector([value_235, value_237, value_316], 3))
                            local_t2p_l1513_dfad8940a9_317 = _roots.bind(_Cell(value_317))
                        value_319 = _roots.keep(local_t2p_l1513_dfad8940a9_317)
                        value_320 = value_319
                    value_321 = _Cell(value_320)
                    _stmt_stack[-1].append(value_321)
                    value_322 = _Cell("processSchema")
                    _stmt_stack[-1].append(value_322)
                    value_323 = _Cell(True)
                    _stmt_stack[-1].append(value_323)
                    value_324 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_226, value_228, value_321, value_322, value_323)
                    _stmt_stack[-1].append(value_324)
                    value_220 = value_324
                else:
                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_325)
                    value_220 = value_325
                value_326 = _Cell(value_220)
                _stmt_stack[-1].append(value_326)
                value_327 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_211, value_326)
            _stmt_stack.append([])
            try:
                value_328 = local_t2p_l1497_9cb091352b_34.get()
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell(value_328)
                _stmt_stack[-1].append(value_329)
                value_330 = local_t2p_l1492_348720cefc_14.get()
                _stmt_stack[-1].append(value_330)
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell("items")
                _stmt_stack[-1].append(value_334)
                value_335 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_333, value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell("length")
                _stmt_stack[-1].append(value_337)
                value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_336, value_337)
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_329, value_339)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_341 = local_t2p_l1497_9cb091352b_34.get()
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = 0.0
                        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_345,))
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell("Gt")
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_344, value_347, value_348)
                        value_350 = value_349
                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_350,))
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_352)
                        value_354 = value_353
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_354:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_355 = _Cell("item")
                                _stmt_stack[-1].append(value_355)
                                value_356 = _Cell(False)
                                _stmt_stack[-1].append(value_356)
                                value_357 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_355, value_356)
                                _stmt_stack[-1].append(value_357)
                                local_t2p_l1514_fb6db232c5_357 = value_357
                                _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_357)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_359 = _Cell("optional")
                                _stmt_stack[-1].append(value_359)
                                value_360 = _Cell(False)
                                _stmt_stack[-1].append(value_360)
                                value_361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_359, value_360)
                                _stmt_stack[-1].append(value_361)
                                local_t2p_l1515_03dadc0f6a_361 = value_361
                                _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_361)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_363 = local_t2p_l1514_fb6db232c5_357
                                value_364 = _Cell(value_363)
                                _stmt_stack[-1].append(value_364)
                                value_365 = local_t2p_l1492_348720cefc_14.get()
                                _stmt_stack[-1].append(value_365)
                                value_366 = _Cell(value_365)
                                _stmt_stack[-1].append(value_366)
                                value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                _stmt_stack[-1].append(value_367)
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = _Cell("items")
                                _stmt_stack[-1].append(value_369)
                                value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_368, value_369)
                                _stmt_stack[-1].append(value_370)
                                value_371 = _Cell(value_370)
                                _stmt_stack[-1].append(value_371)
                                value_372 = local_t2p_l1497_9cb091352b_34.get()
                                _stmt_stack[-1].append(value_372)
                                value_373 = _Cell(value_372)
                                _stmt_stack[-1].append(value_373)
                                value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                                _stmt_stack[-1].append(value_374)
                                value_375 = _Cell(value_374)
                                _stmt_stack[-1].append(value_375)
                                value_376 = 1.0
                                value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_376,))
                                _stmt_stack[-1].append(value_377)
                                value_378 = _Cell(value_377)
                                _stmt_stack[-1].append(value_378)
                                value_379 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_375, value_378)
                                _stmt_stack[-1].append(value_379)
                                value_380 = _Cell(value_379)
                                _stmt_stack[-1].append(value_380)
                                value_381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_371, value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = _Cell(value_381)
                                _stmt_stack[-1].append(value_382)
                                value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_382)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_384 = local_t2p_l1515_03dadc0f6a_361
                                value_385 = _Cell(value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = local_t2p_l1488_22110936e9_4.get()
                                _stmt_stack[-1].append(value_386)
                                value_387 = _Cell(value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = _Cell("io")
                                _stmt_stack[-1].append(value_388)
                                value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_387, value_388)
                                _stmt_stack[-1].append(value_389)
                                value_390 = _Cell(value_389)
                                _stmt_stack[-1].append(value_390)
                                value_391 = "input"
                                value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
                                _stmt_stack[-1].append(value_392)
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                value_394 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_390, value_393)
                                value_395 = value_394
                                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_395,))
                                _stmt_stack[-1].append(value_396)
                                value_397 = _Cell(value_396)
                                _stmt_stack[-1].append(value_397)
                                value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_397)
                                if value_398:
                                    value_400 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374")
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = _Cell("inputOptin")
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = _Cell("function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}")
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell(True)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = _Cell(True)
                                    _stmt_stack[-1].append(value_405)
                                    def value_406():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_406()
                                        return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
                                    value_407 = _roots.keep(value_406())
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_400, value_401, value_402, value_403, value_404, value_405, value_408)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = _Cell(value_411)
                                    _stmt_stack[-1].append(value_412)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_413 = local_t2p_l1514_fb6db232c5_357
                                            value_414 = _Cell(value_413)
                                            _stmt_stack[-1].append(value_414)
                                            value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = _Cell(value_415)
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _roots.keep(_Vector([value_416], 1))
                                            local_t2p_l1516_06f61a9aa2_417 = _roots.bind(_Cell(value_417))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_419 = _roots.keep(local_t2p_l1516_06f61a9aa2_417)
                                        value_420 = value_419
                                    value_421 = _Cell(value_420)
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = _Cell("inputOptin")
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = _Cell(True)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_410, value_412, value_421, value_422, value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(True)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_426, value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _Cell(value_428)
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_425, value_429)
                                    value_431 = not (value_430)
                                    value_432 = value_431
                                    value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_432,))
                                    _stmt_stack[-1].append(value_433)
                                    value_399 = value_433
                                else:
                                    value_434 = local_t2p_l1514_fb6db232c5_357
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435)
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    value_438 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_437, value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = _Cell(value_439)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = _Cell("optout")
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_440, value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell(value_442)
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = "optional"
                                    value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_444,))
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_443, value_446)
                                    value_448 = value_447
                                    value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_448,))
                                    _stmt_stack[-1].append(value_449)
                                    value_399 = value_449
                                value_450 = _Cell(value_399)
                                _stmt_stack[-1].append(value_450)
                                value_451 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_385, value_450)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_452 = local_t2p_l1515_03dadc0f6a_361
                                value_453 = _Cell(value_452)
                                _stmt_stack[-1].append(value_453)
                                value_454 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_453)
                                _stmt_stack[-1].append(value_454)
                                value_455 = _Cell(value_454)
                                _stmt_stack[-1].append(value_455)
                                value_456 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_455)
                                value_457 = not (value_456)
                                value_458 = value_457
                                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_458,))
                                _stmt_stack[-1].append(value_459)
                                value_460 = _Cell(value_459)
                                _stmt_stack[-1].append(value_460)
                                value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_460)
                                if value_461:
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
                                        value_462 = local_t2p_l1497_9cb091352b_34.get()
                                        _stmt_stack[-1].append(value_462)
                                        value_463 = _Cell(value_462)
                                        _stmt_stack[-1].append(value_463)
                                        value_464 = _Cell("minItems")
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_463, value_464)
                                        _stmt_stack[-1].append(value_465)
                                        value_466 = _Cell(value_465)
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_466)
                                        _stmt_stack[-1].append(value_467)
                                        local_t2p_l1517_e1e7112b94_467 = value_467
                                        _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_467)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_469 = local_t2p_l1517_e1e7112b94_467
                                        value_470 = _Cell(value_469)
                                        _stmt_stack[-1].append(value_470)
                                        value_471 = _Cell(-1.0)
                                        _stmt_stack[-1].append(value_471)
                                        value_472 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_470, value_471)
                                        _stmt_stack[-1].append(value_472)
                                        local_t2p_l1518_a18278d261_472 = value_472
                                        _roots.scopes[-1].append(local_t2p_l1518_a18278d261_472)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_474 = local_t2p_l1497_9cb091352b_34.get()
                                        _stmt_stack[-1].append(value_474)
                                        value_475 = _Cell(value_474)
                                        _stmt_stack[-1].append(value_475)
                                        value_476 = local_t2p_l1518_a18278d261_472
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_475, value_477)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_479 = local_t2p_l1517_e1e7112b94_467
                                    value_480 = value_479
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_481 = local_t2p_l1498_b2674d39a4_38.get()
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell(value_481)
                _stmt_stack[-1].append(value_482)
                value_483 = local_t2p_l1492_348720cefc_14.get()
                _stmt_stack[-1].append(value_483)
                value_484 = _Cell(value_483)
                _stmt_stack[-1].append(value_484)
                value_485 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell(value_485)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell("items")
                _stmt_stack[-1].append(value_487)
                value_488 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_486, value_487)
                _stmt_stack[-1].append(value_488)
                value_489 = _Cell(value_488)
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell("length")
                _stmt_stack[-1].append(value_490)
                value_491 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_489, value_490)
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_482, value_492)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_494 = local_t2p_l1499_42784488eb_42
                value_495 = _Cell(value_494)
                _stmt_stack[-1].append(value_495)
                value_496 = local_t2p_l1492_348720cefc_14.get()
                _stmt_stack[-1].append(value_496)
                value_497 = _Cell(value_496)
                _stmt_stack[-1].append(value_497)
                value_498 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell(value_498)
                _stmt_stack[-1].append(value_499)
                value_500 = _Cell("rest")
                _stmt_stack[-1].append(value_500)
                value_501 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_499, value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_502)
                value_504 = not (value_503)
                value_505 = value_504
                value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_505,))
                _stmt_stack[-1].append(value_506)
                value_507 = _Cell(value_506)
                _stmt_stack[-1].append(value_507)
                value_508 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_495, value_507)
            except (_Return, _Thrown) as _stmt_error:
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
                value_509 = local_t2p_l1488_22110936e9_4.get()
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell(value_509)
                _stmt_stack[-1].append(value_510)
                value_511 = _Cell("target")
                _stmt_stack[-1].append(value_511)
                value_512 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_510, value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = "draft-2020-12"
                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell(value_515)
                _stmt_stack[-1].append(value_516)
                value_517 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_513, value_516)
                value_518 = value_517
                value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_518,))
                _stmt_stack[-1].append(value_519)
                value_520 = _Cell(value_519)
                _stmt_stack[-1].append(value_520)
                value_521 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_520)
                if value_521:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_522 = local_t2p_l1491_dd7adf9f24_10.get()
                                _stmt_stack[-1].append(value_522)
                                value_523 = _Cell(value_522)
                                _stmt_stack[-1].append(value_523)
                                value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_523)
                                _stmt_stack[-1].append(value_524)
                                local_t2p_l1519_3a6d5b8c39_524 = value_524
                                _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_524)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_526 = "prefixItems"
                                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_526,))
                                local_t2p_l1520_c39725d8eb_527 = value_527
                                _roots.scopes[-1].append(local_t2p_l1520_c39725d8eb_527)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_529 = local_t2p_l1495_4f1b626b35_26.get()
                                    _stmt_stack[-1].append(value_529)
                                    value_530 = _Cell(value_529)
                                    _stmt_stack[-1].append(value_530)
                                    value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530)
                                    _stmt_stack[-1].append(value_531)
                                    local_t2p_l1521_01997123cb_531 = value_531
                                    _roots.scopes[-1].append(local_t2p_l1521_01997123cb_531)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_533 = local_t2p_l1519_3a6d5b8c39_524
                                    value_534 = _Cell(value_533)
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = local_t2p_l1520_c39725d8eb_527
                                    value_536 = _Cell(value_535)
                                    _stmt_stack[-1].append(value_536)
                                    value_537 = local_t2p_l1521_01997123cb_531
                                    value_538 = _Cell(value_537)
                                    _stmt_stack[-1].append(value_538)
                                    value_539 = _Cell(True)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_534, value_536, value_538, value_539)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_541 = local_t2p_l1521_01997123cb_531
                                value_542 = value_541
                            value_543 = _roots.keep(value_542)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_544 = local_t2p_l1499_42784488eb_42
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_547)
                        if value_548:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_549 = local_t2p_l1491_dd7adf9f24_10.get()
                                        _stmt_stack[-1].append(value_549)
                                        value_550 = _Cell(value_549)
                                        _stmt_stack[-1].append(value_550)
                                        value_551 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_550)
                                        _stmt_stack[-1].append(value_551)
                                        local_t2p_l1522_212f692a1a_551 = value_551
                                        _roots.scopes[-1].append(local_t2p_l1522_212f692a1a_551)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_553 = "items"
                                        value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_553,))
                                        local_t2p_l1523_60ece38d42_554 = value_554
                                        _roots.scopes[-1].append(local_t2p_l1523_60ece38d42_554)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_556 = False
                                            value_557 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_556,))
                                            local_t2p_l1524_0d5aecad37_557 = value_557
                                            _roots.scopes[-1].append(local_t2p_l1524_0d5aecad37_557)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_559 = local_t2p_l1522_212f692a1a_551
                                            value_560 = _Cell(value_559)
                                            _stmt_stack[-1].append(value_560)
                                            value_561 = local_t2p_l1523_60ece38d42_554
                                            value_562 = _Cell(value_561)
                                            _stmt_stack[-1].append(value_562)
                                            value_563 = local_t2p_l1524_0d5aecad37_557
                                            value_564 = _Cell(value_563)
                                            _stmt_stack[-1].append(value_564)
                                            value_565 = _Cell(True)
                                            _stmt_stack[-1].append(value_565)
                                            value_566 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_560, value_562, value_564, value_565)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_567 = local_t2p_l1524_0d5aecad37_557
                                        value_568 = value_567
                                    value_569 = _roots.keep(value_568)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_570 = local_t2p_l1496_8947c97303_30.get()
                                _stmt_stack[-1].append(value_570)
                                value_571 = _Cell(value_570)
                                _stmt_stack[-1].append(value_571)
                                value_572 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_571)
                                _stmt_stack[-1].append(value_572)
                                value_573 = _Cell(value_572)
                                _stmt_stack[-1].append(value_573)
                                value_574 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_573)
                                if value_574:
                                    with _roots.heap.statement_context:
                                        def value_575():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_576 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_576)
                                                    value_577 = _Cell(value_576)
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_577)
                                                    _stmt_stack[-1].append(value_578)
                                                    local_t2p_l1525_6ce5f32d6a_578 = value_578
                                                    _roots.scopes[-1].append(local_t2p_l1525_6ce5f32d6a_578)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_580 = "items"
                                                    value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_580,))
                                                    local_t2p_l1526_ae5860fdbb_581 = value_581
                                                    _roots.scopes[-1].append(local_t2p_l1526_ae5860fdbb_581)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_583 = local_t2p_l1496_8947c97303_30.get()
                                                        _stmt_stack[-1].append(value_583)
                                                        value_584 = _Cell(value_583)
                                                        _stmt_stack[-1].append(value_584)
                                                        value_585 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_584)
                                                        _stmt_stack[-1].append(value_585)
                                                        local_t2p_l1527_b5c3df7bb0_585 = value_585
                                                        _roots.scopes[-1].append(local_t2p_l1527_b5c3df7bb0_585)
                                                    with _roots.heap.statement_context:
                                                        value_587 = local_t2p_l1525_6ce5f32d6a_578
                                                        value_588 = _Cell(value_587)
                                                        _stmt_stack[-1].append(value_588)
                                                        value_589 = local_t2p_l1526_ae5860fdbb_581
                                                        value_590 = _Cell(value_589)
                                                        _stmt_stack[-1].append(value_590)
                                                        value_591 = local_t2p_l1527_b5c3df7bb0_585
                                                        value_592 = _Cell(value_591)
                                                        _stmt_stack[-1].append(value_592)
                                                        value_593 = _Cell(True)
                                                        _stmt_stack[-1].append(value_593)
                                                        value_594 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_588, value_590, value_592, value_593)
                                                    value_595 = local_t2p_l1527_b5c3df7bb0_585
                                                    value_596 = value_595
                                                value_597 = _roots.keep(value_596)
                                            return value_597
                                        value_598 = _roots.keep(value_575())
                                else:
                                    pass
                    _stmt_stack.append([])
                    try:
                        value_599 = local_t2p_l1497_9cb091352b_34.get()
                        _stmt_stack[-1].append(value_599)
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        value_601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_600)
                        _stmt_stack[-1].append(value_601)
                        value_602 = _Cell(value_601)
                        _stmt_stack[-1].append(value_602)
                        value_603 = 0.0
                        value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_603,))
                        _stmt_stack[-1].append(value_604)
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = _Cell("Gt")
                        _stmt_stack[-1].append(value_606)
                        value_607 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_602, value_605, value_606)
                        value_608 = value_607
                        value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_608,))
                        _stmt_stack[-1].append(value_609)
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_610)
                        if value_611:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_612 = local_t2p_l1491_dd7adf9f24_10.get()
                                        _stmt_stack[-1].append(value_612)
                                        value_613 = _Cell(value_612)
                                        _stmt_stack[-1].append(value_613)
                                        value_614 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_613)
                                        _stmt_stack[-1].append(value_614)
                                        local_t2p_l1528_573427bb05_614 = value_614
                                        _roots.scopes[-1].append(local_t2p_l1528_573427bb05_614)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_616 = "minItems"
                                        value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_616,))
                                        local_t2p_l1529_2cdfe32e2a_617 = value_617
                                        _roots.scopes[-1].append(local_t2p_l1529_2cdfe32e2a_617)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_619 = local_t2p_l1497_9cb091352b_34.get()
                                            _stmt_stack[-1].append(value_619)
                                            value_620 = _Cell(value_619)
                                            _stmt_stack[-1].append(value_620)
                                            value_621 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_620)
                                            _stmt_stack[-1].append(value_621)
                                            local_t2p_l1530_bff00b1b89_621 = value_621
                                            _roots.scopes[-1].append(local_t2p_l1530_bff00b1b89_621)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_623 = local_t2p_l1528_573427bb05_614
                                            value_624 = _Cell(value_623)
                                            _stmt_stack[-1].append(value_624)
                                            value_625 = local_t2p_l1529_2cdfe32e2a_617
                                            value_626 = _Cell(value_625)
                                            _stmt_stack[-1].append(value_626)
                                            value_627 = local_t2p_l1530_bff00b1b89_621
                                            value_628 = _Cell(value_627)
                                            _stmt_stack[-1].append(value_628)
                                            value_629 = _Cell(True)
                                            _stmt_stack[-1].append(value_629)
                                            value_630 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_624, value_626, value_628, value_629)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_631 = local_t2p_l1530_bff00b1b89_621
                                        value_632 = value_631
                                    value_633 = _roots.keep(value_632)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_634 = local_t2p_l1499_42784488eb_42
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                        _stmt_stack[-1].append(value_636)
                        value_637 = _Cell(value_636)
                        _stmt_stack[-1].append(value_637)
                        value_638 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_637)
                        if value_638:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_639 = local_t2p_l1491_dd7adf9f24_10.get()
                                        _stmt_stack[-1].append(value_639)
                                        value_640 = _Cell(value_639)
                                        _stmt_stack[-1].append(value_640)
                                        value_641 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_640)
                                        _stmt_stack[-1].append(value_641)
                                        local_t2p_l1531_b5bcb4915c_641 = value_641
                                        _roots.scopes[-1].append(local_t2p_l1531_b5bcb4915c_641)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_643 = "maxItems"
                                        value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_643,))
                                        local_t2p_l1532_3de3f6f628_644 = value_644
                                        _roots.scopes[-1].append(local_t2p_l1532_3de3f6f628_644)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_646 = local_t2p_l1498_b2674d39a4_38.get()
                                            _stmt_stack[-1].append(value_646)
                                            value_647 = _Cell(value_646)
                                            _stmt_stack[-1].append(value_647)
                                            value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_647)
                                            _stmt_stack[-1].append(value_648)
                                            local_t2p_l1533_4e7cc570f9_648 = value_648
                                            _roots.scopes[-1].append(local_t2p_l1533_4e7cc570f9_648)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_650 = local_t2p_l1531_b5bcb4915c_641
                                            value_651 = _Cell(value_650)
                                            _stmt_stack[-1].append(value_651)
                                            value_652 = local_t2p_l1532_3de3f6f628_644
                                            value_653 = _Cell(value_652)
                                            _stmt_stack[-1].append(value_653)
                                            value_654 = local_t2p_l1533_4e7cc570f9_648
                                            value_655 = _Cell(value_654)
                                            _stmt_stack[-1].append(value_655)
                                            value_656 = _Cell(True)
                                            _stmt_stack[-1].append(value_656)
                                            value_657 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_651, value_653, value_655, value_656)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_658 = local_t2p_l1533_4e7cc570f9_648
                                        value_659 = value_658
                                    value_660 = _roots.keep(value_659)
                            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_661 = local_t2p_l1488_22110936e9_4.get()
                        _stmt_stack[-1].append(value_661)
                        value_662 = _Cell(value_661)
                        _stmt_stack[-1].append(value_662)
                        value_663 = _Cell("target")
                        _stmt_stack[-1].append(value_663)
                        value_664 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_662, value_663)
                        _stmt_stack[-1].append(value_664)
                        value_665 = _Cell(value_664)
                        _stmt_stack[-1].append(value_665)
                        value_666 = "openapi-3.0"
                        value_667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_666,))
                        _stmt_stack[-1].append(value_667)
                        value_668 = _Cell(value_667)
                        _stmt_stack[-1].append(value_668)
                        value_669 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_665, value_668)
                        value_670 = value_669
                        value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_670,))
                        _stmt_stack[-1].append(value_671)
                        value_672 = _Cell(value_671)
                        _stmt_stack[-1].append(value_672)
                        value_673 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_672)
                        if value_673:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_674 = local_t2p_l1491_dd7adf9f24_10.get()
                                        _stmt_stack[-1].append(value_674)
                                        value_675 = _Cell(value_674)
                                        _stmt_stack[-1].append(value_675)
                                        value_676 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_675)
                                        _stmt_stack[-1].append(value_676)
                                        local_t2p_l1534_2f0126af09_676 = value_676
                                        _roots.scopes[-1].append(local_t2p_l1534_2f0126af09_676)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_678 = "items"
                                        value_679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_678,))
                                        local_t2p_l1535_5856fc5108_679 = value_679
                                        _roots.scopes[-1].append(local_t2p_l1535_5856fc5108_679)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_681():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_682 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_682)
                                                        local_t2p_l1536_d8bb7059b9_682 = value_682
                                                        _roots.scopes[-1].append(local_t2p_l1536_d8bb7059b9_682)
                                                    with _roots.heap.statement_context:
                                                        value_684 = local_t2p_l1536_d8bb7059b9_682
                                                        value_685 = _Cell(value_684)
                                                        _stmt_stack[-1].append(value_685)
                                                        value_686 = _Cell("anyOf")
                                                        _stmt_stack[-1].append(value_686)
                                                        value_687 = local_t2p_l1495_4f1b626b35_26.get()
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = _Cell(value_687)
                                                        _stmt_stack[-1].append(value_688)
                                                        value_689 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_688)
                                                        _stmt_stack[-1].append(value_689)
                                                        value_690 = _Cell(value_689)
                                                        _stmt_stack[-1].append(value_690)
                                                        value_691 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_685, value_686, value_690)
                                                    value_692 = local_t2p_l1536_d8bb7059b9_682
                                                    value_693 = value_692
                                                return value_693
                                            value_694 = _roots.keep(value_681())
                                            local_t2p_l1537_806582c30e_694 = value_694
                                            _roots.scopes[-1].append(local_t2p_l1537_806582c30e_694)
                                        _stmt_stack.append([])
                                        try:
                                            value_696 = local_t2p_l1534_2f0126af09_676
                                            value_697 = _Cell(value_696)
                                            _stmt_stack[-1].append(value_697)
                                            value_698 = local_t2p_l1535_5856fc5108_679
                                            value_699 = _Cell(value_698)
                                            _stmt_stack[-1].append(value_699)
                                            value_700 = local_t2p_l1537_806582c30e_694
                                            value_701 = _Cell(value_700)
                                            _stmt_stack[-1].append(value_701)
                                            value_702 = _Cell(True)
                                            _stmt_stack[-1].append(value_702)
                                            value_703 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_697, value_699, value_701, value_702)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_704 = local_t2p_l1537_806582c30e_694
                                        value_705 = value_704
                                    value_706 = _roots.keep(value_705)
                            with _roots.heap.statement_context:
                                value_707 = local_t2p_l1496_8947c97303_30.get()
                                _stmt_stack[-1].append(value_707)
                                value_708 = _Cell(value_707)
                                _stmt_stack[-1].append(value_708)
                                value_709 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_708)
                                _stmt_stack[-1].append(value_709)
                                value_710 = _Cell(value_709)
                                _stmt_stack[-1].append(value_710)
                                value_711 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_710)
                                if value_711:
                                    with _roots.heap.statement_context:
                                        def value_712():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_713 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_713)
                                                    value_714 = _Cell(value_713)
                                                    _stmt_stack[-1].append(value_714)
                                                    value_715 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_714)
                                                    _stmt_stack[-1].append(value_715)
                                                    value_716 = _Cell(value_715)
                                                    _stmt_stack[-1].append(value_716)
                                                    value_717 = _Cell("items")
                                                    _stmt_stack[-1].append(value_717)
                                                    value_718 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_716, value_717)
                                                    _stmt_stack[-1].append(value_718)
                                                    value_719 = _Cell(value_718)
                                                    _stmt_stack[-1].append(value_719)
                                                    value_720 = _Cell("anyOf")
                                                    _stmt_stack[-1].append(value_720)
                                                    value_721 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_719, value_720)
                                                    _stmt_stack[-1].append(value_721)
                                                    local_t2p_l1538_ad9b9c5e2f_721 = value_721
                                                    _roots.scopes[-1].append(local_t2p_l1538_ad9b9c5e2f_721)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_723 = local_t2p_l1538_ad9b9c5e2f_721
                                                    value_724 = _Cell(value_723)
                                                    _stmt_stack[-1].append(value_724)
                                                    value_725 = "push"
                                                    value_726 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_725,))
                                                    _stmt_stack[-1].append(value_726)
                                                    value_727 = _Cell(value_726)
                                                    _stmt_stack[-1].append(value_727)
                                                    value_728 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_724, value_727)
                                                    _stmt_stack[-1].append(value_728)
                                                    local_t2p_l1539_13f4ece946_728 = value_728
                                                    _roots.scopes[-1].append(local_t2p_l1539_13f4ece946_728)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_730 = local_t2p_l1538_ad9b9c5e2f_721
                                                    value_731 = _Cell(value_730)
                                                    _stmt_stack[-1].append(value_731)
                                                    value_732 = local_t2p_l1539_13f4ece946_728
                                                    value_733 = _Cell(value_732)
                                                    _stmt_stack[-1].append(value_733)
                                                    value_734 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_731, value_733)
                                                    _stmt_stack[-1].append(value_734)
                                                    local_t2p_l1540_6320537a83_734 = value_734
                                                    _roots.scopes[-1].append(local_t2p_l1540_6320537a83_734)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_736 = local_t2p_l1540_6320537a83_734
                                                value_737 = _Cell(value_736)
                                                _stmt_stack[-1].append(value_737)
                                                value_738 = local_t2p_l1538_ad9b9c5e2f_721
                                                value_739 = _Cell(value_738)
                                                _stmt_stack[-1].append(value_739)
                                                value_740 = local_t2p_l1539_13f4ece946_728
                                                value_741 = _Cell(value_740)
                                                _stmt_stack[-1].append(value_741)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_742 = local_t2p_l1496_8947c97303_30.get()
                                                        _stmt_stack[-1].append(value_742)
                                                        value_743 = _Cell(value_742)
                                                        _stmt_stack[-1].append(value_743)
                                                        value_744 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_743)
                                                        _stmt_stack[-1].append(value_744)
                                                        value_745 = _Cell(value_744)
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = _roots.keep(_Vector([value_745], 1))
                                                        local_t2p_l1541_ba1e5be0e1_746 = _roots.bind(_Cell(value_746))
                                                    value_748 = _roots.keep(local_t2p_l1541_ba1e5be0e1_746)
                                                    value_749 = value_748
                                                value_750 = _Cell(value_749)
                                                _stmt_stack[-1].append(value_750)
                                                value_751 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_737, value_739, value_741, value_750)
                                                _stmt_stack[-1].append(value_751)
                                                value_752 = value_751
                                            return value_752
                                        value_753 = _roots.keep(value_712())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_754 = local_t2p_l1497_9cb091352b_34.get()
                                _stmt_stack[-1].append(value_754)
                                value_755 = _Cell(value_754)
                                _stmt_stack[-1].append(value_755)
                                value_756 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_755)
                                _stmt_stack[-1].append(value_756)
                                value_757 = _Cell(value_756)
                                _stmt_stack[-1].append(value_757)
                                value_758 = 0.0
                                value_759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_758,))
                                _stmt_stack[-1].append(value_759)
                                value_760 = _Cell(value_759)
                                _stmt_stack[-1].append(value_760)
                                value_761 = _Cell("Gt")
                                _stmt_stack[-1].append(value_761)
                                value_762 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_757, value_760, value_761)
                                value_763 = value_762
                                value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_763,))
                                _stmt_stack[-1].append(value_764)
                                value_765 = _Cell(value_764)
                                _stmt_stack[-1].append(value_765)
                                value_766 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_765)
                                if value_766:
                                    with _roots.heap.statement_context:
                                        def value_767():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_768 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_768)
                                                    value_769 = _Cell(value_768)
                                                    _stmt_stack[-1].append(value_769)
                                                    value_770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_769)
                                                    _stmt_stack[-1].append(value_770)
                                                    local_t2p_l1542_f50184dca6_770 = value_770
                                                    _roots.scopes[-1].append(local_t2p_l1542_f50184dca6_770)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_772 = "minItems"
                                                    value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_772,))
                                                    local_t2p_l1543_5841177602_773 = value_773
                                                    _roots.scopes[-1].append(local_t2p_l1543_5841177602_773)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_775 = local_t2p_l1497_9cb091352b_34.get()
                                                        _stmt_stack[-1].append(value_775)
                                                        value_776 = _Cell(value_775)
                                                        _stmt_stack[-1].append(value_776)
                                                        value_777 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_776)
                                                        _stmt_stack[-1].append(value_777)
                                                        local_t2p_l1544_fd520a9449_777 = value_777
                                                        _roots.scopes[-1].append(local_t2p_l1544_fd520a9449_777)
                                                    with _roots.heap.statement_context:
                                                        value_779 = local_t2p_l1542_f50184dca6_770
                                                        value_780 = _Cell(value_779)
                                                        _stmt_stack[-1].append(value_780)
                                                        value_781 = local_t2p_l1543_5841177602_773
                                                        value_782 = _Cell(value_781)
                                                        _stmt_stack[-1].append(value_782)
                                                        value_783 = local_t2p_l1544_fd520a9449_777
                                                        value_784 = _Cell(value_783)
                                                        _stmt_stack[-1].append(value_784)
                                                        value_785 = _Cell(True)
                                                        _stmt_stack[-1].append(value_785)
                                                        value_786 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_780, value_782, value_784, value_785)
                                                    value_787 = local_t2p_l1544_fd520a9449_777
                                                    value_788 = value_787
                                                value_789 = _roots.keep(value_788)
                                            return value_789
                                        value_790 = _roots.keep(value_767())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_791 = local_t2p_l1499_42784488eb_42
                                value_792 = _Cell(value_791)
                                _stmt_stack[-1].append(value_792)
                                value_793 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_792)
                                _stmt_stack[-1].append(value_793)
                                value_794 = _Cell(value_793)
                                _stmt_stack[-1].append(value_794)
                                value_795 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_794)
                                if value_795:
                                    with _roots.heap.statement_context:
                                        def value_796():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_797 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_797)
                                                    value_798 = _Cell(value_797)
                                                    _stmt_stack[-1].append(value_798)
                                                    value_799 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_798)
                                                    _stmt_stack[-1].append(value_799)
                                                    local_t2p_l1545_5900c977cb_799 = value_799
                                                    _roots.scopes[-1].append(local_t2p_l1545_5900c977cb_799)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_801 = "maxItems"
                                                    value_802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_801,))
                                                    local_t2p_l1546_4e29da307b_802 = value_802
                                                    _roots.scopes[-1].append(local_t2p_l1546_4e29da307b_802)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_804 = local_t2p_l1498_b2674d39a4_38.get()
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = _Cell(value_804)
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_805)
                                                        _stmt_stack[-1].append(value_806)
                                                        local_t2p_l1547_fc82b9e6d7_806 = value_806
                                                        _roots.scopes[-1].append(local_t2p_l1547_fc82b9e6d7_806)
                                                    with _roots.heap.statement_context:
                                                        value_808 = local_t2p_l1545_5900c977cb_799
                                                        value_809 = _Cell(value_808)
                                                        _stmt_stack[-1].append(value_809)
                                                        value_810 = local_t2p_l1546_4e29da307b_802
                                                        value_811 = _Cell(value_810)
                                                        _stmt_stack[-1].append(value_811)
                                                        value_812 = local_t2p_l1547_fc82b9e6d7_806
                                                        value_813 = _Cell(value_812)
                                                        _stmt_stack[-1].append(value_813)
                                                        value_814 = _Cell(True)
                                                        _stmt_stack[-1].append(value_814)
                                                        value_815 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_809, value_811, value_813, value_814)
                                                    value_816 = local_t2p_l1547_fc82b9e6d7_806
                                                    value_817 = value_816
                                                value_818 = _roots.keep(value_817)
                                            return value_818
                                        value_819 = _roots.keep(value_796())
                                else:
                                    pass
                        else:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_820 = local_t2p_l1491_dd7adf9f24_10.get()
                                        _stmt_stack[-1].append(value_820)
                                        value_821 = _Cell(value_820)
                                        _stmt_stack[-1].append(value_821)
                                        value_822 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_821)
                                        _stmt_stack[-1].append(value_822)
                                        local_t2p_l1548_6a253081ef_822 = value_822
                                        _roots.scopes[-1].append(local_t2p_l1548_6a253081ef_822)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_824 = "items"
                                        value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_824,))
                                        local_t2p_l1549_3e30524fd5_825 = value_825
                                        _roots.scopes[-1].append(local_t2p_l1549_3e30524fd5_825)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_827 = local_t2p_l1495_4f1b626b35_26.get()
                                            _stmt_stack[-1].append(value_827)
                                            value_828 = _Cell(value_827)
                                            _stmt_stack[-1].append(value_828)
                                            value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_828)
                                            _stmt_stack[-1].append(value_829)
                                            local_t2p_l1550_3ce6083f5f_829 = value_829
                                            _roots.scopes[-1].append(local_t2p_l1550_3ce6083f5f_829)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_831 = local_t2p_l1548_6a253081ef_822
                                            value_832 = _Cell(value_831)
                                            _stmt_stack[-1].append(value_832)
                                            value_833 = local_t2p_l1549_3e30524fd5_825
                                            value_834 = _Cell(value_833)
                                            _stmt_stack[-1].append(value_834)
                                            value_835 = local_t2p_l1550_3ce6083f5f_829
                                            value_836 = _Cell(value_835)
                                            _stmt_stack[-1].append(value_836)
                                            value_837 = _Cell(True)
                                            _stmt_stack[-1].append(value_837)
                                            value_838 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_832, value_834, value_836, value_837)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_839 = local_t2p_l1550_3ce6083f5f_829
                                        value_840 = value_839
                                    value_841 = _roots.keep(value_840)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_842 = local_t2p_l1499_42784488eb_42
                                value_843 = _Cell(value_842)
                                _stmt_stack[-1].append(value_843)
                                value_844 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_843)
                                _stmt_stack[-1].append(value_844)
                                value_845 = _Cell(value_844)
                                _stmt_stack[-1].append(value_845)
                                value_846 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_845)
                                if value_846:
                                    with _roots.heap.statement_context:
                                        def value_847():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_848 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_848)
                                                    value_849 = _Cell(value_848)
                                                    _stmt_stack[-1].append(value_849)
                                                    value_850 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_849)
                                                    _stmt_stack[-1].append(value_850)
                                                    local_t2p_l1551_ca47dee3aa_850 = value_850
                                                    _roots.scopes[-1].append(local_t2p_l1551_ca47dee3aa_850)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_852 = "additionalItems"
                                                    value_853 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_852,))
                                                    local_t2p_l1552_aea2c7e525_853 = value_853
                                                    _roots.scopes[-1].append(local_t2p_l1552_aea2c7e525_853)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_855 = False
                                                        value_856 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_855,))
                                                        local_t2p_l1553_65593a3de1_856 = value_856
                                                        _roots.scopes[-1].append(local_t2p_l1553_65593a3de1_856)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_858 = local_t2p_l1551_ca47dee3aa_850
                                                        value_859 = _Cell(value_858)
                                                        _stmt_stack[-1].append(value_859)
                                                        value_860 = local_t2p_l1552_aea2c7e525_853
                                                        value_861 = _Cell(value_860)
                                                        _stmt_stack[-1].append(value_861)
                                                        value_862 = local_t2p_l1553_65593a3de1_856
                                                        value_863 = _Cell(value_862)
                                                        _stmt_stack[-1].append(value_863)
                                                        value_864 = _Cell(True)
                                                        _stmt_stack[-1].append(value_864)
                                                        value_865 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_859, value_861, value_863, value_864)
                                                    value_866 = local_t2p_l1553_65593a3de1_856
                                                    value_867 = value_866
                                                value_868 = _roots.keep(value_867)
                                            return value_868
                                        value_869 = _roots.keep(value_847())
                                else:
                                    with _roots.heap.statement_context:
                                        value_870 = local_t2p_l1496_8947c97303_30.get()
                                        _stmt_stack[-1].append(value_870)
                                        value_871 = _Cell(value_870)
                                        _stmt_stack[-1].append(value_871)
                                        value_872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_871)
                                        _stmt_stack[-1].append(value_872)
                                        value_873 = _Cell(value_872)
                                        _stmt_stack[-1].append(value_873)
                                        value_874 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_873)
                                        if value_874:
                                            def value_875():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_876 = local_t2p_l1491_dd7adf9f24_10.get()
                                                            _stmt_stack[-1].append(value_876)
                                                            value_877 = _Cell(value_876)
                                                            _stmt_stack[-1].append(value_877)
                                                            value_878 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_877)
                                                            _stmt_stack[-1].append(value_878)
                                                            local_t2p_l1554_cf2f9aaa97_878 = value_878
                                                            _roots.scopes[-1].append(local_t2p_l1554_cf2f9aaa97_878)
                                                        try:
                                                            value_880 = "additionalItems"
                                                            value_881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_880,))
                                                            local_t2p_l1555_c640b6518d_881 = value_881
                                                            _roots.scopes[-1].append(local_t2p_l1555_c640b6518d_881)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_883 = local_t2p_l1496_8947c97303_30.get()
                                                                _stmt_stack[-1].append(value_883)
                                                                value_884 = _Cell(value_883)
                                                                _stmt_stack[-1].append(value_884)
                                                                value_885 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_884)
                                                                _stmt_stack[-1].append(value_885)
                                                                local_t2p_l1556_7a531d00b9_885 = value_885
                                                                _roots.scopes[-1].append(local_t2p_l1556_7a531d00b9_885)
                                                            with _roots.heap.statement_context:
                                                                value_887 = local_t2p_l1554_cf2f9aaa97_878
                                                                value_888 = _Cell(value_887)
                                                                _stmt_stack[-1].append(value_888)
                                                                value_889 = local_t2p_l1555_c640b6518d_881
                                                                value_890 = _Cell(value_889)
                                                                _stmt_stack[-1].append(value_890)
                                                                value_891 = local_t2p_l1556_7a531d00b9_885
                                                                value_892 = _Cell(value_891)
                                                                _stmt_stack[-1].append(value_892)
                                                                value_893 = _Cell(True)
                                                                _stmt_stack[-1].append(value_893)
                                                                value_894 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_888, value_890, value_892, value_893)
                                                            value_895 = local_t2p_l1556_7a531d00b9_885
                                                            value_896 = value_895
                                                        value_897 = _roots.keep(value_896)
                                            value_875()
                                        else:
                                            pass
                            with _roots.heap.statement_context:
                                value_898 = local_t2p_l1497_9cb091352b_34.get()
                                _stmt_stack[-1].append(value_898)
                                value_899 = _Cell(value_898)
                                _stmt_stack[-1].append(value_899)
                                value_900 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_899)
                                _stmt_stack[-1].append(value_900)
                                value_901 = _Cell(value_900)
                                _stmt_stack[-1].append(value_901)
                                value_902 = 0.0
                                value_903 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_902,))
                                _stmt_stack[-1].append(value_903)
                                value_904 = _Cell(value_903)
                                _stmt_stack[-1].append(value_904)
                                value_905 = _Cell("Gt")
                                _stmt_stack[-1].append(value_905)
                                value_906 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_901, value_904, value_905)
                                value_907 = value_906
                                value_908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_907,))
                                _stmt_stack[-1].append(value_908)
                                value_909 = _Cell(value_908)
                                _stmt_stack[-1].append(value_909)
                                value_910 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_909)
                                if value_910:
                                    with _roots.heap.statement_context:
                                        def value_911():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_912 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_912)
                                                    value_913 = _Cell(value_912)
                                                    _stmt_stack[-1].append(value_913)
                                                    value_914 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_913)
                                                    _stmt_stack[-1].append(value_914)
                                                    local_t2p_l1557_d39b357e03_914 = value_914
                                                    _roots.scopes[-1].append(local_t2p_l1557_d39b357e03_914)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_916 = "minItems"
                                                    value_917 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_916,))
                                                    local_t2p_l1558_54aa10e485_917 = value_917
                                                    _roots.scopes[-1].append(local_t2p_l1558_54aa10e485_917)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_919 = local_t2p_l1497_9cb091352b_34.get()
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = _Cell(value_919)
                                                        _stmt_stack[-1].append(value_920)
                                                        value_921 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_920)
                                                        _stmt_stack[-1].append(value_921)
                                                        local_t2p_l1559_4bd30f882e_921 = value_921
                                                        _roots.scopes[-1].append(local_t2p_l1559_4bd30f882e_921)
                                                    with _roots.heap.statement_context:
                                                        value_923 = local_t2p_l1557_d39b357e03_914
                                                        value_924 = _Cell(value_923)
                                                        _stmt_stack[-1].append(value_924)
                                                        value_925 = local_t2p_l1558_54aa10e485_917
                                                        value_926 = _Cell(value_925)
                                                        _stmt_stack[-1].append(value_926)
                                                        value_927 = local_t2p_l1559_4bd30f882e_921
                                                        value_928 = _Cell(value_927)
                                                        _stmt_stack[-1].append(value_928)
                                                        value_929 = _Cell(True)
                                                        _stmt_stack[-1].append(value_929)
                                                        value_930 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_924, value_926, value_928, value_929)
                                                    value_931 = local_t2p_l1559_4bd30f882e_921
                                                    value_932 = value_931
                                                value_933 = _roots.keep(value_932)
                                            return value_933
                                        value_934 = _roots.keep(value_911())
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_935 = local_t2p_l1499_42784488eb_42
                                value_936 = _Cell(value_935)
                                _stmt_stack[-1].append(value_936)
                                value_937 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_936)
                                _stmt_stack[-1].append(value_937)
                                value_938 = _Cell(value_937)
                                _stmt_stack[-1].append(value_938)
                                value_939 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_938)
                                if value_939:
                                    with _roots.heap.statement_context:
                                        def value_940():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_941 = local_t2p_l1491_dd7adf9f24_10.get()
                                                    _stmt_stack[-1].append(value_941)
                                                    value_942 = _Cell(value_941)
                                                    _stmt_stack[-1].append(value_942)
                                                    value_943 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_942)
                                                    _stmt_stack[-1].append(value_943)
                                                    local_t2p_l1560_43509ccb20_943 = value_943
                                                    _roots.scopes[-1].append(local_t2p_l1560_43509ccb20_943)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_945 = "maxItems"
                                                    value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_945,))
                                                    local_t2p_l1561_edcb7472f4_946 = value_946
                                                    _roots.scopes[-1].append(local_t2p_l1561_edcb7472f4_946)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_948 = local_t2p_l1498_b2674d39a4_38.get()
                                                        _stmt_stack[-1].append(value_948)
                                                        value_949 = _Cell(value_948)
                                                        _stmt_stack[-1].append(value_949)
                                                        value_950 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_949)
                                                        _stmt_stack[-1].append(value_950)
                                                        local_t2p_l1562_371ed14b4b_950 = value_950
                                                        _roots.scopes[-1].append(local_t2p_l1562_371ed14b4b_950)
                                                    with _roots.heap.statement_context:
                                                        value_952 = local_t2p_l1560_43509ccb20_943
                                                        value_953 = _Cell(value_952)
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = local_t2p_l1561_edcb7472f4_946
                                                        value_955 = _Cell(value_954)
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = local_t2p_l1562_371ed14b4b_950
                                                        value_957 = _Cell(value_956)
                                                        _stmt_stack[-1].append(value_957)
                                                        value_958 = _Cell(True)
                                                        _stmt_stack[-1].append(value_958)
                                                        value_959 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_953, value_955, value_957, value_958)
                                                    value_960 = local_t2p_l1562_371ed14b4b_950
                                                    value_961 = value_960
                                                value_962 = _roots.keep(value_961)
                                            return value_962
                                        value_963 = _roots.keep(value_940())
                                else:
                                    pass
            _stmt_stack.append([])
            try:
                value_964 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786")
                _stmt_stack[-1].append(value_964)
                value_965 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_965)
                value_966 = _Cell(1.0)
                _stmt_stack[-1].append(value_966)
                value_967 = _Cell("function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}")
                _stmt_stack[-1].append(value_967)
                value_968 = _Cell(True)
                _stmt_stack[-1].append(value_968)
                value_969 = _Cell(True)
                _stmt_stack[-1].append(value_969)
                def value_970():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_970()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
                value_971 = _roots.keep(value_970())
                value_972 = _Cell(value_971)
                _stmt_stack[-1].append(value_972)
                value_973 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_964, value_965, value_966, value_967, value_968, value_969, value_972)
                _stmt_stack[-1].append(value_973)
                value_974 = _Cell(value_973)
                _stmt_stack[-1].append(value_974)
                value_975 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_975)
                value_976 = _Cell(value_975)
                _stmt_stack[-1].append(value_976)
                with _roots.heap.scope_context:
                    try:
                        value_977 = local_t2p_l1487_b1015d86fd_3.get()
                        value_978 = _Cell(value_977)
                        value_979 = _Vector([value_978], 1)
                        local_t2p_l1563_0b31a137e5_979 = _roots.bind(_Cell(value_979))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_981 = _roots.keep(local_t2p_l1563_0b31a137e5_979)
                    value_982 = value_981
                value_983 = _Cell(value_982)
                _stmt_stack[-1].append(value_983)
                value_984 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_984)
                value_985 = _Cell(True)
                _stmt_stack[-1].append(value_985)
                value_986 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_974, value_976, value_983, value_984, value_985)
                _stmt_stack[-1].append(value_986)
                value_987 = _Cell(value_986)
                _stmt_stack[-1].append(value_987)
                value_988 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_987)
                _stmt_stack[-1].append(value_988)
                local_t2p_l1564_e5776ec7dd_988 = value_988
                _roots.scopes[-1].append(local_t2p_l1564_e5776ec7dd_988)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_990 = local_t2p_l1500_256fbf4309_46
                value_991 = _Cell(value_990)
                _stmt_stack[-1].append(value_991)
                value_992 = local_t2p_l1564_e5776ec7dd_988
                value_993 = _Cell(value_992)
                _stmt_stack[-1].append(value_993)
                value_994 = _Cell("minimum")
                _stmt_stack[-1].append(value_994)
                value_995 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_993, value_994)
                _stmt_stack[-1].append(value_995)
                value_996 = _Cell(value_995)
                _stmt_stack[-1].append(value_996)
                value_997 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_991, value_996)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_998 = local_t2p_l1501_29f929da22_50
                value_999 = _Cell(value_998)
                _stmt_stack[-1].append(value_999)
                value_1000 = local_t2p_l1564_e5776ec7dd_988
                value_1001 = _Cell(value_1000)
                _stmt_stack[-1].append(value_1001)
                value_1002 = _Cell("maximum")
                _stmt_stack[-1].append(value_1002)
                value_1003 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1001, value_1002)
                _stmt_stack[-1].append(value_1003)
                value_1004 = _Cell(value_1003)
                _stmt_stack[-1].append(value_1004)
                value_1005 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_999, value_1004)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1006 = local_t2p_l1500_256fbf4309_46
                value_1007 = _Cell(value_1006)
                _stmt_stack[-1].append(value_1007)
                value_1008 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1007)
                _stmt_stack[-1].append(value_1008)
                value_1009 = _Cell(value_1008)
                _stmt_stack[-1].append(value_1009)
                value_1010 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_1009)
                value_1011 = value_1010
                value_1012 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1011,))
                _stmt_stack[-1].append(value_1012)
                value_1013 = _Cell(value_1012)
                _stmt_stack[-1].append(value_1013)
                value_1014 = "number"
                value_1015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1014,))
                _stmt_stack[-1].append(value_1015)
                value_1016 = _Cell(value_1015)
                _stmt_stack[-1].append(value_1016)
                value_1017 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1013, value_1016)
                value_1018 = value_1017
                value_1019 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1018,))
                _stmt_stack[-1].append(value_1019)
                value_1020 = _Cell(value_1019)
                _stmt_stack[-1].append(value_1020)
                value_1021 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1020)
                if value_1021:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1022 = local_t2p_l1491_dd7adf9f24_10.get()
                                _stmt_stack[-1].append(value_1022)
                                value_1023 = _Cell(value_1022)
                                _stmt_stack[-1].append(value_1023)
                                value_1024 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1023)
                                _stmt_stack[-1].append(value_1024)
                                local_t2p_l1565_1c867710b4_1024 = value_1024
                                _roots.scopes[-1].append(local_t2p_l1565_1c867710b4_1024)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_1026 = "minItems"
                                value_1027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1026,))
                                local_t2p_l1566_95039040d1_1027 = value_1027
                                _roots.scopes[-1].append(local_t2p_l1566_95039040d1_1027)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1029 = local_t2p_l1500_256fbf4309_46
                                    value_1030 = _Cell(value_1029)
                                    _stmt_stack[-1].append(value_1030)
                                    value_1031 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1030)
                                    _stmt_stack[-1].append(value_1031)
                                    local_t2p_l1567_78e24b75a8_1031 = value_1031
                                    _roots.scopes[-1].append(local_t2p_l1567_78e24b75a8_1031)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1033 = local_t2p_l1565_1c867710b4_1024
                                    value_1034 = _Cell(value_1033)
                                    _stmt_stack[-1].append(value_1034)
                                    value_1035 = local_t2p_l1566_95039040d1_1027
                                    value_1036 = _Cell(value_1035)
                                    _stmt_stack[-1].append(value_1036)
                                    value_1037 = local_t2p_l1567_78e24b75a8_1031
                                    value_1038 = _Cell(value_1037)
                                    _stmt_stack[-1].append(value_1038)
                                    value_1039 = _Cell(True)
                                    _stmt_stack[-1].append(value_1039)
                                    value_1040 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1034, value_1036, value_1038, value_1039)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1041 = local_t2p_l1567_78e24b75a8_1031
                                value_1042 = value_1041
                            value_1043 = _roots.keep(value_1042)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1044 = local_t2p_l1501_29f929da22_50
                value_1045 = _Cell(value_1044)
                _stmt_stack[-1].append(value_1045)
                value_1046 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1045)
                _stmt_stack[-1].append(value_1046)
                value_1047 = _Cell(value_1046)
                _stmt_stack[-1].append(value_1047)
                value_1048 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_1047)
                value_1049 = value_1048
                value_1050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1049,))
                _stmt_stack[-1].append(value_1050)
                value_1051 = _Cell(value_1050)
                _stmt_stack[-1].append(value_1051)
                value_1052 = "number"
                value_1053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1052,))
                _stmt_stack[-1].append(value_1053)
                value_1054 = _Cell(value_1053)
                _stmt_stack[-1].append(value_1054)
                value_1055 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1051, value_1054)
                value_1056 = value_1055
                value_1057 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1056,))
                _stmt_stack[-1].append(value_1057)
                value_1058 = _Cell(value_1057)
                _stmt_stack[-1].append(value_1058)
                value_1059 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1058)
                if value_1059:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1060 = local_t2p_l1491_dd7adf9f24_10.get()
                                _stmt_stack[-1].append(value_1060)
                                value_1061 = _Cell(value_1060)
                                _stmt_stack[-1].append(value_1061)
                                value_1062 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1061)
                                _stmt_stack[-1].append(value_1062)
                                local_t2p_l1568_1f96886123_1062 = value_1062
                                _roots.scopes[-1].append(local_t2p_l1568_1f96886123_1062)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_1064 = "maxItems"
                                value_1065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1064,))
                                local_t2p_l1569_796877d639_1065 = value_1065
                                _roots.scopes[-1].append(local_t2p_l1569_796877d639_1065)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1067 = local_t2p_l1501_29f929da22_50
                                    value_1068 = _Cell(value_1067)
                                    _stmt_stack[-1].append(value_1068)
                                    value_1069 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1068)
                                    _stmt_stack[-1].append(value_1069)
                                    local_t2p_l1570_7c3e50e5c3_1069 = value_1069
                                    _roots.scopes[-1].append(local_t2p_l1570_7c3e50e5c3_1069)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1071 = local_t2p_l1568_1f96886123_1062
                                    value_1072 = _Cell(value_1071)
                                    _stmt_stack[-1].append(value_1072)
                                    value_1073 = local_t2p_l1569_796877d639_1065
                                    value_1074 = _Cell(value_1073)
                                    _stmt_stack[-1].append(value_1074)
                                    value_1075 = local_t2p_l1570_7c3e50e5c3_1069
                                    value_1076 = _Cell(value_1075)
                                    _stmt_stack[-1].append(value_1076)
                                    value_1077 = _Cell(True)
                                    _stmt_stack[-1].append(value_1077)
                                    value_1078 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1072, value_1074, value_1076, value_1077)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1079 = local_t2p_l1570_7c3e50e5c3_1069
                                value_1080 = value_1079
                            value_1081 = _roots.keep(value_1080)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1082 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_1082)
                return value_1082
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1, local_t2p_l1614_dc3e676bc8_2, local_t2p_l1615_5019fb7d16_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eaa76b9981 = True
    with state._heap.frame(state, (local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1, local_t2p_l1614_dc3e676bc8_2, local_t2p_l1615_5019fb7d16_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1615_5019fb7d16_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "number"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e65415169(state, local_t2p_l1826_6cd1953177_0, local_t2p_l1827_f7662526a7_1, local_t2p_l1828_cf725f22ef_2, local_t2p_l1829_2c9532b21a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e65415169"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169, unit_c5fed1039dd5, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e65415169 = True
    with state._heap.frame(state, (local_t2p_l1826_6cd1953177_0, local_t2p_l1827_f7662526a7_1, local_t2p_l1828_cf725f22ef_2, local_t2p_l1829_2c9532b21a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1829_2c9532b21a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1826_6cd1953177_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1827_f7662526a7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1829_2c9532b21a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1829_2c9532b21a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1829_2c9532b21a_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1829_2c9532b21a_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d093b434dc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_37ab14420b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0573c3a8cb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("enumProcessor")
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
