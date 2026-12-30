# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0, unit_00eb3e0eb282, unit_27fa1200fdb8, unit_3fe9f79533a7, unit_9afd73769868, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        from pcc_npm_zod.units.v4.classic import checks_5618dc4382 as unit_9afd73769868
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb.get()
                value_8 = _Cell(value_7)
                value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be.get()
                value_10 = _Cell(value_9)
                value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
                local_t2p_l1162_e6a8369cc0_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l1162_e6a8369cc0_11
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0, unit_521a1f47167b, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_b as unit_521a1f47167b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("globalRegistry")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("../core/registries.js")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e, invoke, clone, state._function_code(unit_521a1f47167b.fn____npm_cache_packages_e149b34141797f1bdf_44b9bc012e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("assignProp")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("../core/util.js")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a(state)
                    def clone():
                        return value_10()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("../core/util.js")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a(state)
                    def clone():
                        return value_17()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _roots.keep(_Vector([value_7, value_14, value_21], 3))
                local_t2p_l1164_4b9bf41520_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l1164_4b9bf41520_22
                _roots.operands[0].append(value_24)
                return value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a = False
def fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_85cba96d8a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab(state, local_t2p_l1362_19ec6714a5_0, local_t2p_l1363_a1cdd80621_1, local_t2p_l1364_02d590daf2_2, local_t2p_l1365_b7974e2deb_3, local_t2p_l1366_2ccc6e7158_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab, unit_a30dd35574e2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b88f8c66ab = True
    with state._heap.frame(state, (local_t2p_l1362_19ec6714a5_0, local_t2p_l1363_a1cdd80621_1, local_t2p_l1364_02d590daf2_2, local_t2p_l1365_b7974e2deb_3, local_t2p_l1366_2ccc6e7158_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1362_19ec6714a5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1366_2ccc6e7158_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1363_a1cdd80621_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1364_02d590daf2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1366_2ccc6e7158_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3(state, local_t2p_l1464_3128207296_0, local_t2p_l1465_f4a0fcda21_1, local_t2p_l1466_d158c475a8_2, local_t2p_l1467_43e691ddd3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3, unit_84a57eab5fce, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_43b6df44c3 = True
    with state._heap.frame(state, (local_t2p_l1464_3128207296_0, local_t2p_l1465_f4a0fcda21_1, local_t2p_l1466_d158c475a8_2, local_t2p_l1467_43e691ddd3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1465_f4a0fcda21_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1467_43e691ddd3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1464_3128207296_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1467_43e691ddd3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1467_43e691ddd3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_229793fbf5(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1494_94e871ed7a_3, local_t2p_l1495_4f1b626b35_4, local_t2p_l1496_8947c97303_5, local_t2p_l1497_9cb091352b_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15, unit_168f5efb5441, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90cdadaa15 = True
    with state._heap.frame(state, (local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1494_94e871ed7a_3, local_t2p_l1495_4f1b626b35_4, local_t2p_l1496_8947c97303_5, local_t2p_l1497_9cb091352b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("unrecognized")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1498_b2674d39a4_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_13, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1497_9cb091352b_6.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("value")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l1499_42784488eb_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l1499_42784488eb_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("isPlainObject")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                value_35 = not (value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_40)
                        raise _Return(value_40)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l1498_b2674d39a4_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l1500_256fbf4309_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1500_256fbf4309_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_51 = _Cell("Object")
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(True)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_51, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l1501_29f929da22_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l1501_29f929da22_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l1501_29f929da22_53
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = "keys"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l1502_4282b984c5_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l1502_4282b984c5_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l1501_29f929da22_53
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l1502_4282b984c5_60
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l1503_c15165fe78_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l1503_c15165fe78_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l1503_c15165fe78_66
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l1501_29f929da22_53
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l1502_4282b984c5_60
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l1497_9cb091352b_6.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("value")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _roots.keep(_Vector([value_78], 1))
                                    local_t2p_l1504_5bcf5dec1c_79 = _roots.bind(_Cell(value_79))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = _roots.keep(local_t2p_l1504_5bcf5dec1c_79)
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = value_84
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l1505_d5ef840ef8_87 = _roots.bind(_Cell(value_87))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l1505_d5ef840ef8_87.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(0.0)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_90, value_91)
                        local_t2p_l1506_64be332e84_92 = value_92
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_94 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_96 = local_t2p_l1506_64be332e84_92
                                            value_97 = value_96 >= 0.0
                                            value_98 = value_97
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_98:
                                            break
                                        try:
                                            def value_99():
                                                nonlocal local_t2p_l1506_64be332e84_92
                                                _stmt_stack.append([])
                                                try:
                                                    value_100 = local_t2p_l1505_d5ef840ef8_87.get()
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = local_t2p_l1506_64be332e84_92
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_101, value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_105)
                                                    local_t2p_l1507_9728d5a870_106 = value_106
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_108 = local_t2p_l1491_dd7adf9f24_0.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = _Cell(value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            local_t2p_l1508_b6b480bde9_110 = value_110
                                                            _roots.scopes[-1].append(local_t2p_l1508_b6b480bde9_110)
                                                        with _roots.heap.statement_context:
                                                            value_112 = local_t2p_l1508_b6b480bde9_110
                                                            value_113 = _Cell(value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = "includes"
                                                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_113, value_116)
                                                            _stmt_stack[-1].append(value_117)
                                                            local_t2p_l1509_b53483743d_117 = value_117
                                                            _roots.scopes[-1].append(local_t2p_l1509_b53483743d_117)
                                                        with _roots.heap.statement_context:
                                                            value_119 = local_t2p_l1508_b6b480bde9_110
                                                            value_120 = _Cell(value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = local_t2p_l1509_b53483743d_117
                                                            value_122 = _Cell(value_121)
                                                            _stmt_stack[-1].append(value_122)
                                                            value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_120, value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            local_t2p_l1510_6138a3bfe8_123 = value_123
                                                            _roots.scopes[-1].append(local_t2p_l1510_6138a3bfe8_123)
                                                        value_125 = local_t2p_l1510_6138a3bfe8_123
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = local_t2p_l1508_b6b480bde9_110
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = local_t2p_l1509_b53483743d_117
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_131 = local_t2p_l1507_9728d5a870_106
                                                                value_132 = value_131
                                                                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                                                value_134 = _Cell(value_133)
                                                                value_135 = _Vector([value_134], 1)
                                                                local_t2p_l1511_ccf4a2c3c8_135 = _roots.bind(_Cell(value_135))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_137 = _roots.keep(local_t2p_l1511_ccf4a2c3c8_135)
                                                            value_138 = value_137
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_126, value_128, value_130, value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = value_140
                                                    value_142 = _Cell(value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                                                    if value_143:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_144 = local_t2p_l1492_348720cefc_1.get()
                                                            _stmt_stack[-1].append(value_144)
                                                            value_145 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                                                            _stmt_stack[-1].append(value_146)
                                                            local_t2p_l1512_9bdb08a4b7_146 = value_146
                                                            _roots.scopes[-1].append(local_t2p_l1512_9bdb08a4b7_146)
                                                        with _roots.heap.statement_context:
                                                            value_148 = local_t2p_l1512_9bdb08a4b7_146
                                                            value_149 = _Cell(value_148)
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = "some"
                                                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = _Cell(value_151)
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_149, value_152)
                                                            _stmt_stack[-1].append(value_153)
                                                            local_t2p_l1513_dfad8940a9_153 = value_153
                                                            _roots.scopes[-1].append(local_t2p_l1513_dfad8940a9_153)
                                                        with _roots.heap.statement_context:
                                                            value_155 = local_t2p_l1512_9bdb08a4b7_146
                                                            value_156 = _Cell(value_155)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = local_t2p_l1513_dfad8940a9_153
                                                            value_158 = _Cell(value_157)
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_156, value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            local_t2p_l1514_fb6db232c5_159 = value_159
                                                            _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_159)
                                                        value_161 = local_t2p_l1514_fb6db232c5_159
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l1512_9bdb08a4b7_146
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = local_t2p_l1513_dfad8940a9_153
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_167 = _Cell("")
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = _Cell("(regex) => regex.test(key)")
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _Cell(False)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = _Cell(True)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = local_t2p_l1507_9728d5a870_106
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                def value_174(capture0):
                                                                    def invoke(argument1, argument2, argument3, argument4):
                                                                        return unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_74add46268(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                    def clone():
                                                                        value_175 = capture0.get()
                                                                        value_176 = _Cell(value_175)
                                                                        return value_174(value_176)
                                                                    return _Function(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_74add46268, invoke, clone, state._function_code(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_74add46268), (state, capture0,))
                                                                value_177 = _roots.keep(value_174(value_173))
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_167, value_168, value_169, value_170, value_171, value_178)
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = _Cell(value_179)
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _roots.keep(_Vector([value_180], 1))
                                                                local_t2p_l1515_03dadc0f6a_181 = _roots.bind(_Cell(value_181))
                                                            value_183 = _roots.keep(local_t2p_l1515_03dadc0f6a_181)
                                                            value_184 = value_183
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_162, value_164, value_166, value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = value_186
                                                    value_188 = _Cell(value_187)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_188)
                                                    if value_189:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_190 = local_t2p_l1498_b2674d39a4_10.get()
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                                                            _stmt_stack[-1].append(value_192)
                                                            local_t2p_l1516_06f61a9aa2_192 = value_192
                                                            _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_192)
                                                        with _roots.heap.statement_context:
                                                            value_194 = local_t2p_l1516_06f61a9aa2_192
                                                            value_195 = _Cell(value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = "push"
                                                            value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = _Cell(value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_195, value_198)
                                                            _stmt_stack[-1].append(value_199)
                                                            local_t2p_l1517_e1e7112b94_199 = value_199
                                                            _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_199)
                                                        with _roots.heap.statement_context:
                                                            value_201 = local_t2p_l1516_06f61a9aa2_192
                                                            value_202 = _Cell(value_201)
                                                            _stmt_stack[-1].append(value_202)
                                                            value_203 = local_t2p_l1517_e1e7112b94_199
                                                            value_204 = _Cell(value_203)
                                                            _stmt_stack[-1].append(value_204)
                                                            value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_202, value_204)
                                                            _stmt_stack[-1].append(value_205)
                                                            local_t2p_l1518_a18278d261_205 = value_205
                                                            _roots.scopes[-1].append(local_t2p_l1518_a18278d261_205)
                                                        value_207 = local_t2p_l1518_a18278d261_205
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = local_t2p_l1516_06f61a9aa2_192
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = local_t2p_l1517_e1e7112b94_199
                                                        value_212 = _Cell(value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_213 = local_t2p_l1507_9728d5a870_106
                                                                value_214 = value_213
                                                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                                value_216 = _Cell(value_215)
                                                                value_217 = _Vector([value_216], 1)
                                                                local_t2p_l1519_3a6d5b8c39_217 = _roots.bind(_Cell(value_217))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_219 = _roots.keep(local_t2p_l1519_3a6d5b8c39_217)
                                                            value_220 = value_219
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_208, value_210, value_212, value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = value_222
                                            value_99()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_224():
                                                nonlocal local_t2p_l1506_64be332e84_92
                                                _stmt_stack.append([])
                                                try:
                                                    value_225 = local_t2p_l1505_d5ef840ef8_87.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = local_t2p_l1506_64be332e84_92
                                                    value_228 = value_227 + 1.0
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_226, value_229)
                                                    local_t2p_l1506_64be332e84_92 = value_230
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_224()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_95:
                                if value_95.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1520_c39725d8eb_230 = _roots.bind(_Cell(value_95.value))
                                        with _roots.heap.statement_context:
                                            value_232 = None
                                            try:
                                                try:
                                                    def value_234():
                                                        nonlocal local_t2p_l1506_64be332e84_92
                                                        with _roots.heap.statement_context:
                                                            value_235 = local_t2p_l1505_d5ef840ef8_87.get()
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = _Cell(value_235)
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_236)
                                                    value_234()
                                                except _Thrown as value_233:
                                                    if value_233.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1521_01997123cb_237 = _roots.bind(_Cell(value_233.value))
                                                    else:
                                                        raise
                                            except BaseException as value_233:
                                                value_232 = value_233
                                            if not isinstance(value_232, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_232):
                                                        pass
                                                except BaseException as value_233:
                                                    value_232 = value_233
                                            if value_232 is not None:
                                                raise value_232
                                        _stmt_stack.append([])
                                        try:
                                            value_239 = local_t2p_l1520_c39725d8eb_230.get()
                                            _stmt_stack[-1].append(value_239)
                                            raise _Thrown("_exception_e18b50ad06c684", value_239, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_95:
                            value_94 = value_95
                        if not isinstance(value_94, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_94):
                                    _stmt_stack.append([])
                                    try:
                                        value_240 = local_t2p_l1505_d5ef840ef8_87.get()
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_241)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_95:
                                value_94 = value_95
                        if value_94 is not None:
                            raise value_94
            _stmt_stack.append([])
            try:
                value_243 = local_t2p_l1498_b2674d39a4_10.get()
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("length")
                _stmt_stack[-1].append(value_247)
                value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_246, value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                if value_250:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_251 = local_t2p_l1497_9cb091352b_6.get()
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell("issues")
                                _stmt_stack[-1].append(value_253)
                                value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                                _stmt_stack[-1].append(value_254)
                                local_t2p_l1522_212f692a1a_254 = value_254
                                _roots.scopes[-1].append(local_t2p_l1522_212f692a1a_254)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_256 = local_t2p_l1522_212f692a1a_254
                                value_257 = _Cell(value_256)
                                _stmt_stack[-1].append(value_257)
                                value_258 = "push"
                                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                _stmt_stack[-1].append(value_259)
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_257, value_260)
                                _stmt_stack[-1].append(value_261)
                                local_t2p_l1523_60ece38d42_261 = value_261
                                _roots.scopes[-1].append(local_t2p_l1523_60ece38d42_261)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_263 = local_t2p_l1522_212f692a1a_254
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = local_t2p_l1523_60ece38d42_261
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_264, value_266)
                                _stmt_stack[-1].append(value_267)
                                local_t2p_l1524_0d5aecad37_267 = value_267
                                _roots.scopes[-1].append(local_t2p_l1524_0d5aecad37_267)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_269 = local_t2p_l1524_0d5aecad37_267
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l1522_212f692a1a_254
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = local_t2p_l1523_60ece38d42_261
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_275 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_275)
                                            local_t2p_l1525_6ce5f32d6a_275 = value_275
                                            _roots.scopes[-1].append(local_t2p_l1525_6ce5f32d6a_275)
                                        with _roots.heap.statement_context:
                                            value_277 = local_t2p_l1525_6ce5f32d6a_275
                                            value_278 = _Cell(value_277)
                                            _stmt_stack[-1].append(value_278)
                                            value_279 = _Cell("code")
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = "unrecognized_keys"
                                            value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = _Cell(value_281)
                                            _stmt_stack[-1].append(value_282)
                                            value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_278, value_279, value_282)
                                        with _roots.heap.statement_context:
                                            value_284 = local_t2p_l1525_6ce5f32d6a_275
                                            value_285 = _Cell(value_284)
                                            _stmt_stack[-1].append(value_285)
                                            value_286 = _Cell("keys")
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = local_t2p_l1498_b2674d39a4_10.get()
                                            _stmt_stack[-1].append(value_287)
                                            value_288 = _Cell(value_287)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                                            _stmt_stack[-1].append(value_289)
                                            value_290 = _Cell(value_289)
                                            _stmt_stack[-1].append(value_290)
                                            value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_285, value_286, value_290)
                                        with _roots.heap.statement_context:
                                            value_292 = local_t2p_l1525_6ce5f32d6a_275
                                            value_293 = _Cell(value_292)
                                            _stmt_stack[-1].append(value_293)
                                            value_294 = _Cell("input")
                                            _stmt_stack[-1].append(value_294)
                                            value_295 = local_t2p_l1497_9cb091352b_6.get()
                                            _stmt_stack[-1].append(value_295)
                                            value_296 = _Cell(value_295)
                                            _stmt_stack[-1].append(value_296)
                                            value_297 = _Cell("value")
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_296, value_297)
                                            _stmt_stack[-1].append(value_298)
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_293, value_294, value_299)
                                        with _roots.heap.statement_context:
                                            value_301 = local_t2p_l1525_6ce5f32d6a_275
                                            value_302 = _Cell(value_301)
                                            _stmt_stack[-1].append(value_302)
                                            value_303 = _Cell("inst")
                                            _stmt_stack[-1].append(value_303)
                                            value_304 = local_t2p_l1493_3e03d262cd_2.get()
                                            _stmt_stack[-1].append(value_304)
                                            value_305 = _Cell(value_304)
                                            _stmt_stack[-1].append(value_305)
                                            value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = _Cell(value_306)
                                            _stmt_stack[-1].append(value_307)
                                            value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_302, value_303, value_307)
                                        value_309 = local_t2p_l1525_6ce5f32d6a_275
                                        value_310 = value_309
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _roots.keep(_Vector([value_311], 1))
                                    local_t2p_l1526_ae5860fdbb_312 = _roots.bind(_Cell(value_312))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_314 = _roots.keep(local_t2p_l1526_ae5860fdbb_312)
                                value_315 = value_314
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_270, value_272, value_274, value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = value_317
                    except (_Return, _Thrown) as _stmt_error:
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
                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_319)
                raise _Return(value_319)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2aba67fb1d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RECOGNIZED_KEYS")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a = False
def fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a, unit_e027055a89dc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c00a7b3f5a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603(state)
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
