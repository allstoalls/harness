# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b = False
def fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b(state, local_t2p_l69321_0a84064d37_0, local_t2p_l69322_7f7beaf087_1, local_t2p_l69323_54d1d1784d_2, local_t2p_l69324_f644e115e4_3, local_t2p_l69325_987598290c_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b, unit_51fda80c043a, unit_fcb90359f6bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_2 as unit_fcb90359f6bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b = True
    with state._heap.frame(state, (local_t2p_l69321_0a84064d37_0, local_t2p_l69322_7f7beaf087_1, local_t2p_l69323_54d1d1784d_2, local_t2p_l69324_f644e115e4_3, local_t2p_l69325_987598290c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69321_0a84064d37_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69325_987598290c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69322_7f7beaf087_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69323_54d1d1784d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69324_f644e115e4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69325_987598290c_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l69325_987598290c_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l69325_987598290c_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_afd604ebe0(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb = False
def fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb(state, local_t2p_l69349_ad4fa74687_0, local_t2p_l69350_cdec80cb71_1, local_t2p_l69351_dda63f6613_2, local_t2p_l69352_8fa42cea90_3, local_t2p_l69353_60be4e19c3_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb, unit_4b9ea847849a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_4 as unit_4b9ea847849a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb = True
    with state._heap.frame(state, (local_t2p_l69349_ad4fa74687_0, local_t2p_l69350_cdec80cb71_1, local_t2p_l69351_dda63f6613_2, local_t2p_l69352_8fa42cea90_3, local_t2p_l69353_60be4e19c3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69349_ad4fa74687_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69353_60be4e19c3_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69350_cdec80cb71_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69351_dda63f6613_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69352_8fa42cea90_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69353_60be4e19c3_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_60123c1756(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_80ba441f48 = False
def fn____npm_cache_packages_40d85676dee7ae0556_80ba441f48(state, local_t2p_l69354_4db0cc1a72_0, local_t2p_l69355_01f07a8fdc_1, local_t2p_l69356_5fc688ad94_2, local_t2p_l69357_6eb08c84dd_3, local_t2p_l69358_162cd4f4c0_4, local_t2p_l69359_bd76483094_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_80ba441f48"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_80ba441f48, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_80ba441f48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_80ba441f48 = True
    with state._heap.frame(state, (local_t2p_l69354_4db0cc1a72_0, local_t2p_l69355_01f07a8fdc_1, local_t2p_l69356_5fc688ad94_2, local_t2p_l69357_6eb08c84dd_3, local_t2p_l69358_162cd4f4c0_4, local_t2p_l69359_bd76483094_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("match")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69360_9c93daacf8_9 = value_9
                _roots.scopes[-1].append(local_t2p_l69360_9c93daacf8_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l69360_9c93daacf8_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l69360_9c93daacf8_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69359_bd76483094_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l69354_4db0cc1a72_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("escaperLookup")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l69360_9c93daacf8_9
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("match")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_26, value_31)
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
            try:
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f = False
def fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f(state, local_t2p_l69731_0aa1d9b819_0, local_t2p_l69732_9fe2797181_1, local_t2p_l69733_35639e485a_2, local_t2p_l69734_861f6fbf5f_3, local_t2p_l69735_b58d1a435c_4, local_t2p_l69736_46ead388b6_5, local_t2p_l69737_38a7db1769_6, local_t2p_l69738_563abc03b2_7):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_d3a89b957f = True
    with state._heap.frame(state, (local_t2p_l69731_0aa1d9b819_0, local_t2p_l69732_9fe2797181_1, local_t2p_l69733_35639e485a_2, local_t2p_l69734_861f6fbf5f_3, local_t2p_l69735_b58d1a435c_4, local_t2p_l69736_46ead388b6_5, local_t2p_l69737_38a7db1769_6, local_t2p_l69738_563abc03b2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("scope")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l69739_2aaaa22ec7_11 = value_11
                _roots.scopes[-1].append(local_t2p_l69739_2aaaa22ec7_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l69739_2aaaa22ec7_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = _Cell("prevTransition")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l69740_34cdd1fe34_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l69740_34cdd1fe34_20.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = _Cell("currentTransition")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l69741_e9f4ea1e07_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l69741_e9f4ea1e07_29.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = _Cell("returnValue")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l69742_32c0edf521_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l69742_32c0edf521_38.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = _Cell("onStartTransitionFinish")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l69743_e8623dab0c_47 = value_47
                _roots.scopes[-1].append(local_t2p_l69743_e8623dab0c_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l69743_e8623dab0c_47
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l69739_2aaaa22ec7_11
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l69738_563abc03b2_7.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l69740_34cdd1fe34_20.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l69731_0aa1d9b819_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("ReactSharedInternals")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("T")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_61, value_69)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l69741_e9f4ea1e07_29.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l69744_332a77a7d5_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l69744_332a77a7d5_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l69744_332a77a7d5_73
                    value_76 = _storage._copy_722c8d56560652(value_75, False)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_72, value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_80 = local_t2p_l69741_e9f4ea1e07_29.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("currentTransition")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l69745_15949c42e7_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l69745_15949c42e7_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = "types"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        local_t2p_l69746_664e5f7d40_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l69746_664e5f7d40_86)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l69740_34cdd1fe34_20.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("prevTransition")
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_91, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_89, value_94)
                            value_96 = not (value_95)
                            value_97 = value_96
                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99)
                            if value_100:
                                value_102 = local_t2p_l69740_34cdd1fe34_20.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell("prevTransition")
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_103, value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell("types")
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, value_107)
                                _stmt_stack[-1].append(value_108)
                                value_101 = value_108
                            else:
                                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_109)
                                value_101 = value_109
                            local_t2p_l69747_69cc65cbb5_109 = value_101
                            _roots.scopes[-1].append(local_t2p_l69747_69cc65cbb5_109)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_111 = local_t2p_l69745_15949c42e7_83
                            value_112 = _storage._copy_722c8d56560652(value_111, False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l69746_664e5f7d40_86
                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l69747_69cc65cbb5_109
                            value_118 = _storage._copy_722c8d56560652(value_117, False)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(True)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_113, value_116, value_119, value_120)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = local_t2p_l69747_69cc65cbb5_109
                        value_123 = _storage._copy_722c8d56560652(value_122, False)
                        _stmt_stack[-1].append(value_123)
                        value_124 = value_123
                    value_125 = _roots.keep(value_124)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l69731_0aa1d9b819_0.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_127, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l69748_31248ee2cb_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l69748_31248ee2cb_129)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_131 = "T"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        local_t2p_l69749_94d4a2e821_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l69749_94d4a2e821_132)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_134 = local_t2p_l69741_e9f4ea1e07_29.get()
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell("currentTransition")
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_135, value_136)
                            _stmt_stack[-1].append(value_137)
                            local_t2p_l69750_cf85f8b8dd_137 = value_137
                            _roots.scopes[-1].append(local_t2p_l69750_cf85f8b8dd_137)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_139 = local_t2p_l69748_31248ee2cb_129
                            value_140 = _storage._copy_722c8d56560652(value_139, False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l69749_94d4a2e821_132
                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l69750_cf85f8b8dd_137
                            value_146 = _storage._copy_722c8d56560652(value_145, False)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(True)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_141, value_144, value_147, value_148)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_150 = local_t2p_l69750_cf85f8b8dd_137
                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                        _stmt_stack[-1].append(value_151)
                        value_152 = value_151
                    value_153 = _roots.keep(value_152)
            except (_Return, _Thrown) as _stmt_error:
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
                value_154 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_156 = local_t2p_l69742_32c0edf521_38.get()
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = local_t2p_l69739_2aaaa22ec7_11
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell("scope")
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_159, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            with _roots.heap.scope_context:
                                try:
                                    value_165 = _Vector([], 0)
                                    local_t2p_l69751_e713d0605f_165 = _roots.bind(_Cell(value_165))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_167 = _roots.keep(local_t2p_l69751_e713d0605f_165)
                                value_168 = value_167
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell("scope")
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(True)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_162, value_164, value_169, value_170, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_157, value_173)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_175 = local_t2p_l69743_e8623dab0c_47
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = local_t2p_l69731_0aa1d9b819_0.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell("ReactSharedInternals")
                            _stmt_stack[-1].append(value_179)
                            value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_178, value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell("S")
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_181, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_176, value_184)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = local_t2p_l69743_e8623dab0c_47
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell("onStartTransitionFinish")
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_189, value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_187, value_192)
                                    value_194 = not (value_193)
                                    value_195 = value_194
                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_195,))
                                    _stmt_stack[-1].append(value_196)
                                    local_t2p_l69752_adba04b548_196 = value_196
                                    _roots.scopes[-1].append(local_t2p_l69752_adba04b548_196)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_198 = local_t2p_l69752_adba04b548_196
                                value_199 = _storage._copy_722c8d56560652(value_198, False)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_200)
                                if value_201:
                                    value_203 = local_t2p_l69743_e8623dab0c_47
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell("onStartTransitionFinish")
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_204, value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_210 = local_t2p_l69741_e9f4ea1e07_29.get()
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = _Cell(value_210)
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = _Cell("currentTransition")
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_211, value_212)
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = local_t2p_l69742_32c0edf521_38.get()
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = _Cell(value_215)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell("returnValue")
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_216, value_217)
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(value_218)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = _roots.keep(_Vector([value_214, value_219], 2))
                                            local_t2p_l69753_5581fe30ec_220 = _roots.bind(_Cell(value_220))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_222 = _roots.keep(local_t2p_l69753_5581fe30ec_220)
                                        value_223 = value_222
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell("onStartTransitionFinish")
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell(True)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_207, value_209, value_224, value_225, value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_202 = value_227
                                else:
                                    value_228 = local_t2p_l69752_adba04b548_196
                                    value_229 = _storage._copy_722c8d56560652(value_228, False)
                                    _stmt_stack[-1].append(value_229)
                                    value_202 = value_229
                                value_230 = _roots.keep(value_202)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_231 = "object"
                                    value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = local_t2p_l69742_32c0edf521_38.get()
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell("returnValue")
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_235, value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _Cell(value_237)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_238)
                                    value_240 = value_239
                                    value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_233, value_242)
                                    value_244 = value_243
                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
                                    _stmt_stack[-1].append(value_245)
                                    local_t2p_l69754_be81efd509_245 = _roots.bind(_Cell(value_245))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_247 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_247:
                                            break
                                        try:
                                            def value_248():
                                                with _roots.heap.statement_context:
                                                    value_249 = local_t2p_l69754_be81efd509_245.get()
                                                    _stmt_stack[-1].append(value_249)
                                                    value_250 = _storage._copy_722c8d56560652(value_249, False)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = _Cell(value_250)
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_251)
                                                    if value_252:
                                                        with _roots.heap.statement_context:
                                                            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                            _stmt_stack[-1].append(value_253)
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = local_t2p_l69742_32c0edf521_38.get()
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = _Cell(value_255)
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell("returnValue")
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_256, value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_254, value_259)
                                                            value_261 = not (value_260)
                                                            value_262 = value_261
                                                            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_262,))
                                                            _stmt_stack[-1].append(value_263)
                                                            local_t2p_l69754_be81efd509_245.value = _storage._store_722c8d56560652(local_t2p_l69754_be81efd509_245.value, value_263)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_264 = local_t2p_l69754_be81efd509_245.get()
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = _storage._copy_722c8d56560652(value_264, False)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = _Cell(value_265)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_266)
                                                    if value_267:
                                                        with _roots.heap.statement_context:
                                                            value_268 = "function"
                                                            value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = _Cell(value_269)
                                                            _stmt_stack[-1].append(value_270)
                                                            value_271 = local_t2p_l69742_32c0edf521_38.get()
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = _Cell(value_271)
                                                            _stmt_stack[-1].append(value_272)
                                                            value_273 = _Cell("returnValue")
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_272, value_273)
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = _Cell(value_274)
                                                            _stmt_stack[-1].append(value_275)
                                                            value_276 = _Cell("then")
                                                            _stmt_stack[-1].append(value_276)
                                                            value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_275, value_276)
                                                            _stmt_stack[-1].append(value_277)
                                                            value_278 = _Cell(value_277)
                                                            _stmt_stack[-1].append(value_278)
                                                            value_279 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_278)
                                                            value_280 = value_279
                                                            value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = _Cell(value_281)
                                                            _stmt_stack[-1].append(value_282)
                                                            value_283 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_270, value_282)
                                                            value_284 = value_283
                                                            value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_284,))
                                                            _stmt_stack[-1].append(value_285)
                                                            local_t2p_l69754_be81efd509_245.value = _storage._store_722c8d56560652(local_t2p_l69754_be81efd509_245.value, value_285)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_286 = local_t2p_l69754_be81efd509_245.get()
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _storage._copy_722c8d56560652(value_286, False)
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = _Cell(value_287)
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_288)
                                                    if value_289:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_290 = local_t2p_l69742_32c0edf521_38.get()
                                                                    _stmt_stack[-1].append(value_290)
                                                                    value_291 = _Cell(value_290)
                                                                    _stmt_stack[-1].append(value_291)
                                                                    value_292 = _Cell("returnValue")
                                                                    _stmt_stack[-1].append(value_292)
                                                                    value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_291, value_292)
                                                                    _stmt_stack[-1].append(value_293)
                                                                    local_t2p_l69755_31730b263c_293 = value_293
                                                                    _roots.scopes[-1].append(local_t2p_l69755_31730b263c_293)
                                                                with _roots.heap.statement_context:
                                                                    value_295 = local_t2p_l69755_31730b263c_293
                                                                    value_296 = _storage._copy_722c8d56560652(value_295, False)
                                                                    _stmt_stack[-1].append(value_296)
                                                                    value_297 = _Cell(value_296)
                                                                    _stmt_stack[-1].append(value_297)
                                                                    value_298 = "then"
                                                                    value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                                                                    _stmt_stack[-1].append(value_299)
                                                                    value_300 = _Cell(value_299)
                                                                    _stmt_stack[-1].append(value_300)
                                                                    value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_297, value_300)
                                                                    _stmt_stack[-1].append(value_301)
                                                                    local_t2p_l69756_fb7568fac1_301 = value_301
                                                                    _roots.scopes[-1].append(local_t2p_l69756_fb7568fac1_301)
                                                                with _roots.heap.statement_context:
                                                                    value_303 = local_t2p_l69755_31730b263c_293
                                                                    value_304 = _storage._copy_722c8d56560652(value_303, False)
                                                                    _stmt_stack[-1].append(value_304)
                                                                    value_305 = _Cell(value_304)
                                                                    _stmt_stack[-1].append(value_305)
                                                                    value_306 = local_t2p_l69756_fb7568fac1_301
                                                                    value_307 = _storage._copy_722c8d56560652(value_306, False)
                                                                    _stmt_stack[-1].append(value_307)
                                                                    value_308 = _Cell(value_307)
                                                                    _stmt_stack[-1].append(value_308)
                                                                    value_309 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_305, value_308)
                                                                    _stmt_stack[-1].append(value_309)
                                                                    local_t2p_l69757_debb9d1d8d_309 = value_309
                                                                    _roots.scopes[-1].append(local_t2p_l69757_debb9d1d8d_309)
                                                                value_311 = local_t2p_l69757_debb9d1d8d_309
                                                                value_312 = _storage._copy_722c8d56560652(value_311, False)
                                                                _stmt_stack[-1].append(value_312)
                                                                value_313 = _Cell(value_312)
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = local_t2p_l69755_31730b263c_293
                                                                value_315 = _storage._copy_722c8d56560652(value_314, False)
                                                                _stmt_stack[-1].append(value_315)
                                                                value_316 = _Cell(value_315)
                                                                _stmt_stack[-1].append(value_316)
                                                                value_317 = local_t2p_l69756_fb7568fac1_301
                                                                value_318 = _storage._copy_722c8d56560652(value_317, False)
                                                                _stmt_stack[-1].append(value_318)
                                                                value_319 = _Cell(value_318)
                                                                _stmt_stack[-1].append(value_319)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_320 = local_t2p_l69732_9fe2797181_1.get()
                                                                        _stmt_stack[-1].append(value_320)
                                                                        value_321 = _Cell(value_320)
                                                                        _stmt_stack[-1].append(value_321)
                                                                        value_322 = _Cell("noop")
                                                                        _stmt_stack[-1].append(value_322)
                                                                        value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_321, value_322)
                                                                        _stmt_stack[-1].append(value_323)
                                                                        value_324 = _Cell(value_323)
                                                                        _stmt_stack[-1].append(value_324)
                                                                        value_325 = local_t2p_l69733_35639e485a_2.get()
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = _Cell(value_325)
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = _Cell("reportGlobalError")
                                                                        _stmt_stack[-1].append(value_327)
                                                                        value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_326, value_327)
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = _Cell(value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = _roots.keep(_Vector([value_324, value_329], 2))
                                                                        local_t2p_l69758_8d4817f866_330 = _roots.bind(_Cell(value_330))
                                                                    value_332 = _roots.keep(local_t2p_l69758_8d4817f866_330)
                                                                    value_333 = value_332
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_313, value_316, value_319, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = value_335
                                                            local_t2p_l69754_be81efd509_245.value = _storage._store_722c8d56560652(local_t2p_l69754_be81efd509_245.value, value_336)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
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
                                            value_248()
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
                                value_337 = local_t2p_l69754_be81efd509_245.get()
                                _stmt_stack[-1].append(value_337)
                                value_338 = _storage._copy_722c8d56560652(value_337, False)
                                _stmt_stack[-1].append(value_338)
                                value_339 = value_338
                    except _Thrown as value_155:
                        if value_155.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l69759_e60b6a8bc7_339 = _roots.bind(_Cell(value_155.value))
                                _stmt_stack.append([])
                                try:
                                    value_341 = local_t2p_l69733_35639e485a_2.get()
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell("reportGlobalError")
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_342, value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_348 = local_t2p_l69759_e60b6a8bc7_339.get()
                                            value_349 = _storage._copy_722c8d56560652(value_348, False)
                                            value_350 = _Cell(value_349)
                                            value_351 = _Vector([value_350], 1)
                                            local_t2p_l69760_537ad9ba0e_351 = _roots.bind(_Cell(value_351))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_353 = _roots.keep(local_t2p_l69760_537ad9ba0e_351)
                                        value_354 = value_353
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell("reportGlobalError")
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = _Cell(True)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_345, value_347, value_355, value_356, value_357)
                                    _stmt_stack[-1].append(value_358)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_155:
                    value_154 = value_155
                if not isinstance(value_154, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_154):
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_359():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = _Cell(value_360)
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = local_t2p_l69740_34cdd1fe34_20.get()
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = _Cell("prevTransition")
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_363, value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell(value_365)
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_361, value_366)
                                                    value_368 = not (value_367)
                                                    value_369 = value_368
                                                    value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_369,))
                                                    _stmt_stack[-1].append(value_370)
                                                    local_t2p_l69761_87a45f669d_370 = _roots.bind(_Cell(value_370))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_372 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_372:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_373 = local_t2p_l69761_87a45f669d_370.get()
                                                                _stmt_stack[-1].append(value_373)
                                                                value_374 = _storage._copy_722c8d56560652(value_373, False)
                                                                _stmt_stack[-1].append(value_374)
                                                                value_375 = _Cell(value_374)
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_375)
                                                                if value_376:
                                                                    with _roots.heap.statement_context:
                                                                        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_377)
                                                                        value_378 = _Cell(value_377)
                                                                        _stmt_stack[-1].append(value_378)
                                                                        value_379 = local_t2p_l69741_e9f4ea1e07_29.get()
                                                                        _stmt_stack[-1].append(value_379)
                                                                        value_380 = _Cell(value_379)
                                                                        _stmt_stack[-1].append(value_380)
                                                                        value_381 = _Cell("currentTransition")
                                                                        _stmt_stack[-1].append(value_381)
                                                                        value_382 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_380, value_381)
                                                                        _stmt_stack[-1].append(value_382)
                                                                        value_383 = _Cell(value_382)
                                                                        _stmt_stack[-1].append(value_383)
                                                                        value_384 = _Cell("types")
                                                                        _stmt_stack[-1].append(value_384)
                                                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_383, value_384)
                                                                        _stmt_stack[-1].append(value_385)
                                                                        value_386 = _Cell(value_385)
                                                                        _stmt_stack[-1].append(value_386)
                                                                        value_387 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_378, value_386)
                                                                        value_388 = not (value_387)
                                                                        value_389 = value_388
                                                                        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_389,))
                                                                        _stmt_stack[-1].append(value_390)
                                                                        local_t2p_l69761_87a45f669d_370.value = _storage._store_722c8d56560652(local_t2p_l69761_87a45f669d_370.value, value_390)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_391 = local_t2p_l69761_87a45f669d_370.get()
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = _storage._copy_722c8d56560652(value_391, False)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = _Cell(value_392)
                                                                _stmt_stack[-1].append(value_393)
                                                                value_394 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_393)
                                                                if value_394:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_395 = local_t2p_l69740_34cdd1fe34_20.get()
                                                                                _stmt_stack[-1].append(value_395)
                                                                                value_396 = _Cell(value_395)
                                                                                _stmt_stack[-1].append(value_396)
                                                                                value_397 = _Cell("prevTransition")
                                                                                _stmt_stack[-1].append(value_397)
                                                                                value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_396, value_397)
                                                                                _stmt_stack[-1].append(value_398)
                                                                                local_t2p_l69762_f539db73d5_398 = value_398
                                                                                _roots.scopes[-1].append(local_t2p_l69762_f539db73d5_398)
                                                                            try:
                                                                                value_400 = "types"
                                                                                value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_400,))
                                                                                local_t2p_l69763_66fe47a7f4_401 = value_401
                                                                                _roots.scopes[-1].append(local_t2p_l69763_66fe47a7f4_401)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_403 = local_t2p_l69741_e9f4ea1e07_29.get()
                                                                                    _stmt_stack[-1].append(value_403)
                                                                                    value_404 = _Cell(value_403)
                                                                                    _stmt_stack[-1].append(value_404)
                                                                                    value_405 = _Cell("currentTransition")
                                                                                    _stmt_stack[-1].append(value_405)
                                                                                    value_406 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_404, value_405)
                                                                                    _stmt_stack[-1].append(value_406)
                                                                                    value_407 = _Cell(value_406)
                                                                                    _stmt_stack[-1].append(value_407)
                                                                                    value_408 = _Cell("types")
                                                                                    _stmt_stack[-1].append(value_408)
                                                                                    value_409 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_407, value_408)
                                                                                    _stmt_stack[-1].append(value_409)
                                                                                    local_t2p_l69764_5843b4306a_409 = value_409
                                                                                    _roots.scopes[-1].append(local_t2p_l69764_5843b4306a_409)
                                                                                with _roots.heap.statement_context:
                                                                                    value_411 = local_t2p_l69762_f539db73d5_398
                                                                                    value_412 = _storage._copy_722c8d56560652(value_411, False)
                                                                                    _stmt_stack[-1].append(value_412)
                                                                                    value_413 = _Cell(value_412)
                                                                                    _stmt_stack[-1].append(value_413)
                                                                                    value_414 = local_t2p_l69763_66fe47a7f4_401
                                                                                    value_415 = _storage._copy_722c8d56560652(value_414, False)
                                                                                    _stmt_stack[-1].append(value_415)
                                                                                    value_416 = _Cell(value_415)
                                                                                    _stmt_stack[-1].append(value_416)
                                                                                    value_417 = local_t2p_l69764_5843b4306a_409
                                                                                    value_418 = _storage._copy_722c8d56560652(value_417, False)
                                                                                    _stmt_stack[-1].append(value_418)
                                                                                    value_419 = _Cell(value_418)
                                                                                    _stmt_stack[-1].append(value_419)
                                                                                    value_420 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_420)
                                                                                    value_421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_413, value_416, value_419, value_420)
                                                                                value_422 = local_t2p_l69764_5843b4306a_409
                                                                                value_423 = _storage._copy_722c8d56560652(value_422, False)
                                                                                _stmt_stack[-1].append(value_423)
                                                                                value_424 = value_423
                                                                            value_425 = _roots.keep(value_424)
                                                                        local_t2p_l69761_87a45f669d_370.value = _storage._store_722c8d56560652(local_t2p_l69761_87a45f669d_370.value, value_425)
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
                                                value_426 = local_t2p_l69761_87a45f669d_370.get()
                                                _stmt_stack[-1].append(value_426)
                                                value_427 = _storage._copy_722c8d56560652(value_426, False)
                                                _stmt_stack[-1].append(value_427)
                                                value_428 = value_427
                                            return value_428
                                        value_429 = _roots.keep(value_359())
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_430 = local_t2p_l69731_0aa1d9b819_0.get()
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = _Cell(value_430)
                                            _stmt_stack[-1].append(value_431)
                                            value_432 = _Cell("ReactSharedInternals")
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_431, value_432)
                                            _stmt_stack[-1].append(value_433)
                                            local_t2p_l69765_c83775218e_433 = _roots.bind(_Cell(value_433))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_435 = "T"
                                            value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_435,))
                                            local_t2p_l69766_57fac094b4_436 = _roots.bind(_Cell(value_436))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_438():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_439 = local_t2p_l69740_34cdd1fe34_20.get()
                                                    _stmt_stack[-1].append(value_439)
                                                    value_440 = _Cell(value_439)
                                                    _stmt_stack[-1].append(value_440)
                                                    value_441 = _Cell("prevTransition")
                                                    _stmt_stack[-1].append(value_441)
                                                    value_442 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_440, value_441)
                                                    _stmt_stack[-1].append(value_442)
                                                    local_t2p_l69767_604f8c0ca8_442 = value_442
                                                    _roots.scopes[-1].append(local_t2p_l69767_604f8c0ca8_442)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_444 = local_t2p_l69765_c83775218e_433.get()
                                                    _stmt_stack[-1].append(value_444)
                                                    value_445 = _storage._copy_722c8d56560652(value_444, False)
                                                    _stmt_stack[-1].append(value_445)
                                                    value_446 = _Cell(value_445)
                                                    _stmt_stack[-1].append(value_446)
                                                    value_447 = local_t2p_l69766_57fac094b4_436.get()
                                                    _stmt_stack[-1].append(value_447)
                                                    value_448 = _storage._copy_722c8d56560652(value_447, False)
                                                    _stmt_stack[-1].append(value_448)
                                                    value_449 = _Cell(value_448)
                                                    _stmt_stack[-1].append(value_449)
                                                    value_450 = local_t2p_l69767_604f8c0ca8_442
                                                    value_451 = _storage._copy_722c8d56560652(value_450, False)
                                                    _stmt_stack[-1].append(value_451)
                                                    value_452 = _Cell(value_451)
                                                    _stmt_stack[-1].append(value_452)
                                                    value_453 = _Cell(True)
                                                    _stmt_stack[-1].append(value_453)
                                                    value_454 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_446, value_449, value_452, value_453)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_455 = local_t2p_l69767_604f8c0ca8_442
                                                value_456 = _storage._copy_722c8d56560652(value_455, False)
                                                _stmt_stack[-1].append(value_456)
                                                value_457 = value_456
                                            return value_457
                                        value_458 = _roots.keep(value_438())
                                        value_459 = value_458
                                    value_460 = _roots.keep(value_459)
                    except BaseException as value_155:
                        value_154 = value_155
                if value_154 is not None:
                    raise value_154
            _stmt_stack.append([])
            try:
                value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_461)
                raise _Return(value_461)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_563f762255 = False
