# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743 = False
def fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743(state, local_t2p_l69768_b8aba285d5_0, local_t2p_l69769_b846844d83_1, local_t2p_l69770_84fe39dacc_2, local_t2p_l69771_d46e2b2cec_3, local_t2p_l69772_29cc702bef_4, local_t2p_l69773_32613ad520_5, local_t2p_l69774_c9484677a4_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743, unit_3a0f796b655e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_1 as unit_3a0f796b655e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743 = True
    with state._heap.frame(state, (local_t2p_l69768_b8aba285d5_0, local_t2p_l69769_b846844d83_1, local_t2p_l69770_84fe39dacc_2, local_t2p_l69771_d46e2b2cec_3, local_t2p_l69772_29cc702bef_4, local_t2p_l69773_32613ad520_5, local_t2p_l69774_c9484677a4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l69768_b8aba285d5_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69769_b846844d83_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l69770_84fe39dacc_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l69774_c9484677a4_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69771_d46e2b2cec_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69772_29cc702bef_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l69773_32613ad520_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l69774_c9484677a4_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f(state, value_9, value_11, value_13, value_15, value_18, value_21, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_33e017ff4b = False
def fn____npm_cache_packages_40d85676dee7ae0556_33e017ff4b(state, local_t2p_l69835_0953d38c77_0, local_t2p_l69836_a6016fbabb_1, local_t2p_l69837_0e63836a80_2, local_t2p_l69838_5c34afce1d_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_33e017ff4b"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_33e017ff4b, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_33e017ff4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_33e017ff4b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l69835_0953d38c77_0, local_t2p_l69836_a6016fbabb_1, local_t2p_l69837_0e63836a80_2, local_t2p_l69838_5c34afce1d_3, _leaf_result))

_linked_fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03 = False
def fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03(state, local_t2p_l69933_d8372f14fe_0, local_t2p_l69934_6b8989d857_1, local_t2p_l69935_73bf25cb5a_2, local_t2p_l69936_9d425aff37_3, local_t2p_l69937_30a68a2ac9_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03, unit_1034c6c2af5e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_8 as unit_1034c6c2af5e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03 = True
    with state._heap.frame(state, (local_t2p_l69933_d8372f14fe_0, local_t2p_l69934_6b8989d857_1, local_t2p_l69935_73bf25cb5a_2, local_t2p_l69936_9d425aff37_3, local_t2p_l69937_30a68a2ac9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69933_d8372f14fe_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69937_30a68a2ac9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69934_6b8989d857_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69935_73bf25cb5a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69936_9d425aff37_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69937_30a68a2ac9_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l69937_30a68a2ac9_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l69937_30a68a2ac9_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3b21f575bb(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_2e40949366 = False
def fn____npm_cache_packages_40d85676dee7ae0556_2e40949366(state, local_t2p_l70132_8435bd4886_0, local_t2p_l70133_7c2ebb8dc1_1, local_t2p_l70134_9a93912621_2, local_t2p_l70135_e109663058_3, local_t2p_l70136_41229b2ff0_4, local_t2p_l70137_61692f45fa_5, local_t2p_l70138_ed84e08ffb_6, local_t2p_l70139_4bdf6a4001_7, local_t2p_l70140_e0b560f662_8):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_2e40949366"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_2e40949366, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_2e40949366:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_2e40949366 = True
    with state._heap.frame(state, (local_t2p_l70132_8435bd4886_0, local_t2p_l70133_7c2ebb8dc1_1, local_t2p_l70134_9a93912621_2, local_t2p_l70135_e109663058_3, local_t2p_l70136_41229b2ff0_4, local_t2p_l70137_61692f45fa_5, local_t2p_l70138_ed84e08ffb_6, local_t2p_l70139_4bdf6a4001_7, local_t2p_l70140_e0b560f662_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("type")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l70141_e7f0a2a843_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l70141_e7f0a2a843_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = _Cell("config")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l70142_8a48a41ad7_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l70142_8a48a41ad7_21.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = _Cell("children")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l70143_443b9c1ece_30 = value_30
                _roots.scopes[-1].append(local_t2p_l70143_443b9c1ece_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l70143_443b9c1ece_30
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = _Cell("propName")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l70144_b241209782_39 = _roots.bind(_Cell(value_39))
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l70144_b241209782_39.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = _Cell("props")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l70145_60642a4a4e_48 = _roots.bind(_Cell(value_48))
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l70145_60642a4a4e_48.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = _Cell("key")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l70146_bc7853e6c5_57 = _roots.bind(_Cell(value_57))
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l70146_bc7853e6c5_57.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = _Cell("childrenLength")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l70147_1063c724a3_66 = _roots.bind(_Cell(value_66))
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l70147_1063c724a3_66.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_71)
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = _Cell("childArray")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l70148_3d0a404b9d_75 = _roots.bind(_Cell(value_75))
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l70148_3d0a404b9d_75.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_80)
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = _Cell("i")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                local_t2p_l70149_e72b99ca24_84 = _roots.bind(_Cell(value_84))
            except (_Return, _Thrown) as _stmt_error:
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
                value_86 = local_t2p_l70149_e72b99ca24_84.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_89)
            except (_Return, _Thrown) as _stmt_error:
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
                value_91 = _Cell("arguments")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                local_t2p_l70150_a37cb1276a_93 = _roots.bind(_Cell(value_93))
            except (_Return, _Thrown) as _stmt_error:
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
                value_95 = local_t2p_l70141_e7f0a2a843_12.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l70138_ed84e08ffb_6.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_96, value_99)
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l70142_8a48a41ad7_21.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l70139_4bdf6a4001_7.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _storage._copy_722c8d56560652(value_103, False)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_105)
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l70143_443b9c1ece_30
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l70140_e0b560f662_8.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _storage._copy_722c8d56560652(value_109, False)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_108, value_111)
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l70150_a37cb1276a_93.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l70134_9a93912621_2.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                with _roots.heap.scope_context:
                    try:
                        value_117 = local_t2p_l70141_e7f0a2a843_12.get()
                        value_118 = _Cell(value_117)
                        value_119 = local_t2p_l70142_8a48a41ad7_21.get()
                        value_120 = _Cell(value_119)
                        value_121 = local_t2p_l70143_443b9c1ece_30
                        value_122 = _Cell(value_121)
                        value_123 = _Vector([value_118, value_120, value_122], 3)
                        local_t2p_l70151_a034d43b00_123 = _roots.bind(_Cell(value_123))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = _roots.keep(local_t2p_l70151_a034d43b00_123)
                    value_126 = value_125
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(True)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l70135_e109663058_3.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _storage._copy_722c8d56560652(value_129, False)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_116, value_127, value_128, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_133)
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = local_t2p_l70145_60642a4a4e_48.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_137)
                        local_t2p_l70152_bf1df65de3_137 = value_137
                        _roots.scopes[-1].append(local_t2p_l70152_bf1df65de3_137)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = local_t2p_l70152_bf1df65de3_137
                    value_140 = _storage._copy_722c8d56560652(value_139, False)
                    _stmt_stack[-1].append(value_140)
                    value_141 = value_140
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_136, value_142)
            except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l70146_bc7853e6c5_57.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_145, value_147)
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = local_t2p_l70142_8a48a41ad7_21.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("config")
                _stmt_stack[-1].append(value_153)
                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_152, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_150, value_155)
                value_157 = not (value_156)
                value_158 = value_157
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_158,))
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160)
                if value_161:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_162():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_163 = 0.0
                                                            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_163,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = value_165
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = local_t2p_l70142_8a48a41ad7_21.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell("config")
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_169, value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = _Cell("key")
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = _Cell(value_174)
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_167, value_175)
                                                    value_177 = not (value_176)
                                                    value_178 = value_177
                                                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                                    _stmt_stack[-1].append(value_179)
                                                    local_t2p_l70153_7c3c300268_179 = value_179
                                                    _roots.scopes[-1].append(local_t2p_l70153_7c3c300268_179)
                                                value_181 = local_t2p_l70153_7c3c300268_179
                                                value_182 = _storage._copy_722c8d56560652(value_181, False)
                                                _stmt_stack[-1].append(value_182)
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183)
                                                if value_184:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_186 = ""
                                                                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = local_t2p_l70142_8a48a41ad7_21.get()
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell("config")
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_190, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _Cell(value_192)
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = _Cell("key")
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_193, value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = _Cell(value_195)
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_188, value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                local_t2p_l70154_74b710f55e_197 = value_197
                                                                _roots.scopes[-1].append(local_t2p_l70154_74b710f55e_197)
                                                            with _roots.heap.statement_context:
                                                                value_199 = local_t2p_l70146_bc7853e6c5_57.get()
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = local_t2p_l70154_74b710f55e_197
                                                                value_202 = _storage._copy_722c8d56560652(value_201, False)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_200, value_203)
                                                            value_205 = local_t2p_l70154_74b710f55e_197
                                                            value_206 = _storage._copy_722c8d56560652(value_205, False)
                                                            _stmt_stack[-1].append(value_206)
                                                            value_207 = value_206
                                                        value_208 = _roots.keep(value_207)
                                                    value_185 = value_208
                                                else:
                                                    value_209 = local_t2p_l70153_7c3c300268_179
                                                    value_210 = _storage._copy_722c8d56560652(value_209, False)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_185 = value_210
                                                value_211 = _roots.keep(value_185)
                                            return value_211
                                        value_212 = _roots.keep(value_162())
                                    value_213 = local_t2p_l70142_8a48a41ad7_21.get()
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell("config")
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_214, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = value_216
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_218)
                                _stmt_stack[-1].append(value_219)
                                local_t2p_l70155_7f6b36aa88_219 = _roots.bind(_Cell(value_219))
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_221 = local_t2p_l70155_7f6b36aa88_219.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _storage._copy_722c8d56560652(value_221, False)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_223)
                                        value_225 = value_224
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_225:
                                        break
                                    try:
                                        def value_226():
                                            _stmt_stack.append([])
                                            try:
                                                value_227 = local_t2p_l70144_b241209782_39.get()
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = _Cell(value_227)
                                                _stmt_stack[-1].append(value_228)
                                                value_229 = local_t2p_l70155_7f6b36aa88_219.get()
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = _storage._copy_722c8d56560652(value_229, False)
                                                _stmt_stack[-1].append(value_230)
                                                value_231 = _Cell(value_230)
                                                _stmt_stack[-1].append(value_231)
                                                value_232 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_231)
                                                _stmt_stack[-1].append(value_232)
                                                value_233 = _Cell(value_232)
                                                _stmt_stack[-1].append(value_233)
                                                value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_228, value_233)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                                value_235 = local_t2p_l70132_8435bd4886_0.get()
                                                                _stmt_stack[-1].append(value_235)
                                                                value_236 = _Cell(value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = _Cell("hasOwnProperty")
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_236, value_237)
                                                                _stmt_stack[-1].append(value_238)
                                                                local_t2p_l70156_2763b0805d_238 = value_238
                                                                _roots.scopes[-1].append(local_t2p_l70156_2763b0805d_238)
                                                            with _roots.heap.statement_context:
                                                                value_240 = local_t2p_l70156_2763b0805d_238
                                                                value_241 = _storage._copy_722c8d56560652(value_240, False)
                                                                _stmt_stack[-1].append(value_241)
                                                                value_242 = _Cell(value_241)
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = "call"
                                                                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = _Cell(value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_242, value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                local_t2p_l70157_bdbd7ee043_246 = value_246
                                                                _roots.scopes[-1].append(local_t2p_l70157_bdbd7ee043_246)
                                                            with _roots.heap.statement_context:
                                                                value_248 = local_t2p_l70156_2763b0805d_238
                                                                value_249 = _storage._copy_722c8d56560652(value_248, False)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = local_t2p_l70157_bdbd7ee043_246
                                                                value_252 = _storage._copy_722c8d56560652(value_251, False)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_250, value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                local_t2p_l70158_16cf6521de_254 = value_254
                                                                _roots.scopes[-1].append(local_t2p_l70158_16cf6521de_254)
                                                            value_256 = local_t2p_l70158_16cf6521de_254
                                                            value_257 = _storage._copy_722c8d56560652(value_256, False)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = _Cell(value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = local_t2p_l70156_2763b0805d_238
                                                            value_260 = _storage._copy_722c8d56560652(value_259, False)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = local_t2p_l70157_bdbd7ee043_246
                                                            value_263 = _storage._copy_722c8d56560652(value_262, False)
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_265 = local_t2p_l70142_8a48a41ad7_21.get()
                                                                    _stmt_stack[-1].append(value_265)
                                                                    value_266 = _Cell(value_265)
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = _Cell("config")
                                                                    _stmt_stack[-1].append(value_267)
                                                                    value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_266, value_267)
                                                                    _stmt_stack[-1].append(value_268)
                                                                    value_269 = _Cell(value_268)
                                                                    _stmt_stack[-1].append(value_269)
                                                                    value_270 = local_t2p_l70144_b241209782_39.get()
                                                                    _stmt_stack[-1].append(value_270)
                                                                    value_271 = _Cell(value_270)
                                                                    _stmt_stack[-1].append(value_271)
                                                                    value_272 = _Cell("propName")
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_271, value_272)
                                                                    _stmt_stack[-1].append(value_273)
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = _roots.keep(_Vector([value_269, value_274], 2))
                                                                    local_t2p_l70159_8737513952_275 = _roots.bind(_Cell(value_275))
                                                                value_277 = _roots.keep(local_t2p_l70159_8737513952_275)
                                                                value_278 = value_277
                                                            value_279 = _Cell(value_278)
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_258, value_261, value_264, value_279)
                                                            _stmt_stack[-1].append(value_280)
                                                            value_281 = value_280
                                                        local_t2p_l70160_075765802b_281 = _roots.bind(_Cell(value_281))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_283 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_283:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_284 = local_t2p_l70160_075765802b_281.get()
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = _storage._copy_722c8d56560652(value_284, False)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_286)
                                                                    if value_287:
                                                                        with _roots.heap.statement_context:
                                                                            value_288 = "key"
                                                                            value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                                                            _stmt_stack[-1].append(value_289)
                                                                            value_290 = _Cell(value_289)
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = local_t2p_l70144_b241209782_39.get()
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = _Cell(value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = _Cell("propName")
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_292, value_293)
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = _Cell(value_294)
                                                                            _stmt_stack[-1].append(value_295)
                                                                            value_296 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_290, value_295)
                                                                            value_297 = not (value_296)
                                                                            value_298 = value_297
                                                                            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_298,))
                                                                            _stmt_stack[-1].append(value_299)
                                                                            local_t2p_l70160_075765802b_281.value = _storage._store_722c8d56560652(local_t2p_l70160_075765802b_281.value, value_299)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_300 = local_t2p_l70160_075765802b_281.get()
                                                                    _stmt_stack[-1].append(value_300)
                                                                    value_301 = _storage._copy_722c8d56560652(value_300, False)
                                                                    _stmt_stack[-1].append(value_301)
                                                                    value_302 = _Cell(value_301)
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_302)
                                                                    if value_303:
                                                                        with _roots.heap.statement_context:
                                                                            value_304 = "__self"
                                                                            value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                                                                            _stmt_stack[-1].append(value_305)
                                                                            value_306 = _Cell(value_305)
                                                                            _stmt_stack[-1].append(value_306)
                                                                            value_307 = local_t2p_l70144_b241209782_39.get()
                                                                            _stmt_stack[-1].append(value_307)
                                                                            value_308 = _Cell(value_307)
                                                                            _stmt_stack[-1].append(value_308)
                                                                            value_309 = _Cell("propName")
                                                                            _stmt_stack[-1].append(value_309)
                                                                            value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_308, value_309)
                                                                            _stmt_stack[-1].append(value_310)
                                                                            value_311 = _Cell(value_310)
                                                                            _stmt_stack[-1].append(value_311)
                                                                            value_312 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_306, value_311)
                                                                            value_313 = not (value_312)
                                                                            value_314 = value_313
                                                                            value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_314,))
                                                                            _stmt_stack[-1].append(value_315)
                                                                            local_t2p_l70160_075765802b_281.value = _storage._store_722c8d56560652(local_t2p_l70160_075765802b_281.value, value_315)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_316 = local_t2p_l70160_075765802b_281.get()
                                                                    _stmt_stack[-1].append(value_316)
                                                                    value_317 = _storage._copy_722c8d56560652(value_316, False)
                                                                    _stmt_stack[-1].append(value_317)
                                                                    value_318 = _Cell(value_317)
                                                                    _stmt_stack[-1].append(value_318)
                                                                    value_319 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_318)
                                                                    if value_319:
                                                                        with _roots.heap.statement_context:
                                                                            value_320 = "__source"
                                                                            value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = _Cell(value_321)
                                                                            _stmt_stack[-1].append(value_322)
                                                                            value_323 = local_t2p_l70144_b241209782_39.get()
                                                                            _stmt_stack[-1].append(value_323)
                                                                            value_324 = _Cell(value_323)
                                                                            _stmt_stack[-1].append(value_324)
                                                                            value_325 = _Cell("propName")
                                                                            _stmt_stack[-1].append(value_325)
                                                                            value_326 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_324, value_325)
                                                                            _stmt_stack[-1].append(value_326)
                                                                            value_327 = _Cell(value_326)
                                                                            _stmt_stack[-1].append(value_327)
                                                                            value_328 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_322, value_327)
                                                                            value_329 = not (value_328)
                                                                            value_330 = value_329
                                                                            value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_330,))
                                                                            _stmt_stack[-1].append(value_331)
                                                                            local_t2p_l70160_075765802b_281.value = _storage._store_722c8d56560652(local_t2p_l70160_075765802b_281.value, value_331)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_332 = local_t2p_l70160_075765802b_281.get()
                                                                    _stmt_stack[-1].append(value_332)
                                                                    value_333 = _storage._copy_722c8d56560652(value_332, False)
                                                                    _stmt_stack[-1].append(value_333)
                                                                    value_334 = _Cell(value_333)
                                                                    _stmt_stack[-1].append(value_334)
                                                                    value_335 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_334)
                                                                    if value_335:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_336 = local_t2p_l70145_60642a4a4e_48.get()
                                                                                    _stmt_stack[-1].append(value_336)
                                                                                    value_337 = _Cell(value_336)
                                                                                    _stmt_stack[-1].append(value_337)
                                                                                    value_338 = _Cell("props")
                                                                                    _stmt_stack[-1].append(value_338)
                                                                                    value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_337, value_338)
                                                                                    _stmt_stack[-1].append(value_339)
                                                                                    local_t2p_l70161_61452d04f4_339 = value_339
                                                                                    _roots.scopes[-1].append(local_t2p_l70161_61452d04f4_339)
                                                                                with _roots.heap.statement_context:
                                                                                    value_341 = local_t2p_l70144_b241209782_39.get()
                                                                                    _stmt_stack[-1].append(value_341)
                                                                                    value_342 = _Cell(value_341)
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = _Cell("propName")
                                                                                    _stmt_stack[-1].append(value_343)
                                                                                    value_344 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_342, value_343)
                                                                                    _stmt_stack[-1].append(value_344)
                                                                                    local_t2p_l70162_0d50e79f60_344 = value_344
                                                                                    _roots.scopes[-1].append(local_t2p_l70162_0d50e79f60_344)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_346 = local_t2p_l70142_8a48a41ad7_21.get()
                                                                                        _stmt_stack[-1].append(value_346)
                                                                                        value_347 = _Cell(value_346)
                                                                                        _stmt_stack[-1].append(value_347)
                                                                                        value_348 = _Cell("config")
                                                                                        _stmt_stack[-1].append(value_348)
                                                                                        value_349 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_347, value_348)
                                                                                        _stmt_stack[-1].append(value_349)
                                                                                        value_350 = _Cell(value_349)
                                                                                        _stmt_stack[-1].append(value_350)
                                                                                        value_351 = local_t2p_l70144_b241209782_39.get()
                                                                                        _stmt_stack[-1].append(value_351)
                                                                                        value_352 = _Cell(value_351)
                                                                                        _stmt_stack[-1].append(value_352)
                                                                                        value_353 = _Cell("propName")
                                                                                        _stmt_stack[-1].append(value_353)
                                                                                        value_354 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_352, value_353)
                                                                                        _stmt_stack[-1].append(value_354)
                                                                                        value_355 = _Cell(value_354)
                                                                                        _stmt_stack[-1].append(value_355)
                                                                                        value_356 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_350, value_355)
                                                                                        _stmt_stack[-1].append(value_356)
                                                                                        local_t2p_l70163_edf1cd486e_356 = value_356
                                                                                        _roots.scopes[-1].append(local_t2p_l70163_edf1cd486e_356)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_358 = local_t2p_l70161_61452d04f4_339
                                                                                        value_359 = _storage._copy_722c8d56560652(value_358, False)
                                                                                        _stmt_stack[-1].append(value_359)
                                                                                        value_360 = _Cell(value_359)
                                                                                        _stmt_stack[-1].append(value_360)
                                                                                        value_361 = local_t2p_l70162_0d50e79f60_344
                                                                                        value_362 = _storage._copy_722c8d56560652(value_361, False)
                                                                                        _stmt_stack[-1].append(value_362)
                                                                                        value_363 = _Cell(value_362)
                                                                                        _stmt_stack[-1].append(value_363)
                                                                                        value_364 = local_t2p_l70163_edf1cd486e_356
                                                                                        value_365 = _storage._copy_722c8d56560652(value_364, False)
                                                                                        _stmt_stack[-1].append(value_365)
                                                                                        value_366 = _Cell(value_365)
                                                                                        _stmt_stack[-1].append(value_366)
                                                                                        value_367 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_367)
                                                                                        value_368 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_360, value_363, value_366, value_367)
                                                                                    value_369 = local_t2p_l70163_edf1cd486e_356
                                                                                    value_370 = _storage._copy_722c8d56560652(value_369, False)
                                                                                    _stmt_stack[-1].append(value_370)
                                                                                    value_371 = value_370
                                                                                value_372 = _roots.keep(value_371)
                                                                            local_t2p_l70160_075765802b_281.value = _storage._store_722c8d56560652(local_t2p_l70160_075765802b_281.value, value_372)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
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
                                                    value_373 = local_t2p_l70160_075765802b_281.get()
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = _storage._copy_722c8d56560652(value_373, False)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = value_374
                                        value_226()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_376 = local_t2p_l70147_1063c724a3_66.get()
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = local_t2p_l70150_a37cb1276a_93.get()
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell("arguments")
                _stmt_stack[-1].append(value_380)
                value_381 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_379, value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell("length")
                _stmt_stack[-1].append(value_383)
                value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_382, value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = 2.0
                value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_386,))
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_385, value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_377, value_390)
            except (_Return, _Thrown) as _stmt_error:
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
                value_392 = 1.0
                value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_392,))
                _stmt_stack[-1].append(value_393)
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = local_t2p_l70147_1063c724a3_66.get()
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell("childrenLength")
                _stmt_stack[-1].append(value_397)
                value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_396, value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_394, value_399)
                value_401 = value_400
                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_401,))
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_403)
                if value_404:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_405 = local_t2p_l70145_60642a4a4e_48.get()
                                _stmt_stack[-1].append(value_405)
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = _Cell("props")
                                _stmt_stack[-1].append(value_407)
                                value_408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_406, value_407)
                                _stmt_stack[-1].append(value_408)
                                local_t2p_l70164_56a1725519_408 = value_408
                                _roots.scopes[-1].append(local_t2p_l70164_56a1725519_408)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_410 = "children"
                                value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                                local_t2p_l70165_104d42e9c6_411 = value_411
                                _roots.scopes[-1].append(local_t2p_l70165_104d42e9c6_411)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_413 = local_t2p_l70143_443b9c1ece_30
                                    value_414 = _Cell(value_413)
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = _Cell("children")
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_414, value_415)
                                    _stmt_stack[-1].append(value_416)
                                    local_t2p_l70166_9d3f2a2ac1_416 = value_416
                                    _roots.scopes[-1].append(local_t2p_l70166_9d3f2a2ac1_416)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_418 = local_t2p_l70164_56a1725519_408
                                    value_419 = _storage._copy_722c8d56560652(value_418, False)
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = _Cell(value_419)
                                    _stmt_stack[-1].append(value_420)
                                    value_421 = local_t2p_l70165_104d42e9c6_411
                                    value_422 = _storage._copy_722c8d56560652(value_421, False)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = _Cell(value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = local_t2p_l70166_9d3f2a2ac1_416
                                    value_425 = _storage._copy_722c8d56560652(value_424, False)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(True)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_420, value_423, value_426, value_427)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_429 = local_t2p_l70166_9d3f2a2ac1_416
                                value_430 = _storage._copy_722c8d56560652(value_429, False)
                                _stmt_stack[-1].append(value_430)
                                value_431 = value_430
                            value_432 = _roots.keep(value_431)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_433 = 1.0
                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_433,))
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = local_t2p_l70147_1063c724a3_66.get()
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("childrenLength")
                        _stmt_stack[-1].append(value_438)
                        value_439 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_437, value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = _Cell("Lt")
                        _stmt_stack[-1].append(value_441)
                        value_442 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_435, value_440, value_441)
                        value_443 = value_442
                        value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_443,))
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_445)
                        if value_446:
                            with _roots.heap.statement_context:
                                _stmt_stack.append([])
                                try:
                                    value_447 = local_t2p_l70148_3d0a404b9d_75.get()
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = _Cell(value_447)
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = _Cell("Array")
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = _Cell(True)
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_449, value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = _Cell(value_451)
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = _Cell(value_453)
                                    _stmt_stack[-1].append(value_454)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_455 = local_t2p_l70147_1063c724a3_66.get()
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = _Cell(value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = _Cell("childrenLength")
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_456, value_457)
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = _Cell(value_458)
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = _roots.keep(_Vector([value_459], 1))
                                            local_t2p_l70167_0a9ad0f3f9_460 = _roots.bind(_Cell(value_460))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_462 = _roots.keep(local_t2p_l70167_0a9ad0f3f9_460)
                                        value_463 = value_462
                                    value_464 = _Cell(value_463)
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = _Cell("Array")
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell(True)
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_452, value_454, value_464, value_465, value_466)
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_448, value_468)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_470 = local_t2p_l70149_e72b99ca24_84.get()
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell(value_470)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = 0.0
                                    value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_472,))
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = _Cell(value_473)
                                    _stmt_stack[-1].append(value_474)
                                    value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_471, value_474)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        _stmt_stack.append([])
                                        try:
                                            value_476 = local_t2p_l70149_e72b99ca24_84.get()
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = _Cell(value_476)
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = _Cell("i")
                                            _stmt_stack[-1].append(value_478)
                                            value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_477, value_478)
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = _Cell(value_479)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = local_t2p_l70147_1063c724a3_66.get()
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = _Cell(value_481)
                                            _stmt_stack[-1].append(value_482)
                                            value_483 = _Cell("childrenLength")
                                            _stmt_stack[-1].append(value_483)
                                            value_484 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_482, value_483)
                                            _stmt_stack[-1].append(value_484)
                                            value_485 = _Cell(value_484)
                                            _stmt_stack[-1].append(value_485)
                                            value_486 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_486)
                                            value_487 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_480, value_485, value_486)
                                            value_488 = value_487
                                            value_489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_488,))
                                            _stmt_stack[-1].append(value_489)
                                            value_490 = _Cell(value_489)
                                            _stmt_stack[-1].append(value_490)
                                            value_491 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_490)
                                            value_492 = value_491
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_492:
                                            break
                                        try:
                                            def value_493():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_494 = local_t2p_l70148_3d0a404b9d_75.get()
                                                            _stmt_stack[-1].append(value_494)
                                                            value_495 = _Cell(value_494)
                                                            _stmt_stack[-1].append(value_495)
                                                            value_496 = _Cell("childArray")
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_495, value_496)
                                                            _stmt_stack[-1].append(value_497)
                                                            local_t2p_l70168_007adc510f_497 = value_497
                                                            _roots.scopes[-1].append(local_t2p_l70168_007adc510f_497)
                                                        with _roots.heap.statement_context:
                                                            value_499 = local_t2p_l70149_e72b99ca24_84.get()
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = _Cell(value_499)
                                                            _stmt_stack[-1].append(value_500)
                                                            value_501 = _Cell("i")
                                                            _stmt_stack[-1].append(value_501)
                                                            value_502 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_500, value_501)
                                                            _stmt_stack[-1].append(value_502)
                                                            local_t2p_l70169_1a83808d12_502 = value_502
                                                            _roots.scopes[-1].append(local_t2p_l70169_1a83808d12_502)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_504 = local_t2p_l70150_a37cb1276a_93.get()
                                                                _stmt_stack[-1].append(value_504)
                                                                value_505 = _Cell(value_504)
                                                                _stmt_stack[-1].append(value_505)
                                                                value_506 = _Cell("arguments")
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_505, value_506)
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = _Cell(value_507)
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = local_t2p_l70149_e72b99ca24_84.get()
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = _Cell(value_509)
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = _Cell("i")
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_510, value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                value_513 = _Cell(value_512)
                                                                _stmt_stack[-1].append(value_513)
                                                                value_514 = 2.0
                                                                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_514,))
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = _Cell(value_515)
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_513, value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = _Cell(value_517)
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_508, value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                local_t2p_l70170_46dd90a413_519 = value_519
                                                                _roots.scopes[-1].append(local_t2p_l70170_46dd90a413_519)
                                                            with _roots.heap.statement_context:
                                                                value_521 = local_t2p_l70168_007adc510f_497
                                                                value_522 = _storage._copy_722c8d56560652(value_521, False)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = _Cell(value_522)
                                                                _stmt_stack[-1].append(value_523)
                                                                value_524 = local_t2p_l70169_1a83808d12_502
                                                                value_525 = _storage._copy_722c8d56560652(value_524, False)
                                                                _stmt_stack[-1].append(value_525)
                                                                value_526 = _Cell(value_525)
                                                                _stmt_stack[-1].append(value_526)
                                                                value_527 = local_t2p_l70170_46dd90a413_519
                                                                value_528 = _storage._copy_722c8d56560652(value_527, False)
                                                                _stmt_stack[-1].append(value_528)
                                                                value_529 = _Cell(value_528)
                                                                _stmt_stack[-1].append(value_529)
                                                                value_530 = _Cell(True)
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_523, value_526, value_529, value_530)
                                                            value_532 = local_t2p_l70170_46dd90a413_519
                                                            value_533 = _storage._copy_722c8d56560652(value_532, False)
                                                            _stmt_stack[-1].append(value_533)
                                                            value_534 = value_533
                                                        value_535 = _roots.keep(value_534)
                                            value_493()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_536():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_537 = local_t2p_l70149_e72b99ca24_84.get()
                                                            _stmt_stack[-1].append(value_537)
                                                            value_538 = _Cell(value_537)
                                                            _stmt_stack[-1].append(value_538)
                                                            value_539 = _Cell("i")
                                                            _stmt_stack[-1].append(value_539)
                                                            value_540 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_538, value_539)
                                                            _stmt_stack[-1].append(value_540)
                                                            value_541 = _Cell(value_540)
                                                            _stmt_stack[-1].append(value_541)
                                                            value_542 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_541)
                                                            _stmt_stack[-1].append(value_542)
                                                            local_t2p_l70171_adf029f614_542 = value_542
                                                            _roots.scopes[-1].append(local_t2p_l70171_adf029f614_542)
                                                        with _roots.heap.statement_context:
                                                            value_544 = local_t2p_l70171_adf029f614_542
                                                            value_545 = _storage._copy_722c8d56560652(value_544, False)
                                                            _stmt_stack[-1].append(value_545)
                                                            value_546 = _Cell(value_545)
                                                            _stmt_stack[-1].append(value_546)
                                                            value_547 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_547)
                                                            value_548 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_546, value_547)
                                                            _stmt_stack[-1].append(value_548)
                                                            local_t2p_l70172_a50202b900_548 = value_548
                                                            _roots.scopes[-1].append(local_t2p_l70172_a50202b900_548)
                                                        with _roots.heap.statement_context:
                                                            value_550 = local_t2p_l70149_e72b99ca24_84.get()
                                                            _stmt_stack[-1].append(value_550)
                                                            value_551 = _Cell(value_550)
                                                            _stmt_stack[-1].append(value_551)
                                                            value_552 = local_t2p_l70172_a50202b900_548
                                                            value_553 = _storage._copy_722c8d56560652(value_552, False)
                                                            _stmt_stack[-1].append(value_553)
                                                            value_554 = _Cell(value_553)
                                                            _stmt_stack[-1].append(value_554)
                                                            value_555 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_551, value_554)
                                                        value_556 = local_t2p_l70171_adf029f614_542
                                                        value_557 = _storage._copy_722c8d56560652(value_556, False)
                                                        _stmt_stack[-1].append(value_557)
                                                        value_558 = value_557
                                            value_536()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_559 = local_t2p_l70145_60642a4a4e_48.get()
                                        _stmt_stack[-1].append(value_559)
                                        value_560 = _Cell(value_559)
                                        _stmt_stack[-1].append(value_560)
                                        value_561 = _Cell("props")
                                        _stmt_stack[-1].append(value_561)
                                        value_562 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_560, value_561)
                                        _stmt_stack[-1].append(value_562)
                                        local_t2p_l70173_537bd6db75_562 = value_562
                                        _roots.scopes[-1].append(local_t2p_l70173_537bd6db75_562)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_564 = "children"
                                        value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_564,))
                                        local_t2p_l70174_a1c3773168_565 = value_565
                                        _roots.scopes[-1].append(local_t2p_l70174_a1c3773168_565)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_567 = local_t2p_l70148_3d0a404b9d_75.get()
                                            _stmt_stack[-1].append(value_567)
                                            value_568 = _Cell(value_567)
                                            _stmt_stack[-1].append(value_568)
                                            value_569 = _Cell("childArray")
                                            _stmt_stack[-1].append(value_569)
                                            value_570 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_568, value_569)
                                            _stmt_stack[-1].append(value_570)
                                            local_t2p_l70175_2659c1285f_570 = value_570
                                            _roots.scopes[-1].append(local_t2p_l70175_2659c1285f_570)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_572 = local_t2p_l70173_537bd6db75_562
                                            value_573 = _storage._copy_722c8d56560652(value_572, False)
                                            _stmt_stack[-1].append(value_573)
                                            value_574 = _Cell(value_573)
                                            _stmt_stack[-1].append(value_574)
                                            value_575 = local_t2p_l70174_a1c3773168_565
                                            value_576 = _storage._copy_722c8d56560652(value_575, False)
                                            _stmt_stack[-1].append(value_576)
                                            value_577 = _Cell(value_576)
                                            _stmt_stack[-1].append(value_577)
                                            value_578 = local_t2p_l70175_2659c1285f_570
                                            value_579 = _storage._copy_722c8d56560652(value_578, False)
                                            _stmt_stack[-1].append(value_579)
                                            value_580 = _Cell(value_579)
                                            _stmt_stack[-1].append(value_580)
                                            value_581 = _Cell(True)
                                            _stmt_stack[-1].append(value_581)
                                            value_582 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_574, value_577, value_580, value_581)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_583 = local_t2p_l70175_2659c1285f_570
                                        value_584 = _storage._copy_722c8d56560652(value_583, False)
                                        _stmt_stack[-1].append(value_584)
                                        value_585 = value_584
                                    value_586 = _roots.keep(value_585)
                            except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_587 = local_t2p_l70141_e7f0a2a843_12.get()
                        _stmt_stack[-1].append(value_587)
                        value_588 = _Cell(value_587)
                        _stmt_stack[-1].append(value_588)
                        value_589 = _Cell("type")
                        _stmt_stack[-1].append(value_589)
                        value_590 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_588, value_589)
                        _stmt_stack[-1].append(value_590)
                        local_t2p_l70176_afa95254e9_590 = value_590
                        _roots.scopes[-1].append(local_t2p_l70176_afa95254e9_590)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_592 = local_t2p_l70176_afa95254e9_590
                    value_593 = _storage._copy_722c8d56560652(value_592, False)
                    _stmt_stack[-1].append(value_593)
                    value_594 = _Cell(value_593)
                    _stmt_stack[-1].append(value_594)
                    value_595 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_594)
                    if value_595:
                        value_597 = local_t2p_l70141_e7f0a2a843_12.get()
                        _stmt_stack[-1].append(value_597)
                        value_598 = _Cell(value_597)
                        _stmt_stack[-1].append(value_598)
                        value_599 = _Cell("type")
                        _stmt_stack[-1].append(value_599)
                        value_600 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_598, value_599)
                        _stmt_stack[-1].append(value_600)
                        value_601 = _Cell(value_600)
                        _stmt_stack[-1].append(value_601)
                        value_602 = _Cell("defaultProps")
                        _stmt_stack[-1].append(value_602)
                        value_603 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_601, value_602)
                        _stmt_stack[-1].append(value_603)
                        value_596 = value_603
                    else:
                        value_604 = local_t2p_l70176_afa95254e9_590
                        value_605 = _storage._copy_722c8d56560652(value_604, False)
                        _stmt_stack[-1].append(value_605)
                        value_596 = value_605
                    value_606 = _roots.keep(value_596)
                value_607 = _Cell(value_606)
                _stmt_stack[-1].append(value_607)
                value_608 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_607)
                if value_608:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_609():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_610 = local_t2p_l70141_e7f0a2a843_12.get()
                                                        _stmt_stack[-1].append(value_610)
                                                        value_611 = _Cell(value_610)
                                                        _stmt_stack[-1].append(value_611)
                                                        value_612 = _Cell("type")
                                                        _stmt_stack[-1].append(value_612)
                                                        value_613 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_611, value_612)
                                                        _stmt_stack[-1].append(value_613)
                                                        value_614 = _Cell(value_613)
                                                        _stmt_stack[-1].append(value_614)
                                                        value_615 = _Cell("defaultProps")
                                                        _stmt_stack[-1].append(value_615)
                                                        value_616 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_614, value_615)
                                                        _stmt_stack[-1].append(value_616)
                                                        local_t2p_l70177_a2a4fbe880_616 = value_616
                                                        _roots.scopes[-1].append(local_t2p_l70177_a2a4fbe880_616)
                                                    with _roots.heap.statement_context:
                                                        value_618 = local_t2p_l70147_1063c724a3_66.get()
                                                        _stmt_stack[-1].append(value_618)
                                                        value_619 = _Cell(value_618)
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = local_t2p_l70177_a2a4fbe880_616
                                                        value_621 = _storage._copy_722c8d56560652(value_620, False)
                                                        _stmt_stack[-1].append(value_621)
                                                        value_622 = _Cell(value_621)
                                                        _stmt_stack[-1].append(value_622)
                                                        value_623 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_619, value_622)
                                                    value_624 = local_t2p_l70177_a2a4fbe880_616
                                                    value_625 = _storage._copy_722c8d56560652(value_624, False)
                                                    _stmt_stack[-1].append(value_625)
                                                    value_626 = value_625
                                                value_627 = _roots.keep(value_626)
                                            return value_627
                                        value_628 = _roots.keep(value_609())
                                    value_629 = local_t2p_l70147_1063c724a3_66.get()
                                    _stmt_stack[-1].append(value_629)
                                    value_630 = _Cell(value_629)
                                    _stmt_stack[-1].append(value_630)
                                    value_631 = _Cell("childrenLength")
                                    _stmt_stack[-1].append(value_631)
                                    value_632 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_630, value_631)
                                    _stmt_stack[-1].append(value_632)
                                    value_633 = value_632
                                value_634 = _Cell(value_633)
                                _stmt_stack[-1].append(value_634)
                                value_635 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_634)
                                _stmt_stack[-1].append(value_635)
                                local_t2p_l70178_c34d0904c7_635 = _roots.bind(_Cell(value_635))
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_637 = local_t2p_l70178_c34d0904c7_635.get()
                                        _stmt_stack[-1].append(value_637)
                                        value_638 = _storage._copy_722c8d56560652(value_637, False)
                                        _stmt_stack[-1].append(value_638)
                                        value_639 = _Cell(value_638)
                                        _stmt_stack[-1].append(value_639)
                                        value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_639)
                                        value_641 = value_640
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_641:
                                        break
                                    try:
                                        def value_642():
                                            _stmt_stack.append([])
                                            try:
                                                value_643 = local_t2p_l70144_b241209782_39.get()
                                                _stmt_stack[-1].append(value_643)
                                                value_644 = _Cell(value_643)
                                                _stmt_stack[-1].append(value_644)
                                                value_645 = local_t2p_l70178_c34d0904c7_635.get()
                                                _stmt_stack[-1].append(value_645)
                                                value_646 = _storage._copy_722c8d56560652(value_645, False)
                                                _stmt_stack[-1].append(value_646)
                                                value_647 = _Cell(value_646)
                                                _stmt_stack[-1].append(value_647)
                                                value_648 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_647)
                                                _stmt_stack[-1].append(value_648)
                                                value_649 = _Cell(value_648)
                                                _stmt_stack[-1].append(value_649)
                                                value_650 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_644, value_649)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                            try:
                                                                value_651 = 0.0
                                                                value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_651,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_653)
                                                            value_654 = value_653
                                                        value_655 = _Cell(value_654)
                                                        _stmt_stack[-1].append(value_655)
                                                        value_656 = local_t2p_l70145_60642a4a4e_48.get()
                                                        _stmt_stack[-1].append(value_656)
                                                        value_657 = _Cell(value_656)
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = _Cell("props")
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_657, value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = _Cell(value_659)
                                                        _stmt_stack[-1].append(value_660)
                                                        value_661 = local_t2p_l70144_b241209782_39.get()
                                                        _stmt_stack[-1].append(value_661)
                                                        value_662 = _Cell(value_661)
                                                        _stmt_stack[-1].append(value_662)
                                                        value_663 = _Cell("propName")
                                                        _stmt_stack[-1].append(value_663)
                                                        value_664 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_662, value_663)
                                                        _stmt_stack[-1].append(value_664)
                                                        value_665 = _Cell(value_664)
                                                        _stmt_stack[-1].append(value_665)
                                                        value_666 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_660, value_665)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = _Cell(value_666)
                                                        _stmt_stack[-1].append(value_667)
                                                        value_668 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_655, value_667)
                                                        value_669 = value_668
                                                        value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_669,))
                                                        _stmt_stack[-1].append(value_670)
                                                        local_t2p_l70179_4d1f25df70_670 = value_670
                                                        _roots.scopes[-1].append(local_t2p_l70179_4d1f25df70_670)
                                                    value_672 = local_t2p_l70179_4d1f25df70_670
                                                    value_673 = _storage._copy_722c8d56560652(value_672, False)
                                                    _stmt_stack[-1].append(value_673)
                                                    value_674 = _Cell(value_673)
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_674)
                                                    if value_675:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_677 = local_t2p_l70145_60642a4a4e_48.get()
                                                                _stmt_stack[-1].append(value_677)
                                                                value_678 = _Cell(value_677)
                                                                _stmt_stack[-1].append(value_678)
                                                                value_679 = _Cell("props")
                                                                _stmt_stack[-1].append(value_679)
                                                                value_680 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_678, value_679)
                                                                _stmt_stack[-1].append(value_680)
                                                                local_t2p_l70180_86ab0d11cc_680 = value_680
                                                                _roots.scopes[-1].append(local_t2p_l70180_86ab0d11cc_680)
                                                            with _roots.heap.statement_context:
                                                                value_682 = local_t2p_l70144_b241209782_39.get()
                                                                _stmt_stack[-1].append(value_682)
                                                                value_683 = _Cell(value_682)
                                                                _stmt_stack[-1].append(value_683)
                                                                value_684 = _Cell("propName")
                                                                _stmt_stack[-1].append(value_684)
                                                                value_685 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_683, value_684)
                                                                _stmt_stack[-1].append(value_685)
                                                                local_t2p_l70181_fd09b1436a_685 = value_685
                                                                _roots.scopes[-1].append(local_t2p_l70181_fd09b1436a_685)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_687 = local_t2p_l70147_1063c724a3_66.get()
                                                                    _stmt_stack[-1].append(value_687)
                                                                    value_688 = _Cell(value_687)
                                                                    _stmt_stack[-1].append(value_688)
                                                                    value_689 = _Cell("childrenLength")
                                                                    _stmt_stack[-1].append(value_689)
                                                                    value_690 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_688, value_689)
                                                                    _stmt_stack[-1].append(value_690)
                                                                    value_691 = _Cell(value_690)
                                                                    _stmt_stack[-1].append(value_691)
                                                                    value_692 = local_t2p_l70144_b241209782_39.get()
                                                                    _stmt_stack[-1].append(value_692)
                                                                    value_693 = _Cell(value_692)
                                                                    _stmt_stack[-1].append(value_693)
                                                                    value_694 = _Cell("propName")
                                                                    _stmt_stack[-1].append(value_694)
                                                                    value_695 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_693, value_694)
                                                                    _stmt_stack[-1].append(value_695)
                                                                    value_696 = _Cell(value_695)
                                                                    _stmt_stack[-1].append(value_696)
                                                                    value_697 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_691, value_696)
                                                                    _stmt_stack[-1].append(value_697)
                                                                    local_t2p_l70182_0c316bc267_697 = value_697
                                                                    _roots.scopes[-1].append(local_t2p_l70182_0c316bc267_697)
                                                                with _roots.heap.statement_context:
                                                                    value_699 = local_t2p_l70180_86ab0d11cc_680
                                                                    value_700 = _storage._copy_722c8d56560652(value_699, False)
                                                                    _stmt_stack[-1].append(value_700)
                                                                    value_701 = _Cell(value_700)
                                                                    _stmt_stack[-1].append(value_701)
                                                                    value_702 = local_t2p_l70181_fd09b1436a_685
                                                                    value_703 = _storage._copy_722c8d56560652(value_702, False)
                                                                    _stmt_stack[-1].append(value_703)
                                                                    value_704 = _Cell(value_703)
                                                                    _stmt_stack[-1].append(value_704)
                                                                    value_705 = local_t2p_l70182_0c316bc267_697
                                                                    value_706 = _storage._copy_722c8d56560652(value_705, False)
                                                                    _stmt_stack[-1].append(value_706)
                                                                    value_707 = _Cell(value_706)
                                                                    _stmt_stack[-1].append(value_707)
                                                                    value_708 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_708)
                                                                    value_709 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_701, value_704, value_707, value_708)
                                                                value_710 = local_t2p_l70182_0c316bc267_697
                                                                value_711 = _storage._copy_722c8d56560652(value_710, False)
                                                                _stmt_stack[-1].append(value_711)
                                                                value_712 = value_711
                                                            value_713 = _roots.keep(value_712)
                                                        value_676 = value_713
                                                    else:
                                                        value_714 = local_t2p_l70179_4d1f25df70_670
                                                        value_715 = _storage._copy_722c8d56560652(value_714, False)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_676 = value_715
                                                    value_716 = _roots.keep(value_676)
                                        value_642()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_717 = local_t2p_l70133_7c2ebb8dc1_1.get()
                _stmt_stack[-1].append(value_717)
                value_718 = _Cell(value_717)
                _stmt_stack[-1].append(value_718)
                value_719 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_719)
                value_720 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_718, value_719)
                _stmt_stack[-1].append(value_720)
                value_721 = _Cell(value_720)
                _stmt_stack[-1].append(value_721)
                value_722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_722)
                value_723 = _Cell(value_722)
                _stmt_stack[-1].append(value_723)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_724 = local_t2p_l70141_e7f0a2a843_12.get()
                        _stmt_stack[-1].append(value_724)
                        value_725 = _Cell(value_724)
                        _stmt_stack[-1].append(value_725)
                        value_726 = _Cell("type")
                        _stmt_stack[-1].append(value_726)
                        value_727 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_725, value_726)
                        _stmt_stack[-1].append(value_727)
                        value_728 = _Cell(value_727)
                        _stmt_stack[-1].append(value_728)
                        value_729 = local_t2p_l70146_bc7853e6c5_57.get()
                        _stmt_stack[-1].append(value_729)
                        value_730 = _Cell(value_729)
                        _stmt_stack[-1].append(value_730)
                        value_731 = _Cell("key")
                        _stmt_stack[-1].append(value_731)
                        value_732 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_730, value_731)
                        _stmt_stack[-1].append(value_732)
                        value_733 = _Cell(value_732)
                        _stmt_stack[-1].append(value_733)
                        value_734 = local_t2p_l70145_60642a4a4e_48.get()
                        _stmt_stack[-1].append(value_734)
                        value_735 = _Cell(value_734)
                        _stmt_stack[-1].append(value_735)
                        value_736 = _Cell("props")
                        _stmt_stack[-1].append(value_736)
                        value_737 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_735, value_736)
                        _stmt_stack[-1].append(value_737)
                        value_738 = _Cell(value_737)
                        _stmt_stack[-1].append(value_738)
                        value_739 = _roots.keep(_Vector([value_728, value_733, value_738], 3))
                        local_t2p_l70183_48da892838_739 = _roots.bind(_Cell(value_739))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_741 = _roots.keep(local_t2p_l70183_48da892838_739)
                    value_742 = value_741
                value_743 = _Cell(value_742)
                _stmt_stack[-1].append(value_743)
                value_744 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_744)
                value_745 = _Cell(True)
                _stmt_stack[-1].append(value_745)
                value_746 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_721, value_723, value_743, value_744, value_745)
                _stmt_stack[-1].append(value_746)
                _roots.operands[0].append(value_746)
                return value_746
            except (_Return, _Thrown) as _stmt_error:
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
                value_747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_747)
                return value_747
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_d78b19e12e = False
def fn____npm_cache_packages_40d85676dee7ae0556_d78b19e12e(state, local_t2p_l70353_db188917ee_0, local_t2p_l70354_6173de18b7_1, local_t2p_l70355_1ac86bca6e_2, local_t2p_l70356_ecd79305e3_3, local_t2p_l70357_a65bbf8998_4, local_t2p_l70358_31b00647b4_5, local_t2p_l70359_9ea828f1be_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_d78b19e12e"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_d78b19e12e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_d78b19e12e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_d78b19e12e = True
    with state._heap.frame(state, (local_t2p_l70353_db188917ee_0, local_t2p_l70354_6173de18b7_1, local_t2p_l70355_1ac86bca6e_2, local_t2p_l70356_ecd79305e3_3, local_t2p_l70357_a65bbf8998_4, local_t2p_l70358_31b00647b4_5, local_t2p_l70359_9ea828f1be_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("create")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l70360_3734035817_10 = value_10
                _roots.scopes[-1].append(local_t2p_l70360_3734035817_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l70360_3734035817_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("deps")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l70361_1e098f5165_19 = value_19
                _roots.scopes[-1].append(local_t2p_l70361_1e098f5165_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l70361_1e098f5165_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l70360_3734035817_10
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l70358_31b00647b4_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l70361_1e098f5165_19
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l70359_9ea828f1be_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l70353_db188917ee_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("H")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l70362_6e6b095262_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l70362_6e6b095262_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l70362_6e6b095262_44
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "useEffect"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l70363_24eb101a60_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l70363_24eb101a60_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l70362_6e6b095262_44
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l70363_24eb101a60_52
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l70364_8ce20aa5bd_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l70364_8ce20aa5bd_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l70364_8ce20aa5bd_60
                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l70362_6e6b095262_44
                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                    _stmt_stack[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l70363_24eb101a60_52
                    value_69 = _storage._copy_722c8d56560652(value_68, False)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l70360_3734035817_10
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("create")
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l70361_1e098f5165_19
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("deps")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_75, value_80], 2))
                            local_t2p_l70365_d0384002c9_81 = _roots.bind(_Cell(value_81))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l70365_d0384002c9_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_67, value_70, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                _roots.operands[0].append(value_87)
                return value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_4c77b466e8 = False
def fn____npm_cache_packages_40d85676dee7ae0556_4c77b466e8(state, local_t2p_l70421_b4b7c33bf8_0, local_t2p_l70422_34074fa472_1, local_t2p_l70423_18bf336a38_2, local_t2p_l70424_75800eee55_3, local_t2p_l70425_1954cb974d_4, local_t2p_l70426_e363d066d9_5, local_t2p_l70427_2002f9d76f_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_4c77b466e8"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_4c77b466e8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_4c77b466e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_4c77b466e8 = True
    with state._heap.frame(state, (local_t2p_l70421_b4b7c33bf8_0, local_t2p_l70422_34074fa472_1, local_t2p_l70423_18bf336a38_2, local_t2p_l70424_75800eee55_3, local_t2p_l70425_1954cb974d_4, local_t2p_l70426_e363d066d9_5, local_t2p_l70427_2002f9d76f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("create")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l70428_0213b84420_10 = value_10
                _roots.scopes[-1].append(local_t2p_l70428_0213b84420_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l70428_0213b84420_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("deps")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l70429_3fea560a1a_19 = value_19
                _roots.scopes[-1].append(local_t2p_l70429_3fea560a1a_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l70429_3fea560a1a_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l70428_0213b84420_10
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l70426_e363d066d9_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l70429_3fea560a1a_19
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l70427_2002f9d76f_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l70421_b4b7c33bf8_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("H")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l70430_3fd6ff7ad7_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l70430_3fd6ff7ad7_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l70430_3fd6ff7ad7_44
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "useInsertionEffect"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l70431_9e449eeb7a_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l70431_9e449eeb7a_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l70430_3fd6ff7ad7_44
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l70431_9e449eeb7a_52
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l70432_0fc58e9537_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l70432_0fc58e9537_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l70432_0fc58e9537_60
                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l70430_3fd6ff7ad7_44
                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                    _stmt_stack[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l70431_9e449eeb7a_52
                    value_69 = _storage._copy_722c8d56560652(value_68, False)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l70428_0213b84420_10
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("create")
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l70429_3fea560a1a_19
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("deps")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_75, value_80], 2))
                            local_t2p_l70433_3493be3760_81 = _roots.bind(_Cell(value_81))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l70433_3493be3760_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_67, value_70, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                _roots.operands[0].append(value_87)
                return value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