def fn____npm_cache_packages_40d85676dee7ae0556_563f762255(state, local_t2p_l70190_c91141b0ec_0, local_t2p_l70191_6ded3e8856_1, local_t2p_l70192_8f724fe7a8_2, local_t2p_l70193_a1dd1369e3_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_563f762255"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_563f762255, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_563f762255:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_563f762255 = True
    with state._heap.frame(state, (local_t2p_l70190_c91141b0ec_0, local_t2p_l70191_6ded3e8856_1, local_t2p_l70192_8f724fe7a8_2, local_t2p_l70193_a1dd1369e3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l70194_e3016e6a59_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l70194_e3016e6a59_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l70194_e3016e6a59_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("current")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, value_10, value_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = local_t2p_l70194_e3016e6a59_5
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = value_15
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
            try:
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_19b1514201 = False
def fn____npm_cache_packages_40d85676dee7ae0556_19b1514201(state, local_t2p_l70416_72e2d94a05_0, local_t2p_l70417_f21ca6850b_1, local_t2p_l70418_4491e40bd9_2, local_t2p_l70419_1bafaaf717_3, local_t2p_l70420_7e10fab67f_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_19b1514201"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_19b1514201, unit_1f9095525dce, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_19b1514201:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_19b1514201 = True
    with state._heap.frame(state, (local_t2p_l70416_72e2d94a05_0, local_t2p_l70417_f21ca6850b_1, local_t2p_l70418_4491e40bd9_2, local_t2p_l70419_1bafaaf717_3, local_t2p_l70420_7e10fab67f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70416_72e2d94a05_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70420_7e10fab67f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70417_f21ca6850b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70418_4491e40bd9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70419_1bafaaf717_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70420_7e10fab67f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l70420_7e10fab67f_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l70420_7e10fab67f_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_96964a11cc(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_729db9de17 = False
def fn____npm_cache_packages_40d85676dee7ae0556_729db9de17(state, local_t2p_l70524_c02346e255_0, local_t2p_l70525_50c137b34a_1, local_t2p_l70526_17b415770e_2, local_t2p_l70527_e6f2cd02dc_3, local_t2p_l70528_3dfaa18000_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_729db9de17"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_729db9de17, unit_51fda80c043a, unit_737c6804da56
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_729db9de17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_5 as unit_737c6804da56
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_729db9de17 = True
    with state._heap.frame(state, (local_t2p_l70524_c02346e255_0, local_t2p_l70525_50c137b34a_1, local_t2p_l70526_17b415770e_2, local_t2p_l70527_e6f2cd02dc_3, local_t2p_l70528_3dfaa18000_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70524_c02346e255_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70528_3dfaa18000_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70525_50c137b34a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70526_17b415770e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70527_e6f2cd02dc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70528_3dfaa18000_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_7dd447ff33(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55 = False
def fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55(state, local_t2p_l70529_2ccbdd0f49_0, local_t2p_l70530_8efc750020_1, local_t2p_l70531_be2adb3be2_2, local_t2p_l70532_ee1e37030a_3, local_t2p_l70533_59474efdff_4, local_t2p_l70534_bdc4a87795_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55 = True
    with state._heap.frame(state, (local_t2p_l70529_2ccbdd0f49_0, local_t2p_l70530_8efc750020_1, local_t2p_l70531_be2adb3be2_2, local_t2p_l70532_ee1e37030a_3, local_t2p_l70533_59474efdff_4, local_t2p_l70534_bdc4a87795_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("initialState")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l70535_8b9f8e6650_9 = value_9
                _roots.scopes[-1].append(local_t2p_l70535_8b9f8e6650_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l70535_8b9f8e6650_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l70535_8b9f8e6650_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l70534_bdc4a87795_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l70529_2ccbdd0f49_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("H")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l70536_738007c69a_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l70536_738007c69a_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l70536_738007c69a_28
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = "useState"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l70537_bc3c8d814c_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l70537_bc3c8d814c_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l70536_738007c69a_28
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l70537_bc3c8d814c_36
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l70538_d70e653acc_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l70538_d70e653acc_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l70538_d70e653acc_44
                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l70536_738007c69a_28
                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l70537_bc3c8d814c_36
                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l70535_8b9f8e6650_9
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("initialState")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l70539_16b1dbdb5c_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l70539_16b1dbdb5c_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_51, value_54, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
