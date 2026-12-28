# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_top_49547____172ba857e4(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_49547____172ba857e4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c = False
def fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c"
    global _linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c, unit_5f1acd6a945c, unit_a129759e5133, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap import resource_0_db51a99638 as unit_a129759e5133
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_module_evaluate____8bc15b248c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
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
                value_4 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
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
                value_7 = state.global_resource_0_mjs_t2p_module_record____0362386b04.get()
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

_linked_fn_resource_0_mjs_t2p_call_848____732a58c8ed = False
def fn_resource_0_mjs_t2p_call_848____732a58c8ed(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5, local_t2p_l119_ee62bc8e3f_6, local_t2p_l120_83e9545801_7):
    "Generated function: fn_resource_0_mjs_t2p_call_848____732a58c8ed"
    global _linked_fn_resource_0_mjs_t2p_call_848____732a58c8ed, unit_6f581fc356f0
    if not _linked_fn_resource_0_mjs_t2p_call_848____732a58c8ed:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        _linked_fn_resource_0_mjs_t2p_call_848____732a58c8ed = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5, local_t2p_l119_ee62bc8e3f_6, local_t2p_l120_83e9545801_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l115_7d3eede67d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l116_1b5eaeac14_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l120_83e9545801_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l117_eddef7ff3e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l118_0f6ac37989_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_848____08f4157965(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_construct_573____8dd094bf71 = False
def fn_resource_0_mjs_t2p_construct_573____8dd094bf71(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4, local_t2p_l273_599ca134c8_5, local_t2p_l274_814c01004e_6):
    "Generated function: fn_resource_0_mjs_t2p_construct_573____8dd094bf71"
    global _linked_fn_resource_0_mjs_t2p_construct_573____8dd094bf71, unit_ad0ba3e4a0c1, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_construct_573____8dd094bf71:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_construct_573____8dd094bf71 = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4, local_t2p_l273_599ca134c8_5, local_t2p_l274_814c01004e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l268_7121389634_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l269_2fffba3d24_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l270_e75ef8568a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l272_de3e04135b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l271_bf8de92c10_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l273_599ca134c8_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l274_814c01004e_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_ctor_573____e9e9ade453(state, value_9, value_11, value_13, value_15, value_17, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4 = False
def fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4(state, local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4 = True
    with state._heap.frame(state, (local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l324_b4cf9a5979_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l324_b4cf9a5979_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30 = False
def fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30 = True
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l328_670452ffce_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ScriptRealmError")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l329_66e44cccec_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l329_66e44cccec_14)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = local_t2p_l329_66e44cccec_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("stage")
                                _stmt_stack[-1].append(value_18)
                                value_19 = "create"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_17, value_18, value_21)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_23 = local_t2p_l329_66e44cccec_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("realmId")
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l328_670452ffce_3.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("createOptions_5504")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("id")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_24, value_25, value_33)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_35 = local_t2p_l329_66e44cccec_14
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("message")
                                _stmt_stack[-1].append(value_37)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_38 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(True)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_38, value_39)
                                        _stmt_stack[-1].append(value_40)
                                        local_t2p_l330_a7a556d2e6_40 = value_40
                                        _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_40)
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l330_a7a556d2e6_40
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = "stringify"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_43, value_46)
                                        _stmt_stack[-1].append(value_47)
                                        local_t2p_l331_04a0b96ad3_47 = value_47
                                        _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_47)
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l330_a7a556d2e6_40
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l331_04a0b96ad3_47
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_50, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        local_t2p_l332_2e8e5cea2c_53 = value_53
                                        _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_53)
                                    value_55 = local_t2p_l332_2e8e5cea2c_53
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l330_a7a556d2e6_40
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l331_04a0b96ad3_47
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l328_670452ffce_3.get()
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell("createOptions_5504")
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_62, value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell(value_64)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell("id")
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_65, value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _roots.keep(_Vector([value_68], 1))
                                            local_t2p_l333_c4a0bbdee7_69 = _roots.bind(_Cell(value_69))
                                        value_71 = _roots.keep(local_t2p_l333_c4a0bbdee7_69)
                                        value_72 = value_71
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_56, value_58, value_60, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = value_74
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_76)
                                value_78 = value_77 + ""
                                value_79 = "script-realms: could not create iframe " + value_78
                                value_80 = value_79
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_80,))
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_36, value_37, value_82)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_84 = local_t2p_l329_66e44cccec_14
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell("cause")
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l328_670452ffce_3.get()
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("cause_6140")
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_88, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_85, value_86, value_91)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = local_t2p_l329_66e44cccec_14
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _roots.keep(_Vector([value_95], 1))
                        local_t2p_l334_b526001ead_96 = _roots.bind(_Cell(value_96))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = _roots.keep(local_t2p_l334_b526001ead_96)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_13, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_102)
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l328_670452ffce_3.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l325_70cef00322_0.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l326_c078a6d1d4_1.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l327_e6eb69a503_2.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                def value_112(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_113 = capture0.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture1.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture2.get()
                        value_118 = _Cell(value_117)
                        return value_112(value_114, value_116, value_118)
                    return _Function(fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_async_5497_6163_6367__0867b951b4), (state, capture0, capture1, capture2,))
                value_119 = _roots.keep(value_112(value_107, value_109, value_111))
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_105, value_120)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad = False
def fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, local_t2p_l338_73e917c1d2_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_6147_6163__46ccb236ad = True
    with state._heap.frame(state, (local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, local_t2p_l338_73e917c1d2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l338_73e917c1d2_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("frame_5523")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l339_697156627f_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l339_697156627f_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l339_697156627f_8
                    value_11 = value_10.tag
                    value_12 = value_11 == 0
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l339_697156627f_8
                        value_15 = value_14.tag
                        value_16 = value_15 == 1
                        value_13 = value_16
                    if value_13:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_17 = value_18
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l339_697156627f_8
                                local_t2p_l340_8671252379_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l340_8671252379_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l340_8671252379_19
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = "remove"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_22, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l341_e05c5baa67_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_26)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = local_t2p_l340_8671252379_19
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l341_e05c5baa67_26
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_29, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l342_b343c6b969_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l342_b343c6b969_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = local_t2p_l342_b343c6b969_32
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l340_8671252379_19
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l341_e05c5baa67_26
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            with _roots.heap.scope_context:
                                try:
                                    value_40 = _Vector([], 0)
                                    local_t2p_l343_a5205c3b57_40 = _roots.bind(_Cell(value_40))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = _roots.keep(local_t2p_l343_a5205c3b57_40)
                                value_43 = value_42
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_35, value_37, value_39, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = value_45
                        value_17 = value_46
                    value_47 = _roots.keep(value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l338_73e917c1d2_3.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l335_a902c26e78_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l336_38fbb941ca_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l337_e2a8cb9c5b_2.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture2.get()
                        value_62 = _Cell(value_61)
                        return value_56(value_58, value_60, value_62)
                    return _Function(fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_async_5497_6169_6367__c30e0a4c30), (state, capture0, capture1, capture2,))
                value_63 = _roots.keep(value_56(value_51, value_53, value_55))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_49, value_64)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5614_5632__7e298ec049 = False
def fn_resource_0_mjs_t2p_async_5497_5614_5632__7e298ec049(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5614_5632__7e298ec049"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5614_5632__7e298ec049, unit_8bbb157562b1, unit_a28d0c353178, unit_a75de213592d, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5614_5632__7e298ec049:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_5497_5614_5632__7e298ec049 = True
    with state._heap.frame(state, (local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l461_2459c399db_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("frame_5523")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l462_8dbc4a143e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l462_8dbc4a143e_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = "hidden"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        local_t2p_l463_04970c883d_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l463_04970c883d_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = True
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_13,))
                            local_t2p_l464_06b95a23fa_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l464_06b95a23fa_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l462_8dbc4a143e_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l463_04970c883d_11
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l464_06b95a23fa_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_17, value_19, value_21, value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_24 = local_t2p_l464_06b95a23fa_14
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
                value_27 = local_t2p_l461_2459c399db_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l458_738c2d6f83_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l459_f025a8fe43_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l460_9b507ad7c4_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a75de213592d.fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _Cell(value_40)
                        return value_35(value_37, value_39, value_41)
                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_async_5497_5632_5650__398df1a440), (state, capture0, capture1, capture2,))
                value_42 = _roots.keep(value_35(value_30, value_32, value_34))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_43)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5 = False
def fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5(state, local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, local_t2p_l1005_b9cccd6e93_2, local_t2p_l1006_14395d4aad_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5, unit_6f581fc356f0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5 = True
    with state._heap.frame(state, (local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, local_t2p_l1005_b9cccd6e93_2, local_t2p_l1006_14395d4aad_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1006_14395d4aad_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("url_3192")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1006_14395d4aad_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1003_db9667e87b_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1004_c427ada3bf_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1005_b9cccd6e93_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_async_3134_3196_3312__dc3d7da9f8), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_2312____63127774ca = False
def fn_resource_0_mjs_t2p_call_2312____63127774ca(state, local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1148_47a2de92d5_3, local_t2p_l1149_9821e3a5c3_4, local_t2p_l1150_5c304d2740_5):
    "Generated function: fn_resource_0_mjs_t2p_call_2312____63127774ca"
    global _linked_fn_resource_0_mjs_t2p_call_2312____63127774ca, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_2312____63127774ca:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_2312____63127774ca = True
    with state._heap.frame(state, (local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2, local_t2p_l1148_47a2de92d5_3, local_t2p_l1149_9821e3a5c3_4, local_t2p_l1150_5c304d2740_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1145_410750a4d8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1150_5c304d2740_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1147_0f0441cc3f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1148_47a2de92d5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_2312____f0374258db(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_10028____03f2518c81 = False
def fn_resource_0_mjs_t2p_call_10028____03f2518c81(state, local_t2p_l1506_64be332e84_0, local_t2p_l1507_9728d5a870_1, local_t2p_l1508_b6b480bde9_2, local_t2p_l1509_b53483743d_3, local_t2p_l1510_6138a3bfe8_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10028____03f2518c81"
    global _linked_fn_resource_0_mjs_t2p_call_10028____03f2518c81, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_call_10028____03f2518c81:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_call_10028____03f2518c81 = True
    with state._heap.frame(state, (local_t2p_l1506_64be332e84_0, local_t2p_l1507_9728d5a870_1, local_t2p_l1508_b6b480bde9_2, local_t2p_l1509_b53483743d_3, local_t2p_l1510_6138a3bfe8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1506_64be332e84_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1510_6138a3bfe8_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1507_9728d5a870_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_10028____175bacb963(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

def fn_resource_0_mjs_t2p_fn_11617____c2f9052bf6(state, local_t2p_l1732_87c7f8248c_0, local_t2p_l1733_9f592727ef_1, local_t2p_l1734_7752b93034_2, local_t2p_l1735_548abfbf50_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_11617____c2f9052bf6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l1735_548abfbf50_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1732_87c7f8248c_0, local_t2p_l1733_9f592727ef_1, local_t2p_l1734_7752b93034_2, local_t2p_l1735_548abfbf50_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_11663____0ab2d3a6c7 = False
def fn_resource_0_mjs_t2p_call_11663____0ab2d3a6c7(state, local_t2p_l1824_952d32cf88_0, local_t2p_l1825_e924b29b3d_1, local_t2p_l1826_6cd1953177_2, local_t2p_l1827_f7662526a7_3, local_t2p_l1828_cf725f22ef_4, local_t2p_l1829_2c9532b21a_5):
    "Generated function: fn_resource_0_mjs_t2p_call_11663____0ab2d3a6c7"
    global _linked_fn_resource_0_mjs_t2p_call_11663____0ab2d3a6c7, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs_t2p_call_11663____0ab2d3a6c7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs_t2p_call_11663____0ab2d3a6c7 = True
    with state._heap.frame(state, (local_t2p_l1824_952d32cf88_0, local_t2p_l1825_e924b29b3d_1, local_t2p_l1826_6cd1953177_2, local_t2p_l1827_f7662526a7_3, local_t2p_l1828_cf725f22ef_4, local_t2p_l1829_2c9532b21a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1824_952d32cf88_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1825_e924b29b3d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1829_2c9532b21a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1826_6cd1953177_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1827_f7662526a7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_11663____87ff82b994(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_14502____e399f79465 = False
def fn_resource_0_mjs_t2p_call_14502____e399f79465(state, local_t2p_l1885_76ecdb8310_0, local_t2p_l1886_7ac3c057ab_1, local_t2p_l1887_e8d24eeff2_2, local_t2p_l1888_4a70e2bfc5_3, local_t2p_l1889_15e4a43fb1_4, local_t2p_l1890_ed09ee3299_5):
    "Generated function: fn_resource_0_mjs_t2p_call_14502____e399f79465"
    global _linked_fn_resource_0_mjs_t2p_call_14502____e399f79465, unit_891d62c5f64a, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_14502____e399f79465:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_14502____e399f79465 = True
    with state._heap.frame(state, (local_t2p_l1885_76ecdb8310_0, local_t2p_l1886_7ac3c057ab_1, local_t2p_l1887_e8d24eeff2_2, local_t2p_l1888_4a70e2bfc5_3, local_t2p_l1889_15e4a43fb1_4, local_t2p_l1890_ed09ee3299_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1885_76ecdb8310_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1886_7ac3c057ab_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1890_ed09ee3299_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1887_e8d24eeff2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1888_4a70e2bfc5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1890_ed09ee3299_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_14502____6ecda2615d(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_fn_14824____300d6b9ec4 = False
def fn_resource_0_mjs_t2p_fn_14824____300d6b9ec4(state, local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_14824____300d6b9ec4"
    global _linked_fn_resource_0_mjs_t2p_fn_14824____300d6b9ec4, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_14824____300d6b9ec4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_14824____300d6b9ec4 = True
    with state._heap.frame(state, (local_t2p_l1931_a8be34675c_0, local_t2p_l1932_807f741944_1, local_t2p_l1933_0e7d03d5a6_2, local_t2p_l1934_a5aa7af499_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1931_a8be34675c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = False
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l1935_873eb7d470_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1935_873eb7d470_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("setDragging")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_8, value_10, value_18, value_19, value_20)
                _stmt_stack[-1].append(value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_14896____7822443e9b = False
def fn_resource_0_mjs_t2p_fn_14896____7822443e9b(state, local_t2p_l1941_e81d1b1fb1_0, local_t2p_l1942_30afcc0432_1, local_t2p_l1943_6e28042bce_2, local_t2p_l1944_e286f8afbd_3, local_t2p_l1945_c177fcdab3_4, local_t2p_l1946_3867da3718_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_14896____7822443e9b"
    global _linked_fn_resource_0_mjs_t2p_fn_14896____7822443e9b, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_14896____7822443e9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_14896____7822443e9b = True
    with state._heap.frame(state, (local_t2p_l1941_e81d1b1fb1_0, local_t2p_l1942_30afcc0432_1, local_t2p_l1943_6e28042bce_2, local_t2p_l1944_e286f8afbd_3, local_t2p_l1945_c177fcdab3_4, local_t2p_l1946_3867da3718_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1942_30afcc0432_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1947_7d23d56ec0_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1947_7d23d56ec0_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = "current"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        local_t2p_l1948_3a6e1f72a0_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1948_3a6e1f72a0_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1941_e81d1b1fb1_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell("current")
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell("sidebar")
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l1949_63bca7a4ee_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_22)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_24 = local_t2p_l1947_7d23d56ec0_9
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1948_3a6e1f72a0_12
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1949_63bca7a4ee_22
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_25, value_27, value_29, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = local_t2p_l1949_63bca7a4ee_22
                        value_33 = value_32
                    value_34 = _roots.keep(value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l1943_6e28042bce_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = True
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_41,))
                        value_43 = _Cell(value_42)
                        value_44 = _Vector([value_43], 1)
                        local_t2p_l1950_d33c759ad1_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l1950_d33c759ad1_44)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("setDragging")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_38, value_40, value_48, value_49, value_50)
                _stmt_stack[-1].append(value_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_19010____7066ab8ffa = False
def fn_resource_0_mjs_t2p_fn_19010____7066ab8ffa(state, local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3, local_t2p_l2564_b16b5e73f4_4, local_t2p_l2565_90f0dea003_5, local_t2p_l2566_a0bd36453a_6, local_t2p_l2567_2b1d7feea3_7, local_t2p_l2568_45b3acf7d9_8, local_t2p_l2569_1d1a1e4247_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_19010____7066ab8ffa"
    global _linked_fn_resource_0_mjs_t2p_fn_19010____7066ab8ffa, unit_0f7ae018257e, unit_2d3b924127bd, unit_36522bb3f655, unit_4c2ce7d21b60, unit_51fda80c043a, unit_6f581fc356f0, unit_73e301235121, unit_891d62c5f64a, unit_978244ecfe9e, unit_a28d0c353178, unit_a75de213592d, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_19010____7066ab8ffa:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_19010____7066ab8ffa = True
    with state._heap.frame(state, (local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3, local_t2p_l2564_b16b5e73f4_4, local_t2p_l2565_90f0dea003_5, local_t2p_l2566_a0bd36453a_6, local_t2p_l2567_2b1d7feea3_7, local_t2p_l2568_45b3acf7d9_8, local_t2p_l2569_1d1a1e4247_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("widths")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2570_dcb02b1c23_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2570_dcb02b1c23_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l2570_dcb02b1c23_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2564_b16b5e73f4_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l2569_1d1a1e4247_9.get()
                        value_24 = _Cell(value_23)
                        value_25 = _Vector([value_24], 1)
                        local_t2p_l2571_ed79840e72_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l2571_ed79840e72_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("restoreWidths")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_20, value_22, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_35,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l2560_5c25be2b10_0.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell("defineStore")
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_40, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_47)
                                local_t2p_l2572_c284b25096_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l2572_c284b25096_47)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_49 = local_t2p_l2572_c284b25096_47
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("init")
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell("init")
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(0.0)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell("()=>({panelInfo:{activePanelId:null},layoutInfo:{sidebar:widths.sidebar,viewportWidth:window.innerWidth,narrowExpanded:false,rightbar:widths.rightbar,rightbarShown:false,rightbarTrack:false,rightbarFullscreen:false,rightbarInstant:false}})")
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(False)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(True)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l2570_dcb02b1c23_13
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                def value_59(capture0):
                                    def invoke(argument1, argument2, argument3, argument4):
                                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_19136____f39a34485a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_60 = capture0.get()
                                        value_61 = _Cell(value_60)
                                        return value_59(value_61)
                                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_19136____f39a34485a, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_19136____f39a34485a), (state, capture0,))
                                value_62 = _roots.keep(value_59(value_58))
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_52, value_53, value_54, value_55, value_56, value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_50, value_51, value_65)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_67 = local_t2p_l2572_c284b25096_47
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("actions")
                                _stmt_stack[-1].append(value_69)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                        _stmt_stack[-1].append(value_70)
                                        local_t2p_l2573_0f832ae1f2_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l2573_0f832ae1f2_70)
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l2573_0f832ae1f2_70
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell("selectPanel")
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell("selectPanel")
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell("(d,panelId)=>{d.panelInfo.activePanelId=panelId;if(d.layoutInfo.viewportWidth<768)d.layoutInfo.narrowExpanded=false}")
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(False)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(True)
                                        _stmt_stack[-1].append(value_79)
                                        def value_80():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_19397____cb294f4d67(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_80()
                                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_19397____cb294f4d67, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_19397____cb294f4d67), (state, ))
                                        value_81 = _roots.keep(value_80())
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_75, value_76, value_77, value_78, value_79, value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_73, value_74, value_84)
                                    with _roots.heap.statement_context:
                                        value_86 = local_t2p_l2573_0f832ae1f2_70
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell("retainMainPanels")
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell("retainMainPanels")
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell("(d,panelIds)=>{if(d.panelInfo.activePanelId!==null&&!panelIds.includes(d.panelInfo.activePanelId))d.panelInfo.activePanelId=null}")
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell(False)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(True)
                                        _stmt_stack[-1].append(value_93)
                                        def value_94():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19531____d028e46946(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_94()
                                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19531____d028e46946, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_19531____d028e46946), (state, ))
                                        value_95 = _roots.keep(value_94())
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_89, value_90, value_91, value_92, value_93, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_87, value_88, value_98)
                                    with _roots.heap.statement_context:
                                        value_100 = local_t2p_l2573_0f832ae1f2_70
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell("setSidebar")
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell("setSidebar")
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell("(d,px)=>{d.layoutInfo.rightbarInstant=false;d.layoutInfo.sidebar=clampWidth(px,264,420)}")
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _Cell(False)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(True)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = local_t2p_l2563_945700f8cb_3.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        def value_110(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_19672____6ec126a8c0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_111 = capture0.get()
                                                value_112 = _Cell(value_111)
                                                return value_110(value_112)
                                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_19672____6ec126a8c0, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_19672____6ec126a8c0), (state, capture0,))
                                        value_113 = _roots.keep(value_110(value_109))
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_103, value_104, value_105, value_106, value_107, value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_101, value_102, value_116)
                                    with _roots.heap.statement_context:
                                        value_118 = local_t2p_l2573_0f832ae1f2_70
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell("toggleSidebar")
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell("toggleSidebar")
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell("d=>{d.layoutInfo.rightbarInstant=false;if(d.layoutInfo.viewportWidth<1024)d.layoutInfo.narrowExpanded=!d.layoutInfo.narrowExpanded;else d.layoutInfo.sidebar=d.layoutInfo.sidebar===0?280:0}")
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(False)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(True)
                                        _stmt_stack[-1].append(value_125)
                                        def value_126():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_19775____e203b37c95(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_126()
                                            return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_19775____e203b37c95, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_19775____e203b37c95), (state, ))
                                        value_127 = _roots.keep(value_126())
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_121, value_122, value_123, value_124, value_125, value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_119, value_120, value_130)
                                    with _roots.heap.statement_context:
                                        value_132 = local_t2p_l2573_0f832ae1f2_70
                                        value_133 = _Cell(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell("setViewportWidth")
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell("setViewportWidth")
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell("(d,width)=>{if(d.layoutInfo.viewportWidth===width)return;d.layoutInfo.rightbarInstant=false;if(d.layoutInfo.viewportWidth<1024!==width<1024||d.layoutInfo.viewportWidth<768!==width<768)d.layoutInfo.narrowExpanded=false;d.layoutInfo.viewportWidth=width}")
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _Cell(False)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(True)
                                        _stmt_stack[-1].append(value_139)
                                        def value_140():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_19981____e4822808b0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_140()
                                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_19981____e4822808b0, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_19981____e4822808b0), (state, ))
                                        value_141 = _roots.keep(value_140())
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_135, value_136, value_137, value_138, value_139, value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_133, value_134, value_144)
                                    with _roots.heap.statement_context:
                                        value_146 = local_t2p_l2573_0f832ae1f2_70
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell("setRightbar")
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _Cell("setRightbar")
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell("(d,px)=>{d.layoutInfo.rightbarInstant=false;d.layoutInfo.rightbar=clampWidth(px,300,Math.max(300,d.layoutInfo.viewportWidth*RIGHTBAR_MAX_RATIO))}")
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _Cell(False)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(True)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = local_t2p_l2561_a57989ca00_1.get()
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = local_t2p_l2563_945700f8cb_3.get()
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        def value_158(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_20245____2b398e8645(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_159 = capture0.get()
                                                value_160 = _Cell(value_159)
                                                value_161 = capture1.get()
                                                value_162 = _Cell(value_161)
                                                return value_158(value_160, value_162)
                                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_20245____2b398e8645, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_20245____2b398e8645), (state, capture0, capture1,))
                                        value_163 = _roots.keep(value_158(value_155, value_157))
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_149, value_150, value_151, value_152, value_153, value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_147, value_148, value_166)
                                    with _roots.heap.statement_context:
                                        value_168 = local_t2p_l2573_0f832ae1f2_70
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = _Cell("openRightbar")
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = _Cell("openRightbar")
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(3.0)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell("(d,track,fullscreen)=>{if(!d.layoutInfo.rightbarShown||d.layoutInfo.rightbarTrack!==track||d.layoutInfo.rightbarFullscreen!==fullscreen)d.layoutInfo.rightbarInstant=d.layoutInfo.rightbarFullscreen&&!fullscreen;if(!d.layoutInfo.rightbarShown&&d.layoutInfo.viewportWidth<1024)d.layoutInfo.narrowExpanded=false;d.layoutInfo.rightbar??=Math.max(300,Math.round(d.layoutInfo.viewportWidth*RIGHTBAR_DEFAULT_RATIO));d.layoutInfo.rightbarShown=true;d.layoutInfo.rightbarTrack=track;d.layoutInfo.rightbarFullscreen=fullscreen}")
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = _Cell(False)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(True)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = local_t2p_l2562_38437dc815_2.get()
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell(value_176)
                                        _stmt_stack[-1].append(value_177)
                                        def value_178(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_20404____bebdbb31f4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_179 = capture0.get()
                                                value_180 = _Cell(value_179)
                                                return value_178(value_180)
                                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_20404____bebdbb31f4, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_20404____bebdbb31f4), (state, capture0,))
                                        value_181 = _roots.keep(value_178(value_177))
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_171, value_172, value_173, value_174, value_175, value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_169, value_170, value_184)
                                    with _roots.heap.statement_context:
                                        value_186 = local_t2p_l2573_0f832ae1f2_70
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _Cell("closeRightbar")
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell("closeRightbar")
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = _Cell("d=>{if(d.layoutInfo.rightbarShown)d.layoutInfo.rightbarInstant=d.layoutInfo.rightbarFullscreen;d.layoutInfo.rightbarShown=false;d.layoutInfo.rightbarTrack=false;d.layoutInfo.rightbarFullscreen=false}")
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell(False)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _Cell(True)
                                        _stmt_stack[-1].append(value_193)
                                        def value_194():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_20935____efbce900da(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_194()
                                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_20935____efbce900da, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_20935____efbce900da), (state, ))
                                        value_195 = _roots.keep(value_194())
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_189, value_190, value_191, value_192, value_193, value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = _Cell(value_197)
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_187, value_188, value_198)
                                    value_200 = local_t2p_l2573_0f832ae1f2_70
                                    value_201 = value_200
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_68, value_69, value_202)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_204 = local_t2p_l2572_c284b25096_47
                            value_205 = value_204
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _roots.keep(_Vector([value_206], 1))
                        local_t2p_l2574_1685376ba2_207 = _roots.bind(_Cell(value_207))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_209 = _roots.keep(local_t2p_l2574_1685376ba2_207)
                    value_210 = value_209
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("")
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(False)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_44, value_46, value_211, value_212, value_213)
                _stmt_stack[-1].append(value_214)
                _roots.operands[0].append(value_214)
                return value_214
            except (_Return, _Thrown) as _stmt_error:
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
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_215)
                return value_215
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_26376____3fc727bb8b = False
def fn_resource_0_mjs_t2p_call_26376____3fc727bb8b(state, local_t2p_l2724_7a41f7a24a_0, local_t2p_l2725_184d5c3999_1, local_t2p_l2726_5408b73ac5_2, local_t2p_l2727_3707101972_3):
    "Generated function: fn_resource_0_mjs_t2p_call_26376____3fc727bb8b"
    global _linked_fn_resource_0_mjs_t2p_call_26376____3fc727bb8b, unit_05b0e11c6767, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_26376____3fc727bb8b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_26376____3fc727bb8b = True
    with state._heap.frame(state, (local_t2p_l2724_7a41f7a24a_0, local_t2p_l2725_184d5c3999_1, local_t2p_l2726_5408b73ac5_2, local_t2p_l2727_3707101972_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2727_3707101972_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2724_7a41f7a24a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2725_184d5c3999_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2727_3707101972_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_26376____4981e68e67(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_call_27912____9cf3b80502 = False
def fn_resource_0_mjs_t2p_call_27912____9cf3b80502(state, local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1, local_t2p_l2866_fc3f3a72d8_2, local_t2p_l2867_8f9bdcf0d5_3, local_t2p_l2868_b317765c19_4):
    "Generated function: fn_resource_0_mjs_t2p_call_27912____9cf3b80502"
    global _linked_fn_resource_0_mjs_t2p_call_27912____9cf3b80502, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_27912____9cf3b80502:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_27912____9cf3b80502 = True
    with state._heap.frame(state, (local_t2p_l2864_eb82e885b4_0, local_t2p_l2865_2f44a2d4a9_1, local_t2p_l2866_fc3f3a72d8_2, local_t2p_l2867_8f9bdcf0d5_3, local_t2p_l2868_b317765c19_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2864_eb82e885b4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2868_b317765c19_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2865_2f44a2d4a9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2866_fc3f3a72d8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_27912____d68db9ff25(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_23507____116f93b1cb = False
def fn_resource_0_mjs_t2p_call_23507____116f93b1cb(state, local_t2p_l3235_8ad622198f_0, local_t2p_l3236_51ea311a8c_1, local_t2p_l3237_7843472b51_2, local_t2p_l3238_a976f5c348_3, local_t2p_l3239_84e9b8a2b7_4):
    "Generated function: fn_resource_0_mjs_t2p_call_23507____116f93b1cb"
    global _linked_fn_resource_0_mjs_t2p_call_23507____116f93b1cb, unit_48257737a064, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_23507____116f93b1cb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_23507____116f93b1cb = True
    with state._heap.frame(state, (local_t2p_l3235_8ad622198f_0, local_t2p_l3236_51ea311a8c_1, local_t2p_l3237_7843472b51_2, local_t2p_l3238_a976f5c348_3, local_t2p_l3239_84e9b8a2b7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3235_8ad622198f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3239_84e9b8a2b7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3236_51ea311a8c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3237_7843472b51_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3239_84e9b8a2b7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_23507____ba9a6ceb12(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_36034____1a6f4abbba = False
def fn_resource_0_mjs_t2p_call_36034____1a6f4abbba(state, local_t2p_l3715_5d6e6b5bcc_0, local_t2p_l3716_368c3678c3_1, local_t2p_l3717_99ae79391c_2, local_t2p_l3718_ae1a8eee94_3):
    "Generated function: fn_resource_0_mjs_t2p_call_36034____1a6f4abbba"
    global _linked_fn_resource_0_mjs_t2p_call_36034____1a6f4abbba, unit_6f581fc356f0, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_36034____1a6f4abbba:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_36034____1a6f4abbba = True
    with state._heap.frame(state, (local_t2p_l3715_5d6e6b5bcc_0, local_t2p_l3716_368c3678c3_1, local_t2p_l3717_99ae79391c_2, local_t2p_l3718_ae1a8eee94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3718_ae1a8eee94_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3715_5d6e6b5bcc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3716_368c3678c3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3718_ae1a8eee94_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_36034____8e3f40d09e(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_fn_36095____7d365e26fe = False
def fn_resource_0_mjs_t2p_fn_36095____7d365e26fe(state, local_t2p_l3719_cfd931711f_0, local_t2p_l3720_1b1450e5c8_1, local_t2p_l3721_142ef24494_2, local_t2p_l3722_5c14e8ee6e_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_36095____7d365e26fe"
    global _linked_fn_resource_0_mjs_t2p_fn_36095____7d365e26fe, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_36095____7d365e26fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_36095____7d365e26fe = True
    with state._heap.frame(state, (local_t2p_l3719_cfd931711f_0, local_t2p_l3720_1b1450e5c8_1, local_t2p_l3721_142ef24494_2, local_t2p_l3722_5c14e8ee6e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3722_5c14e8ee6e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = "./client.react-dom-client.js"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l3723_a1300b7e6f_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l3723_a1300b7e6f_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("require")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_6, value_8, value_16, value_17, value_18)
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

_linked_fn_resource_0_mjs_t2p_ctor_36548____5f9e494075 = False
def fn_resource_0_mjs_t2p_ctor_36548____5f9e494075(state, local_t2p_l3788_5e914b8f23_0, local_t2p_l3789_f969c2b7ad_1, local_t2p_l3790_1a03352664_2, local_t2p_l3791_6fcf2a2e7b_3, local_t2p_l3792_c3f9b5b158_4):
    "Generated function: fn_resource_0_mjs_t2p_ctor_36548____5f9e494075"
    global _linked_fn_resource_0_mjs_t2p_ctor_36548____5f9e494075, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_resource_0_mjs_t2p_ctor_36548____5f9e494075:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_resource_0_mjs_t2p_ctor_36548____5f9e494075 = True
    with state._heap.frame(state, (local_t2p_l3788_5e914b8f23_0, local_t2p_l3789_f969c2b7ad_1, local_t2p_l3790_1a03352664_2, local_t2p_l3791_6fcf2a2e7b_3, local_t2p_l3792_c3f9b5b158_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3790_1a03352664_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3789_f969c2b7ad_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3791_6fcf2a2e7b_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3788_5e914b8f23_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3792_c3f9b5b158_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_61c072d984(state, value_7, value_9, value_11, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3789_f969c2b7ad_1.value = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l3789_f969c2b7ad_1.get()
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_43909____1eb4e5becc = False
def fn_resource_0_mjs_t2p_call_43909____1eb4e5becc(state, local_t2p_l4241_2567d66000_0, local_t2p_l4242_5408507277_1, local_t2p_l4243_216da8f98f_2, local_t2p_l4244_6b8076311e_3, local_t2p_l4245_34010e6767_4, local_t2p_l4246_c3654b9083_5, local_t2p_l4247_bf538428bc_6, local_t2p_l4248_fcc08e2e7b_7, local_t2p_l4249_aa9f1090b6_8):
    "Generated function: fn_resource_0_mjs_t2p_call_43909____1eb4e5becc"
    global _linked_fn_resource_0_mjs_t2p_call_43909____1eb4e5becc, unit_2a4ff9200202
    if not _linked_fn_resource_0_mjs_t2p_call_43909____1eb4e5becc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        _linked_fn_resource_0_mjs_t2p_call_43909____1eb4e5becc = True
    with state._heap.frame(state, (local_t2p_l4241_2567d66000_0, local_t2p_l4242_5408507277_1, local_t2p_l4243_216da8f98f_2, local_t2p_l4244_6b8076311e_3, local_t2p_l4245_34010e6767_4, local_t2p_l4246_c3654b9083_5, local_t2p_l4247_bf538428bc_6, local_t2p_l4248_fcc08e2e7b_7, local_t2p_l4249_aa9f1090b6_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4241_2567d66000_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4242_5408507277_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4243_216da8f98f_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4244_6b8076311e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4245_34010e6767_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4249_aa9f1090b6_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4246_c3654b9083_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4247_bf538428bc_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_43909____51c3022d2e(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_45050____6f7df17274 = False
def fn_resource_0_mjs_t2p_fn_45050____6f7df17274(state, local_t2p_l4573_e8eed5d047_0, local_t2p_l4574_1c62f61de2_1, local_t2p_l4575_36995dc953_2, local_t2p_l4576_b7de41d094_3, local_t2p_l4577_d04a71739e_4, local_t2p_l4578_cfcb481626_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_45050____6f7df17274"
    global _linked_fn_resource_0_mjs_t2p_fn_45050____6f7df17274, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_45050____6f7df17274:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_45050____6f7df17274 = True
    with state._heap.frame(state, (local_t2p_l4573_e8eed5d047_0, local_t2p_l4574_1c62f61de2_1, local_t2p_l4575_36995dc953_2, local_t2p_l4576_b7de41d094_3, local_t2p_l4577_d04a71739e_4, local_t2p_l4578_cfcb481626_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4578_cfcb481626_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_384820____65bca7602d(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l4579_3b74ec5157_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        local_t2p_l4580_6ed740489d_10 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_12 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l4579_3b74ec5157_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_385650___af65731505(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l4580_6ed740489d_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_13:
                                if value_13.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4581_0c68212ae6_17 = _roots.bind(_Cell(value_13.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l4579_3b74ec5157_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDestructureClose_386909_96b095f5ae(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l4582_84a9024757_26 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4583_be6be0ec77_27 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_29 = local_t2p_l4581_0c68212ae6_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_1aae260824799b", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_13:
                            value_12 = value_13
                        if not isinstance(value_12, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_12):
                                    pass
                            except BaseException as value_13:
                                value_12 = value_13
                        if value_12 is not None:
                            raise value_12
                    value_30 = local_t2p_l4580_6ed740489d_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l4584_35a431e24c_31 = value_31
                _roots.scopes[-1].append(local_t2p_l4584_35a431e24c_31)
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l4579_3b74ec5157_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDestructureFinish_38657_cba868b483(state, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l4584_35a431e24c_31
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("spec")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = 0.0
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_42,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_41, value_46)
                        value_48 = not (value_47)
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l4585_bafb6f2d70_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l4585_bafb6f2d70_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l4585_bafb6f2d70_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_53)
                    if value_54:
                        value_56 = local_t2p_l4584_35a431e24c_31
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("parent")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l4574_1c62f61de2_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_60, value_62)
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_55 = value_65
                    else:
                        value_66 = local_t2p_l4585_bafb6f2d70_50
                        value_55 = value_66
                    value_67 = _roots.keep(value_55)
                raise _Return(value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_45964____372fff5944 = False
def fn_resource_0_mjs_t2p_call_45964____372fff5944(state, local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1, local_t2p_l4741_d1f910d251_2, local_t2p_l4742_57f4cab4ff_3, local_t2p_l4743_4ea4556c09_4, local_t2p_l4744_39287170c7_5, local_t2p_l4745_13d95fb8c9_6):
    "Generated function: fn_resource_0_mjs_t2p_call_45964____372fff5944"
    global _linked_fn_resource_0_mjs_t2p_call_45964____372fff5944, unit_48257737a064, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_45964____372fff5944:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_45964____372fff5944 = True
    with state._heap.frame(state, (local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1, local_t2p_l4741_d1f910d251_2, local_t2p_l4742_57f4cab4ff_3, local_t2p_l4743_4ea4556c09_4, local_t2p_l4744_39287170c7_5, local_t2p_l4745_13d95fb8c9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4739_af941952d0_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4740_3d84062337_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4741_d1f910d251_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4745_13d95fb8c9_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4742_57f4cab4ff_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4743_4ea4556c09_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4745_13d95fb8c9_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_45964____51ad6d1149(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_46377____7446539fb0 = False
def fn_resource_0_mjs_t2p_call_46377____7446539fb0(state, local_t2p_l4796_3728be6f79_0, local_t2p_l4797_99afa7bead_1, local_t2p_l4798_6e365cd059_2, local_t2p_l4799_b8b7c58b81_3, local_t2p_l4800_b9d8fc4742_4):
    "Generated function: fn_resource_0_mjs_t2p_call_46377____7446539fb0"
    global _linked_fn_resource_0_mjs_t2p_call_46377____7446539fb0, unit_6f581fc356f0, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_46377____7446539fb0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_46377____7446539fb0 = True
    with state._heap.frame(state, (local_t2p_l4796_3728be6f79_0, local_t2p_l4797_99afa7bead_1, local_t2p_l4798_6e365cd059_2, local_t2p_l4799_b8b7c58b81_3, local_t2p_l4800_b9d8fc4742_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4796_3728be6f79_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4800_b9d8fc4742_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4797_99afa7bead_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4798_6e365cd059_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4800_b9d8fc4742_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_46377____5e74ae750b(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_44773____95df3151b6 = False
def fn_resource_0_mjs_t2p_method_44773____95df3151b6(state, local_t2p_l4840_6ca013649a_0, local_t2p_l4841_f243451070_1, local_t2p_l4842_5606ffa0d0_2, local_t2p_l4843_7c847da269_3, local_t2p_l4844_81ac21db89_4):
    "Generated function: fn_resource_0_mjs_t2p_method_44773____95df3151b6"
    global _linked_fn_resource_0_mjs_t2p_method_44773____95df3151b6, unit_0f7ae018257e, unit_232313f05355, unit_2a4ff9200202, unit_4d89f1d7a209, unit_891d62c5f64a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a75de213592d, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_44773____95df3151b6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_44773____95df3151b6 = True
    with state._heap.frame(state, (local_t2p_l4840_6ca013649a_0, local_t2p_l4841_f243451070_1, local_t2p_l4842_5606ffa0d0_2, local_t2p_l4843_7c847da269_3, local_t2p_l4844_81ac21db89_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4845_2f76b3e0b9_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4845_2f76b3e0b9_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4846_2eb75fbac4_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4846_2eb75fbac4_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("slots")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l4847_cc2a9b0733_16 = value_16
                _roots.scopes[-1].append(local_t2p_l4847_cc2a9b0733_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = _Cell("factories")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l4848_7e4efc549c_20 = value_20
                _roots.scopes[-1].append(local_t2p_l4848_7e4efc549c_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l4845_2f76b3e0b9_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("(name,seen)=>{const record=this.records.get(name);if(record?.spec===void 0||seen.has(name))return void 0;const branch=new Set(seen);branch.add(name);const active=new Set(this.entriesOfSlot(name));const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===name).flatMap(([child])=>{const node=buildSlot(child,branch);return node===void 0?[]:[node]});return{type:`slot`,name,kind:record.spec.kind,scope:record.spec.scope,...record.declaredBy===void 0?{}:{declaredBy:record.declaredBy},occupants:record.entries.map(entry=>({...entry.registrant===void 0?{}:{registrant:entry.registrant},...entry.options.key===void 0?{}:{key:entry.options.key},...entry.options.id===void 0?{}:{id:entry.options.id},...entry.options.order===void 0?{}:{order:entry.options.order},priority:entry.options.priority??0,active:active.has(entry)})),children}}")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4840_6ca013649a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4843_7c847da269_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4845_2f76b3e0b9_8
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_44804____e9db2fa0e0(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _storage._copy_1aae260824799b(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        return value_35(value_37, value_40, value_42)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_44804____e9db2fa0e0, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_44804____e9db2fa0e0), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_35(value_30, value_32, value_34))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_24, value_25, value_26, value_27, value_28, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l4846_2eb75fbac4_12
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("buildFactory")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(1.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("name=>{const definition=this.factories.get(name)?.definition;if(definition===void 0)return void 0;const nodeName=`factory:${name}`;const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===nodeName).flatMap(([child])=>{const node=buildSlot(child,new Set([nodeName]));return node===void 0?[]:[node]});return{type:`factory`,name,scope:definition.scope,...definition.registrant===void 0?{}:{registrant:definition.registrant},children}}")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l4840_6ca013649a_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l4843_7c847da269_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l4845_2f76b3e0b9_8
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_45705____e8359c49e8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _storage._copy_1aae260824799b(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        return value_61(value_63, value_66, value_68)
                    return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_45705____e8359c49e8, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_45705____e8359c49e8), (state, capture0, capture1, capture2,))
                value_69 = _roots.keep(value_61(value_56, value_58, value_60))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_50, value_51, value_52, value_53, value_54, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l4844_81ac21db89_4.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    try:
                        value_76 = 0.0
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_76,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_75, value_80)
                value_82 = not (value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_85)
                if value_86:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("node")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_87, value_88)
                            _stmt_stack[-1].append(value_89)
                            local_t2p_l4849_a78f045438_89 = value_89
                            _roots.scopes[-1].append(local_t2p_l4849_a78f045438_89)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_91 = local_t2p_l4849_a78f045438_89
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            with _roots.heap.scope_context:
                                try:
                                    value_93 = local_t2p_l4844_81ac21db89_4.get()
                                    local_t2p_l4850_0f001422af_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l4850_0f001422af_93)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l4850_0f001422af_93
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "startsWith"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l4851_36d0339de4_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l4851_36d0339de4_100)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_102 = local_t2p_l4850_0f001422af_93
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l4851_36d0339de4_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_103, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l4852_b57aaf2bfe_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l4852_b57aaf2bfe_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l4852_b57aaf2bfe_106
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l4850_0f001422af_93
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l4851_36d0339de4_100
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = "factory:"
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_114,))
                                        value_116 = _Cell(value_115)
                                        value_117 = _Vector([value_116], 1)
                                        local_t2p_l4853_e163f13481_117 = _roots.bind(_Cell(value_117))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_119 = _roots.keep(local_t2p_l4853_e163f13481_117)
                                    value_120 = value_119
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_109, value_111, value_113, value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = value_122
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_124)
                            if value_125:
                                value_127 = local_t2p_l4846_2eb75fbac4_12
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_133():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_134 = local_t2p_l4844_81ac21db89_4.get()
                                                    local_t2p_l4854_e1d866f080_134 = value_134
                                                    _roots.scopes[-1].append(local_t2p_l4854_e1d866f080_134)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_136 = local_t2p_l4854_e1d866f080_134
                                                    value_137 = _Cell(value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = "slice"
                                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_138,))
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_137, value_140)
                                                    _stmt_stack[-1].append(value_141)
                                                    local_t2p_l4855_25cada338f_141 = value_141
                                                    _roots.scopes[-1].append(local_t2p_l4855_25cada338f_141)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_143 = local_t2p_l4854_e1d866f080_134
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = local_t2p_l4855_25cada338f_141
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_144, value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    local_t2p_l4856_af654778d0_147 = value_147
                                                    _roots.scopes[-1].append(local_t2p_l4856_af654778d0_147)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_149 = local_t2p_l4856_af654778d0_147
                                                value_150 = _Cell(value_149)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = local_t2p_l4854_e1d866f080_134
                                                value_152 = _Cell(value_151)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = local_t2p_l4855_25cada338f_141
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_155 = 8.0
                                                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_155,))
                                                        value_157 = _Cell(value_156)
                                                        value_158 = _Vector([value_157], 1)
                                                        local_t2p_l4857_97918779c9_158 = _roots.bind(_Cell(value_158))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_160 = _roots.keep(local_t2p_l4857_97918779c9_158)
                                                    value_161 = value_160
                                                value_162 = _Cell(value_161)
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_150, value_152, value_154, value_162)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = value_163
                                            return value_164
                                        value_165 = _roots.keep(value_133())
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _roots.keep(_Vector([value_166], 1))
                                        local_t2p_l4858_100dc5fad7_167 = _roots.bind(_Cell(value_167))
                                    value_169 = _roots.keep(local_t2p_l4858_100dc5fad7_167)
                                    value_170 = value_169
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("buildFactory")
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(True)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_130, value_132, value_171, value_172, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_126 = value_174
                            else:
                                value_175 = local_t2p_l4845_2f76b3e0b9_8
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l4844_81ac21db89_4.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell("Set")
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(True)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_183, value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        def value_187():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_188 = _Vector([], 0)
                                                    local_t2p_l4859_e5344d7d4f_188 = _roots.bind(_Cell(value_188))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_190 = _roots.keep(local_t2p_l4859_e5344d7d4f_188)
                                                value_191 = value_190
                                            return value_191
                                        value_192 = _roots.keep(value_187())
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_186, value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _roots.keep(_Vector([value_182, value_195], 2))
                                        local_t2p_l4860_678ff4e498_196 = _roots.bind(_Cell(value_196))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_198 = _roots.keep(local_t2p_l4860_678ff4e498_196)
                                    value_199 = value_198
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell("buildSlot")
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(True)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_178, value_180, value_200, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
                                value_126 = value_203
                            value_204 = _Cell(value_126)
                            _stmt_stack[-1].append(value_204)
                            value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_92, value_204)
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l4849_a78f045438_89
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            with _roots.heap.scope_context:
                                try:
                                    value_210 = 0.0
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_210,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_212)
                                value_213 = value_212
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_209, value_214)
                            value_216 = value_215
                            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_216,))
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_218)
                            if value_219:
                                with _roots.heap.scope_context:
                                    try:
                                        value_221 = _Vector([], 0)
                                        local_t2p_l4861_52fdc0f8e6_221 = _roots.bind(_Cell(value_221))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_223 = _roots.keep(local_t2p_l4861_52fdc0f8e6_221)
                                    value_224 = value_223
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_225)
                                _stmt_stack[-1].append(value_226)
                                value_220 = value_226
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_227 = local_t2p_l4849_a78f045438_89
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _roots.keep(_Vector([value_230], 1))
                                        local_t2p_l4862_e63fd2945e_231 = _roots.bind(_Cell(value_231))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_233 = _roots.keep(local_t2p_l4862_e63fd2945e_231)
                                    value_234 = value_233
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_235)
                                _stmt_stack[-1].append(value_236)
                                value_220 = value_236
                            _roots.operands[0].append(value_220)
                            return value_220
                        except (_Return, _Thrown) as _stmt_error:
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
                value_237 = local_t2p_l4847_cc2a9b0733_16
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_239 = _Vector([], 0)
                                        local_t2p_l4863_d0a4e54939_239 = _roots.bind(_Cell(value_239))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_241 = _roots.keep(local_t2p_l4863_d0a4e54939_239)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        def value_243():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_244 = local_t2p_l4843_7c847da269_3.get()
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _Cell("records")
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_245, value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    local_t2p_l4864_0bfcdc99e0_247 = value_247
                                                    _roots.scopes[-1].append(local_t2p_l4864_0bfcdc99e0_247)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_249 = local_t2p_l4864_0bfcdc99e0_247
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = "entries"
                                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_251,))
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_250, value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    local_t2p_l4865_16bfa0e58b_254 = value_254
                                                    _roots.scopes[-1].append(local_t2p_l4865_16bfa0e58b_254)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_256 = local_t2p_l4864_0bfcdc99e0_247
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = local_t2p_l4865_16bfa0e58b_254
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_257, value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    local_t2p_l4866_f6f4008794_260 = value_260
                                                    _roots.scopes[-1].append(local_t2p_l4866_f6f4008794_260)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_262 = local_t2p_l4866_f6f4008794_260
                                                value_263 = _Cell(value_262)
                                                _stmt_stack[-1].append(value_263)
                                                value_264 = local_t2p_l4864_0bfcdc99e0_247
                                                value_265 = _Cell(value_264)
                                                _stmt_stack[-1].append(value_265)
                                                value_266 = local_t2p_l4865_16bfa0e58b_254
                                                value_267 = _Cell(value_266)
                                                _stmt_stack[-1].append(value_267)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_268 = _Vector([], 0)
                                                        local_t2p_l4867_a8234e1415_268 = _roots.bind(_Cell(value_268))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_270 = _roots.keep(local_t2p_l4867_a8234e1415_268)
                                                    value_271 = value_270
                                                value_272 = _Cell(value_271)
                                                _stmt_stack[-1].append(value_272)
                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_263, value_265, value_267, value_272)
                                                _stmt_stack[-1].append(value_273)
                                                value_274 = value_273
                                            return value_274
                                        value_275 = _roots.keep(value_243())
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_242, value_276)
                                    value_278 = _roots.keep(local_t2p_l4863_d0a4e54939_239)
                                    value_279 = value_278
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_280)
                                _stmt_stack[-1].append(value_281)
                                local_t2p_l4868_19e87d6904_281 = value_281
                                _roots.scopes[-1].append(local_t2p_l4868_19e87d6904_281)
                            _stmt_stack.append([])
                            try:
                                value_283 = local_t2p_l4868_19e87d6904_281
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = "filter"
                                value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_285,))
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_284, value_287)
                                _stmt_stack[-1].append(value_288)
                                local_t2p_l4869_6e136328de_288 = value_288
                                _roots.scopes[-1].append(local_t2p_l4869_6e136328de_288)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_290 = local_t2p_l4868_19e87d6904_281
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = local_t2p_l4869_6e136328de_288
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_291, value_293)
                                _stmt_stack[-1].append(value_294)
                                local_t2p_l4870_84406d2e43_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l4870_84406d2e43_294)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_296 = local_t2p_l4870_84406d2e43_294
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l4868_19e87d6904_281
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = local_t2p_l4869_6e136328de_288
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_302 = _Cell("")
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell("([,record])=>record.spec!==void 0&&record.parent===void 0")
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(False)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell(True)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = local_t2p_l4840_6ca013649a_0.get()
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    def value_309(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_resource_0_mjs_t2p_call_46377____7446539fb0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_310 = capture0.get()
                                            value_311 = _Cell(value_310)
                                            return value_309(value_311)
                                        return _Function(fn_resource_0_mjs_t2p_call_46377____7446539fb0, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_46377____7446539fb0), (state, capture0,))
                                    value_312 = _roots.keep(value_309(value_308))
                                    value_313 = _Cell(value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_302, value_303, value_304, value_305, value_306, value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(value_314)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = _roots.keep(_Vector([value_315], 1))
                                    local_t2p_l4871_f5fbb0fa9c_316 = _roots.bind(_Cell(value_316))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_318 = _roots.keep(local_t2p_l4871_f5fbb0fa9c_316)
                                value_319 = value_318
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_297, value_299, value_301, value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = value_321
                        local_t2p_l4872_d5c9bf09f1_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l4872_d5c9bf09f1_322)
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l4872_d5c9bf09f1_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "flatMap"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l4873_8423ebc60c_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l4873_8423ebc60c_329)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_331 = local_t2p_l4872_d5c9bf09f1_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l4873_8423ebc60c_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l4874_9c559fd729_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l4874_9c559fd729_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l4874_9c559fd729_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l4872_d5c9bf09f1_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l4873_8423ebc60c_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_343 = _Cell("")
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(1.0)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell("([name])=>{const node=buildSlot(name,new Set);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell(False)
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(True)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l4840_6ca013649a_0.get()
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l4845_2f76b3e0b9_8
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            def value_352(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_46444____899ef085e1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_353 = capture0.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture1.get()
                                    value_356 = _Cell(value_355)
                                    return value_352(value_354, value_356)
                                return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_46444____899ef085e1, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_46444____899ef085e1), (state, capture0, capture1,))
                            value_357 = _roots.keep(value_352(value_349, value_351))
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_343, value_344, value_345, value_346, value_347, value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = _roots.keep(_Vector([value_360], 1))
                            local_t2p_l4875_e2b7bce7f6_361 = _roots.bind(_Cell(value_361))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_363 = _roots.keep(local_t2p_l4875_e2b7bce7f6_361)
                        value_364 = value_363
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_338, value_340, value_342, value_365)
                    _stmt_stack[-1].append(value_366)
                    value_367 = value_366
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_238, value_368)
            _stmt_stack.append([])
            try:
                value_370 = local_t2p_l4848_7e4efc549c_20
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_372 = _Vector([], 0)
                                local_t2p_l4876_0a4aa37e51_372 = _roots.bind(_Cell(value_372))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_374 = _roots.keep(local_t2p_l4876_0a4aa37e51_372)
                                value_375 = _Cell(value_374)
                                _stmt_stack[-1].append(value_375)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_376 = local_t2p_l4843_7c847da269_3.get()
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _Cell(value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = _Cell("factories")
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_377, value_378)
                                        _stmt_stack[-1].append(value_379)
                                        local_t2p_l4877_a223293d71_379 = value_379
                                        _roots.scopes[-1].append(local_t2p_l4877_a223293d71_379)
                                    with _roots.heap.statement_context:
                                        value_381 = local_t2p_l4877_a223293d71_379
                                        value_382 = _Cell(value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = "keys"
                                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_383,))
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_382, value_385)
                                        _stmt_stack[-1].append(value_386)
                                        local_t2p_l4878_053f4a50ce_386 = value_386
                                        _roots.scopes[-1].append(local_t2p_l4878_053f4a50ce_386)
                                    with _roots.heap.statement_context:
                                        value_388 = local_t2p_l4877_a223293d71_379
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = local_t2p_l4878_053f4a50ce_386
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_389, value_391)
                                        _stmt_stack[-1].append(value_392)
                                        local_t2p_l4879_23018b4869_392 = value_392
                                        _roots.scopes[-1].append(local_t2p_l4879_23018b4869_392)
                                    value_394 = local_t2p_l4879_23018b4869_392
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = local_t2p_l4877_a223293d71_379
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = local_t2p_l4878_053f4a50ce_386
                                    value_399 = _Cell(value_398)
                                    _stmt_stack[-1].append(value_399)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_400 = _Vector([], 0)
                                            local_t2p_l4880_d467fd5f5f_400 = _roots.bind(_Cell(value_400))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_402 = _roots.keep(local_t2p_l4880_d467fd5f5f_400)
                                        value_403 = value_402
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_395, value_397, value_399, value_404)
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = value_405
                                value_407 = _Cell(value_406)
                                _stmt_stack[-1].append(value_407)
                                value_408 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_375, value_407)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_409 = _roots.keep(local_t2p_l4876_0a4aa37e51_372)
                            value_410 = value_409
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_411)
                        _stmt_stack[-1].append(value_412)
                        local_t2p_l4881_d323ad1819_412 = value_412
                        _roots.scopes[-1].append(local_t2p_l4881_d323ad1819_412)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_414 = local_t2p_l4881_d323ad1819_412
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = "flatMap"
                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_416,))
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_415, value_418)
                        _stmt_stack[-1].append(value_419)
                        local_t2p_l4882_e9863786b3_419 = value_419
                        _roots.scopes[-1].append(local_t2p_l4882_e9863786b3_419)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_421 = local_t2p_l4881_d323ad1819_412
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = local_t2p_l4882_e9863786b3_419
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_422, value_424)
                        _stmt_stack[-1].append(value_425)
                        local_t2p_l4883_0c3862572f_425 = value_425
                        _roots.scopes[-1].append(local_t2p_l4883_0c3862572f_425)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_427 = local_t2p_l4883_0c3862572f_425
                    value_428 = _Cell(value_427)
                    _stmt_stack[-1].append(value_428)
                    value_429 = local_t2p_l4881_d323ad1819_412
                    value_430 = _Cell(value_429)
                    _stmt_stack[-1].append(value_430)
                    value_431 = local_t2p_l4882_e9863786b3_419
                    value_432 = _Cell(value_431)
                    _stmt_stack[-1].append(value_432)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_433 = _Cell("")
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell(1.0)
                            _stmt_stack[-1].append(value_434)
                            value_435 = _Cell("name=>{const node=buildFactory(name);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_435)
                            value_436 = _Cell(False)
                            _stmt_stack[-1].append(value_436)
                            value_437 = _Cell(True)
                            _stmt_stack[-1].append(value_437)
                            value_438 = local_t2p_l4840_6ca013649a_0.get()
                            _stmt_stack[-1].append(value_438)
                            value_439 = _Cell(value_438)
                            _stmt_stack[-1].append(value_439)
                            value_440 = local_t2p_l4846_2eb75fbac4_12
                            value_441 = _Cell(value_440)
                            _stmt_stack[-1].append(value_441)
                            def value_442(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_a75de213592d.fn_resource_0_mjs_t2p_call_46574____4ca6934057(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_443 = capture0.get()
                                    value_444 = _Cell(value_443)
                                    value_445 = capture1.get()
                                    value_446 = _Cell(value_445)
                                    return value_442(value_444, value_446)
                                return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_46574____4ca6934057, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_46574____4ca6934057), (state, capture0, capture1,))
                            value_447 = _roots.keep(value_442(value_439, value_441))
                            value_448 = _Cell(value_447)
                            _stmt_stack[-1].append(value_448)
                            value_449 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_433, value_434, value_435, value_436, value_437, value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = _Cell(value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = _roots.keep(_Vector([value_450], 1))
                            local_t2p_l4884_27153daa53_451 = _roots.bind(_Cell(value_451))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_453 = _roots.keep(local_t2p_l4884_27153daa53_451)
                        value_454 = value_453
                    value_455 = _Cell(value_454)
                    _stmt_stack[-1].append(value_455)
                    value_456 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_428, value_430, value_432, value_455)
                    _stmt_stack[-1].append(value_456)
                    value_457 = value_456
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_371, value_458)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_460 = _Vector([], 0)
                        local_t2p_l4885_8d01d64fce_460 = _roots.bind(_Cell(value_460))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_462 = _roots.keep(local_t2p_l4885_8d01d64fce_460)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = local_t2p_l4847_cc2a9b0733_16
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_463, value_467)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_469 = _roots.keep(local_t2p_l4885_8d01d64fce_460)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = local_t2p_l4848_7e4efc549c_20
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSpreadInto_282135____254f1dd58a(state, value_470, value_474)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_476 = _roots.keep(local_t2p_l4885_8d01d64fce_460)
                    value_477 = value_476
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_478)
                _stmt_stack[-1].append(value_479)
                _roots.operands[0].append(value_479)
                return value_479
            except (_Return, _Thrown) as _stmt_error:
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
                value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_480)
                return value_480
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_54264____4db08ef93b = False
def fn_resource_0_mjs_t2p_call_54264____4db08ef93b(state, local_t2p_l5485_d21fd49b2b_0, local_t2p_l5486_d08d7f9559_1, local_t2p_l5487_8eeab87591_2, local_t2p_l5488_746228d046_3, local_t2p_l5489_08d26029ab_4):
    "Generated function: fn_resource_0_mjs_t2p_call_54264____4db08ef93b"
    global _linked_fn_resource_0_mjs_t2p_call_54264____4db08ef93b, unit_4c2ce7d21b60
    if not _linked_fn_resource_0_mjs_t2p_call_54264____4db08ef93b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        _linked_fn_resource_0_mjs_t2p_call_54264____4db08ef93b = True
    with state._heap.frame(state, (local_t2p_l5485_d21fd49b2b_0, local_t2p_l5486_d08d7f9559_1, local_t2p_l5487_8eeab87591_2, local_t2p_l5488_746228d046_3, local_t2p_l5489_08d26029ab_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5485_d21fd49b2b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5489_08d26029ab_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5486_d08d7f9559_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5487_8eeab87591_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_54264____9357de65ea(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_54514____cea96ca34f = False
def fn_resource_0_mjs_t2p_fn_54514____cea96ca34f(state, local_t2p_l5521_f003551321_0, local_t2p_l5522_8b5260a9b1_1, local_t2p_l5523_7ffd1ae5c8_2, local_t2p_l5524_6b9314f564_3, local_t2p_l5525_e1cb397dc2_4, local_t2p_l5526_be9e24571e_5, local_t2p_l5527_17d7acec87_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_54514____cea96ca34f"
    global _linked_fn_resource_0_mjs_t2p_fn_54514____cea96ca34f, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_54514____cea96ca34f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_54514____cea96ca34f = True
    with state._heap.frame(state, (local_t2p_l5521_f003551321_0, local_t2p_l5522_8b5260a9b1_1, local_t2p_l5523_7ffd1ae5c8_2, local_t2p_l5524_6b9314f564_3, local_t2p_l5525_e1cb397dc2_4, local_t2p_l5526_be9e24571e_5, local_t2p_l5527_17d7acec87_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("host")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5528_834cc16ee2_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5528_834cc16ee2_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l5528_834cc16ee2_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = 0.0
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_14,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l5521_f003551321_0.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("useContext")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l5523_7ffd1ae5c8_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l5529_6ff2d847e2_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l5529_6ff2d847e2_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_23, value_25, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l5528_834cc16ee2_10
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_43, value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l5522_8b5260a9b1_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = "slot machinery rendered outside the installed renderer tree"
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_55,))
                                value_57 = _Cell(value_56)
                                value_58 = _Vector([value_57], 1)
                                local_t2p_l5530_e17dcdfec4_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l5530_e17dcdfec4_58)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_54, value_62)
                        _stmt_stack[-1].append(value_63)
                        raise _Thrown("_exception_1aae260824799b", value_63, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l5528_834cc16ee2_10
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                raise _Return(value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_67)
                raise _Return(value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_55784____b058401468 = False
def fn_resource_0_mjs_t2p_call_55784____b058401468(state, local_t2p_l5662_3aa52737a0_0, local_t2p_l5663_7f71aa1748_1, local_t2p_l5664_2cfa0b4e25_2, local_t2p_l5665_e62cb91f52_3):
    "Generated function: fn_resource_0_mjs_t2p_call_55784____b058401468"
    global _linked_fn_resource_0_mjs_t2p_call_55784____b058401468, unit_a75de213592d, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_55784____b058401468:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_55784____b058401468 = True
    with state._heap.frame(state, (local_t2p_l5662_3aa52737a0_0, local_t2p_l5663_7f71aa1748_1, local_t2p_l5664_2cfa0b4e25_2, local_t2p_l5665_e62cb91f52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5665_e62cb91f52_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5662_3aa52737a0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5663_7f71aa1748_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5664_2cfa0b4e25_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5665_e62cb91f52_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5665_e62cb91f52_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5665_e62cb91f52_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5665_e62cb91f52_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(3.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_55784____47b1cb2093(state, value_6, value_8, value_10, value_12, value_17, value_22, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_63565____166eecde5b = False
def fn_resource_0_mjs_t2p_fn_63565____166eecde5b(state, local_t2p_l6345_1fb5c5f12a_0, local_t2p_l6346_cb5b2a0dd3_1, local_t2p_l6347_4f66be51b9_2, local_t2p_l6348_9047630dcd_3, local_t2p_l6349_bafd3b11ac_4, local_t2p_l6350_081eef937c_5, local_t2p_l6351_9c4d87e5f5_6, local_t2p_l6352_f1cb6c3c98_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_63565____166eecde5b"
    global _linked_fn_resource_0_mjs_t2p_fn_63565____166eecde5b, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_63565____166eecde5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_63565____166eecde5b = True
    with state._heap.frame(state, (local_t2p_l6345_1fb5c5f12a_0, local_t2p_l6346_cb5b2a0dd3_1, local_t2p_l6347_4f66be51b9_2, local_t2p_l6348_9047630dcd_3, local_t2p_l6349_bafd3b11ac_4, local_t2p_l6350_081eef937c_5, local_t2p_l6351_9c4d87e5f5_6, local_t2p_l6352_f1cb6c3c98_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("props")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l6353_2c7a30c4df_11 = value_11
                _roots.scopes[-1].append(local_t2p_l6353_2c7a30c4df_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l6353_2c7a30c4df_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l6345_1fb5c5f12a_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l6354_5303005c85_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l6354_5303005c85_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l6354_5303005c85_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "get"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l6355_2ddcd50305_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l6355_2ddcd50305_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l6354_5303005c85_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l6355_2ddcd50305_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l6356_7dbf6131b7_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l6356_7dbf6131b7_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l6356_7dbf6131b7_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l6354_5303005c85_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l6355_2ddcd50305_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        try:
                            value_38 = local_t2p_l6351_9c4d87e5f5_6.get()
                            value_39 = _Cell(value_38)
                            value_40 = _Vector([value_39], 1)
                            local_t2p_l6357_9fed5f5097_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l6357_9fed5f5097_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_33, value_35, value_37, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l6353_2c7a30c4df_11
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_52)
                value_54 = not (value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_55,))
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_57)
                if value_58:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l6346_cb5b2a0dd3_1.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_65 = local_t2p_l6351_9c4d87e5f5_6.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            def value_67():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_68 = 0.0
                                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_68,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = value_70
                                                return value_71
                                            value_72 = _roots.keep(value_67())
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = local_t2p_l6352_f1cb6c3c98_7.get()
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _roots.keep(_Vector([value_66, value_73, value_75], 3))
                                            local_t2p_l6358_aa16159158_76 = _roots.bind(_Cell(value_76))
                                        value_78 = _roots.keep(local_t2p_l6358_aa16159158_76)
                                        value_79 = value_78
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("runInject")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(True)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_62, value_64, value_80, value_81, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    local_t2p_l6359_4199fbbcae_83 = value_83
                                    _roots.scopes[-1].append(local_t2p_l6359_4199fbbcae_83)
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l6353_2c7a30c4df_11
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l6359_4199fbbcae_83
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_86, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l6359_4199fbbcae_83
                                value_91 = value_90
                            value_92 = _roots.keep(value_91)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_93 = local_t2p_l6345_1fb5c5f12a_0.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l6360_4da2700e68_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l6360_4da2700e68_95)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_97 = local_t2p_l6360_4da2700e68_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = "set"
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_99,))
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_98, value_101)
                                _stmt_stack[-1].append(value_102)
                                local_t2p_l6361_b4ef647868_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l6361_b4ef647868_102)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_104 = local_t2p_l6360_4da2700e68_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l6361_b4ef647868_102
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_105, value_107)
                                _stmt_stack[-1].append(value_108)
                                local_t2p_l6362_b382f491e1_108 = value_108
                                _roots.scopes[-1].append(local_t2p_l6362_b382f491e1_108)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = local_t2p_l6362_b382f491e1_108
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l6360_4da2700e68_95
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l6361_b4ef647868_102
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l6351_9c4d87e5f5_6.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l6353_2c7a30c4df_11
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _roots.keep(_Vector([value_117, value_121], 2))
                                    local_t2p_l6363_e0bed81098_122 = _roots.bind(_Cell(value_122))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_124 = _roots.keep(local_t2p_l6363_e0bed81098_122)
                                value_125 = value_124
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_111, value_113, value_115, value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = value_127
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l6353_2c7a30c4df_11
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                _stmt_stack[-1].append(value_131)
                _roots.operands[0].append(value_131)
                return value_131
            except (_Return, _Thrown) as _stmt_error:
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
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_132)
                return value_132
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_64395____e42be06af3 = False
def fn_resource_0_mjs_t2p_call_64395____e42be06af3(state, local_t2p_l6496_9dad4dc7c3_0, local_t2p_l6497_fbc2cbeba4_1, local_t2p_l6498_5288e50974_2, local_t2p_l6499_a1772f2ae1_3, local_t2p_l6500_4da4dcbf62_4):
    "Generated function: fn_resource_0_mjs_t2p_call_64395____e42be06af3"
    global _linked_fn_resource_0_mjs_t2p_call_64395____e42be06af3, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_64395____e42be06af3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_64395____e42be06af3 = True
    with state._heap.frame(state, (local_t2p_l6496_9dad4dc7c3_0, local_t2p_l6497_fbc2cbeba4_1, local_t2p_l6498_5288e50974_2, local_t2p_l6499_a1772f2ae1_3, local_t2p_l6500_4da4dcbf62_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6496_9dad4dc7c3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6500_4da4dcbf62_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6497_fbc2cbeba4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6498_5288e50974_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6499_a1772f2ae1_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6500_4da4dcbf62_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6500_4da4dcbf62_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_64395____e727bfd54b(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_69317____386b401ea1 = False
def fn_resource_0_mjs_t2p_call_69317____386b401ea1(state, local_t2p_l6828_596c9e205f_0, local_t2p_l6829_005a089469_1, local_t2p_l6830_211b71c97b_2, local_t2p_l6831_ce62b7d49a_3, local_t2p_l6832_5570d807cd_4, local_t2p_l6833_e4e0868792_5, local_t2p_l6834_27c2f6f4a2_6, local_t2p_l6835_b282450e60_7, local_t2p_l6836_b59aacb286_8, local_t2p_l6837_2e3117e447_9):
    "Generated function: fn_resource_0_mjs_t2p_call_69317____386b401ea1"
    global _linked_fn_resource_0_mjs_t2p_call_69317____386b401ea1, unit_4c2ce7d21b60, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_69317____386b401ea1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_69317____386b401ea1 = True
    with state._heap.frame(state, (local_t2p_l6828_596c9e205f_0, local_t2p_l6829_005a089469_1, local_t2p_l6830_211b71c97b_2, local_t2p_l6831_ce62b7d49a_3, local_t2p_l6832_5570d807cd_4, local_t2p_l6833_e4e0868792_5, local_t2p_l6834_27c2f6f4a2_6, local_t2p_l6835_b282450e60_7, local_t2p_l6836_b59aacb286_8, local_t2p_l6837_2e3117e447_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6828_596c9e205f_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6829_005a089469_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6830_211b71c97b_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6831_ce62b7d49a_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6832_5570d807cd_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6833_e4e0868792_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6837_2e3117e447_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6834_27c2f6f4a2_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6835_b282450e60_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6836_b59aacb286_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6837_2e3117e447_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_69317____b0dc46f46e(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_69023____3c025fb370 = False
def fn_resource_0_mjs_t2p_call_69023____3c025fb370(state, local_t2p_l6865_fae74069cf_0, local_t2p_l6866_a640483569_1, local_t2p_l6867_b71aa2c55e_2, local_t2p_l6868_bd134ac26d_3, local_t2p_l6869_9fa1138ca1_4, local_t2p_l6870_a6bfa773f8_5, local_t2p_l6871_30e6b50404_6, local_t2p_l6872_ef08b3e76a_7, local_t2p_l6873_faea520b1a_8, local_t2p_l6874_093cd58b12_9):
    "Generated function: fn_resource_0_mjs_t2p_call_69023____3c025fb370"
    global _linked_fn_resource_0_mjs_t2p_call_69023____3c025fb370, unit_2d3b924127bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_69023____3c025fb370:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_69023____3c025fb370 = True
    with state._heap.frame(state, (local_t2p_l6865_fae74069cf_0, local_t2p_l6866_a640483569_1, local_t2p_l6867_b71aa2c55e_2, local_t2p_l6868_bd134ac26d_3, local_t2p_l6869_9fa1138ca1_4, local_t2p_l6870_a6bfa773f8_5, local_t2p_l6871_30e6b50404_6, local_t2p_l6872_ef08b3e76a_7, local_t2p_l6873_faea520b1a_8, local_t2p_l6874_093cd58b12_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6865_fae74069cf_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6866_a640483569_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6867_b71aa2c55e_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6868_bd134ac26d_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6869_9fa1138ca1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6870_a6bfa773f8_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6874_093cd58b12_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6871_30e6b50404_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6872_ef08b3e76a_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6873_faea520b1a_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6874_093cd58b12_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_69023____4200a2fa7e(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_70713____32b80bd152 = False
def fn_resource_0_mjs_t2p_call_70713____32b80bd152(state, local_t2p_l6887_730c0214f9_0, local_t2p_l6888_b91ea132c7_1, local_t2p_l6889_9ec9d5742e_2, local_t2p_l6890_5a083e9aba_3):
    "Generated function: fn_resource_0_mjs_t2p_call_70713____32b80bd152"
    global _linked_fn_resource_0_mjs_t2p_call_70713____32b80bd152, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_70713____32b80bd152:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_70713____32b80bd152 = True
    with state._heap.frame(state, (local_t2p_l6887_730c0214f9_0, local_t2p_l6888_b91ea132c7_1, local_t2p_l6889_9ec9d5742e_2, local_t2p_l6890_5a083e9aba_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6890_5a083e9aba_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6887_730c0214f9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6888_b91ea132c7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6890_5a083e9aba_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_70713____b48c43c068(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_fn_69810____de71880736 = False
def fn_resource_0_mjs_t2p_fn_69810____de71880736(state, local_t2p_l6891_45b0384eab_0, local_t2p_l6892_c1c3b51dd3_1, local_t2p_l6893_048f582952_2, local_t2p_l6894_4f0f8886ca_3, local_t2p_l6895_91b54014d8_4, local_t2p_l6896_c3e074250c_5, local_t2p_l6897_964c012035_6, local_t2p_l6898_002b5ede22_7, local_t2p_l6899_08711dff7e_8, local_t2p_l6900_9194a25e76_9, local_t2p_l6901_278405ffde_10, local_t2p_l6902_fc1e4aef99_11, local_t2p_l6903_a0eb429ec4_12, local_t2p_l6904_9253c1ead3_13, local_t2p_l6905_330868561d_14, local_t2p_l6906_e9f491a4d0_15, local_t2p_l6907_4279a7ff70_16):
    "Generated function: fn_resource_0_mjs_t2p_fn_69810____de71880736"
    global _linked_fn_resource_0_mjs_t2p_fn_69810____de71880736, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_69810____de71880736:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_69810____de71880736 = True
    with state._heap.frame(state, (local_t2p_l6891_45b0384eab_0, local_t2p_l6892_c1c3b51dd3_1, local_t2p_l6893_048f582952_2, local_t2p_l6894_4f0f8886ca_3, local_t2p_l6895_91b54014d8_4, local_t2p_l6896_c3e074250c_5, local_t2p_l6897_964c012035_6, local_t2p_l6898_002b5ede22_7, local_t2p_l6899_08711dff7e_8, local_t2p_l6900_9194a25e76_9, local_t2p_l6901_278405ffde_10, local_t2p_l6902_fc1e4aef99_11, local_t2p_l6903_a0eb429ec4_12, local_t2p_l6904_9253c1ead3_13, local_t2p_l6905_330868561d_14, local_t2p_l6906_e9f491a4d0_15, local_t2p_l6907_4279a7ff70_16,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_18 = _Cell("standard")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l6908_2d2cec6172_20 = value_20
                _roots.scopes[-1].append(local_t2p_l6908_2d2cec6172_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = _Cell("kit")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l6909_2826a54cad_24 = value_24
                _roots.scopes[-1].append(local_t2p_l6909_2826a54cad_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = _Cell("scopedStoreBinding")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l6910_c67520a1b4_28 = value_28
                _roots.scopes[-1].append(local_t2p_l6910_c67520a1b4_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = _Cell("store")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l6911_34a31fb16b_32 = value_32
                _roots.scopes[-1].append(local_t2p_l6911_34a31fb16b_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l6908_2d2cec6172_20
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l6897_964c012035_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    try:
                        value_42 = local_t2p_l6905_330868561d_14.get()
                        value_43 = _Cell(value_42)
                        value_44 = local_t2p_l6906_e9f491a4d0_15.get()
                        value_45 = _Cell(value_44)
                        value_46 = local_t2p_l6907_4279a7ff70_16.get()
                        value_47 = _Cell(value_46)
                        value_48 = _Vector([value_43, value_45, value_47], 3)
                        local_t2p_l6912_2f12276bd6_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l6912_2f12276bd6_48)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("standardProps")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_39, value_41, value_52, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l6909_2826a54cad_24
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l6913_c6b5bac291_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l6913_c6b5bac291_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l6913_c6b5bac291_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l6908_2d2cec6172_20
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCopyDataProperties_3801_59c5324736(state, value_63, value_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l6913_c6b5bac291_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("renderFactorySlot")
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l6893_048f582952_2.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        with _roots.heap.scope_context:
                            try:
                                value_78 = local_t2p_l6904_9253c1ead3_13.get()
                                value_79 = _Cell(value_78)
                                value_80 = _Vector([value_79], 1)
                                local_t2p_l6914_eebb279e0e_80 = _roots.bind(_Cell(value_80))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l6914_eebb279e0e_80)
                            value_83 = value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("boundRenderFactorySlot")
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(True)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_75, value_77, value_84, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_70, value_71, value_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l6913_c6b5bac291_60
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l6904_9253c1ead3_13.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("locale")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                with _roots.heap.scope_context:
                    try:
                        value_99 = 0.0
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_99,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_101)
                    value_102 = value_101
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_98, value_103)
                value_105 = not (value_104)
                value_106 = value_105
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_106,))
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_108)
                if value_109:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = _Cell("face")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(False)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                            _stmt_stack[-1].append(value_112)
                            local_t2p_l6915_ce7424d069_112 = _roots.bind(_Cell(value_112))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_114 = local_t2p_l6915_ce7424d069_112.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l6903_a0eb429ec4_12.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("locale")
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_117, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_120)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_122 = local_t2p_l6915_ce7424d069_112.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            with _roots.heap.scope_context:
                                try:
                                    value_126 = 0.0
                                    value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_126,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_128)
                                value_129 = value_128
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_125, value_130)
                            value_132 = value_131
                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_132,))
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_134)
                            if value_135:
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l6891_45b0384eab_0.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_140 = local_t2p_l6904_9253c1ead3_13.get()
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell("locale")
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_141, value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_135159____e704ec50b0(state, value_144)
                                            value_146 = value_145 + "' but no locale face is installed (locale plugin missing from the composition?)"
                                            value_147 = "entry declares locale namespace '" + value_146
                                            value_148 = value_147
                                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_148,))
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = _roots.keep(_Vector([value_150], 1))
                                            local_t2p_l6916_0cbfc424d4_151 = _roots.bind(_Cell(value_151))
                                        value_153 = _roots.keep(local_t2p_l6916_0cbfc424d4_151)
                                        value_154 = value_153
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_139, value_155)
                                    _stmt_stack[-1].append(value_156)
                                    raise _Thrown("_exception_1aae260824799b", value_156, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_157 = local_t2p_l6909_2826a54cad_24
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    local_t2p_l6917_35afb9b769_159 = value_159
                                    _roots.scopes[-1].append(local_t2p_l6917_35afb9b769_159)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_161 = "t"
                                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_161,))
                                    local_t2p_l6918_6251e6737b_162 = value_162
                                    _roots.scopes[-1].append(local_t2p_l6918_6251e6737b_162)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_164 = local_t2p_l6896_c3e074250c_5.get()
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        def value_170():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_171 = local_t2p_l6915_ce7424d069_112.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = local_t2p_l6904_9253c1ead3_13.get()
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = _Cell("locale")
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_176, value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _roots.keep(_Vector([value_174, value_179], 2))
                                                    local_t2p_l6919_064c98b6c6_180 = _roots.bind(_Cell(value_180))
                                                value_182 = _roots.keep(local_t2p_l6919_064c98b6c6_180)
                                                value_183 = value_182
                                            return value_183
                                        value_184 = _roots.keep(value_170())
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell("localeSeat")
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _Cell(True)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_167, value_169, value_185, value_186, value_187)
                                        _stmt_stack[-1].append(value_188)
                                        local_t2p_l6920_35c8da5f1c_188 = value_188
                                        _roots.scopes[-1].append(local_t2p_l6920_35c8da5f1c_188)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_190 = local_t2p_l6917_35afb9b769_159
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = local_t2p_l6918_6251e6737b_162
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = local_t2p_l6920_35c8da5f1c_188
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _Cell(True)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_191, value_193, value_195, value_196)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_198 = local_t2p_l6920_35c8da5f1c_188
                                    value_199 = value_198
                                value_200 = _roots.keep(value_199)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_201 = local_t2p_l6910_c67520a1b4_28
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                with _roots.heap.scope_context:
                    try:
                        value_203 = local_t2p_l6907_4279a7ff70_16.get()
                        local_t2p_l6921_ff9dd064a7_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l6921_ff9dd064a7_203)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_205 = local_t2p_l6921_ff9dd064a7_203
                    value_206 = value_205.tag
                    value_207 = value_206 == 0
                    value_208 = value_207
                    if not value_207:
                        value_209 = local_t2p_l6921_ff9dd064a7_203
                        value_210 = value_209.tag
                        value_211 = value_210 == 1
                        value_208 = value_211
                    if value_208:
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_213)
                        value_212 = value_213
                    else:
                        value_214 = local_t2p_l6921_ff9dd064a7_203
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("key")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_215, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_212 = value_217
                    value_218 = _roots.keep(value_212)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                with _roots.heap.scope_context:
                    try:
                        value_220 = 0.0
                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_220,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_222)
                    value_223 = value_222
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_219, value_224)
                value_226 = value_225
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_226,))
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_228)
                if value_229:
                    with _roots.heap.scope_context:
                        try:
                            value_231 = 0.0
                            value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_231,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_233)
                        value_234 = value_233
                    value_230 = value_234
                else:
                    value_235 = local_t2p_l6907_4279a7ff70_16.get()
                    _stmt_stack[-1].append(value_235)
                    value_230 = value_235
                value_236 = _Cell(value_230)
                _stmt_stack[-1].append(value_236)
                value_237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_236)
            except (_Return, _Thrown) as _stmt_error:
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
                value_238 = local_t2p_l6911_34a31fb16b_32
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                with _roots.heap.scope_context:
                    try:
                        value_240 = local_t2p_l6903_a0eb429ec4_12.get()
                        local_t2p_l6922_eb9843ff16_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l6922_eb9843ff16_240)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l6922_eb9843ff16_240
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = "storeOf"
                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_244,))
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_243, value_246)
                        _stmt_stack[-1].append(value_247)
                        local_t2p_l6923_7b93615e67_247 = value_247
                        _roots.scopes[-1].append(local_t2p_l6923_7b93615e67_247)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_249 = local_t2p_l6922_eb9843ff16_240
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = local_t2p_l6923_7b93615e67_247
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_250, value_252)
                        _stmt_stack[-1].append(value_253)
                        local_t2p_l6924_6c98e25b59_253 = value_253
                        _roots.scopes[-1].append(local_t2p_l6924_6c98e25b59_253)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_255 = local_t2p_l6924_6c98e25b59_253
                    value_256 = _Cell(value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = local_t2p_l6922_eb9843ff16_240
                    value_258 = _Cell(value_257)
                    _stmt_stack[-1].append(value_258)
                    value_259 = local_t2p_l6923_7b93615e67_247
                    value_260 = _Cell(value_259)
                    _stmt_stack[-1].append(value_260)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_261 = local_t2p_l6904_9253c1ead3_13.get()
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = local_t2p_l6910_c67520a1b4_28
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _roots.keep(_Vector([value_262, value_266], 2))
                            local_t2p_l6925_b9520478e4_267 = _roots.bind(_Cell(value_267))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_269 = _roots.keep(local_t2p_l6925_b9520478e4_267)
                        value_270 = value_269
                    value_271 = _Cell(value_270)
                    _stmt_stack[-1].append(value_271)
                    value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_256, value_258, value_260, value_271)
                    _stmt_stack[-1].append(value_272)
                    value_273 = value_272
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_239, value_274)
            except (_Return, _Thrown) as _stmt_error:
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
                value_276 = local_t2p_l6911_34a31fb16b_32
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                with _roots.heap.scope_context:
                    try:
                        value_280 = 0.0
                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_280,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_282)
                    value_283 = value_282
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_279, value_284)
                value_286 = not (value_285)
                value_287 = value_286
                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_287,))
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_289)
                if value_290:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_291 = local_t2p_l6909_2826a54cad_24
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_292)
                                _stmt_stack[-1].append(value_293)
                                local_t2p_l6926_0bcec5f1d3_293 = value_293
                                _roots.scopes[-1].append(local_t2p_l6926_0bcec5f1d3_293)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_295 = "useStore"
                                value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_295,))
                                local_t2p_l6927_d55b06c766_296 = value_296
                                _roots.scopes[-1].append(local_t2p_l6927_d55b06c766_296)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_298 = local_t2p_l6892_c1c3b51dd3_1.get()
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_304 = local_t2p_l6911_34a31fb16b_32
                                            value_305 = _Cell(value_304)
                                            _stmt_stack[-1].append(value_305)
                                            value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = _Cell(value_306)
                                            _stmt_stack[-1].append(value_307)
                                            value_308 = _roots.keep(_Vector([value_307], 1))
                                            local_t2p_l6928_002e5f64a5_308 = _roots.bind(_Cell(value_308))
                                        value_310 = _roots.keep(local_t2p_l6928_002e5f64a5_308)
                                        value_311 = value_310
                                    value_312 = _Cell(value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell("observableHook")
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = _Cell(True)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_301, value_303, value_312, value_313, value_314)
                                    _stmt_stack[-1].append(value_315)
                                    local_t2p_l6929_916985469d_315 = value_315
                                    _roots.scopes[-1].append(local_t2p_l6929_916985469d_315)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_317 = local_t2p_l6926_0bcec5f1d3_293
                                    value_318 = _Cell(value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = local_t2p_l6927_d55b06c766_296
                                    value_320 = _Cell(value_319)
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = local_t2p_l6929_916985469d_315
                                    value_322 = _Cell(value_321)
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _Cell(True)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_318, value_320, value_322, value_323)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_325 = local_t2p_l6929_916985469d_315
                                value_326 = value_325
                            value_327 = _roots.keep(value_326)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_328 = local_t2p_l6909_2826a54cad_24
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329)
                                _stmt_stack[-1].append(value_330)
                                local_t2p_l6930_94eb40f00e_330 = value_330
                                _roots.scopes[-1].append(local_t2p_l6930_94eb40f00e_330)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_332 = "actions"
                                value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_332,))
                                local_t2p_l6931_0e41ee909d_333 = value_333
                                _roots.scopes[-1].append(local_t2p_l6931_0e41ee909d_333)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_335 = local_t2p_l6911_34a31fb16b_32
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell("actions")
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_338, value_339)
                                    _stmt_stack[-1].append(value_340)
                                    local_t2p_l6932_f92e1c0101_340 = value_340
                                    _roots.scopes[-1].append(local_t2p_l6932_f92e1c0101_340)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_342 = local_t2p_l6930_94eb40f00e_330
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l6931_0e41ee909d_333
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = local_t2p_l6932_f92e1c0101_340
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = _Cell(True)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_343, value_345, value_347, value_348)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_350 = local_t2p_l6932_f92e1c0101_340
                                value_351 = value_350
                            value_352 = _roots.keep(value_351)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_353 = local_t2p_l6904_9253c1ead3_13.get()
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell("children")
                _stmt_stack[-1].append(value_355)
                value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_354, value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                with _roots.heap.scope_context:
                    try:
                        value_358 = 0.0
                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_358,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_360)
                    value_361 = value_360
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_357, value_362)
                value_364 = not (value_363)
                value_365 = value_364
                value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_365,))
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_367)
                if value_368:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_369 = local_t2p_l6909_2826a54cad_24
                                value_370 = _Cell(value_369)
                                _stmt_stack[-1].append(value_370)
                                value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                _stmt_stack[-1].append(value_371)
                                local_t2p_l6933_342398d4c0_371 = value_371
                                _roots.scopes[-1].append(local_t2p_l6933_342398d4c0_371)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_373 = "renderSlot"
                                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_373,))
                                local_t2p_l6934_8b77bc8877_374 = value_374
                                _roots.scopes[-1].append(local_t2p_l6934_8b77bc8877_374)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_376 = local_t2p_l6894_4f0f8886ca_3.get()
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = _Cell(value_380)
                                    _stmt_stack[-1].append(value_381)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_382 = local_t2p_l6903_a0eb429ec4_12.get()
                                            value_383 = _Cell(value_382)
                                            value_384 = local_t2p_l6904_9253c1ead3_13.get()
                                            value_385 = _Cell(value_384)
                                            value_386 = _Vector([value_383, value_385], 2)
                                            local_t2p_l6935_88d952c5c5_386 = _roots.bind(_Cell(value_386))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_388 = _roots.keep(local_t2p_l6935_88d952c5c5_386)
                                        value_389 = value_388
                                    value_390 = _Cell(value_389)
                                    _stmt_stack[-1].append(value_390)
                                    value_391 = _Cell("boundRenderSlot")
                                    _stmt_stack[-1].append(value_391)
                                    value_392 = _Cell(True)
                                    _stmt_stack[-1].append(value_392)
                                    value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_379, value_381, value_390, value_391, value_392)
                                    _stmt_stack[-1].append(value_393)
                                    local_t2p_l6936_46ca3a9036_393 = value_393
                                    _roots.scopes[-1].append(local_t2p_l6936_46ca3a9036_393)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_395 = local_t2p_l6933_342398d4c0_371
                                    value_396 = _Cell(value_395)
                                    _stmt_stack[-1].append(value_396)
                                    value_397 = local_t2p_l6934_8b77bc8877_374
                                    value_398 = _Cell(value_397)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = local_t2p_l6936_46ca3a9036_393
                                    value_400 = _Cell(value_399)
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = _Cell(True)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_396, value_398, value_400, value_401)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_403 = local_t2p_l6936_46ca3a9036_393
                                value_404 = value_403
                            value_405 = _roots.keep(value_404)
                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_406 = _Cell("Object")
                                        _stmt_stack[-1].append(value_406)
                                        value_407 = _Cell(True)
                                        _stmt_stack[-1].append(value_407)
                                        value_408 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_406, value_407)
                                        _stmt_stack[-1].append(value_408)
                                        local_t2p_l6937_b4be1474aa_408 = value_408
                                        _roots.scopes[-1].append(local_t2p_l6937_b4be1474aa_408)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_410 = local_t2p_l6937_b4be1474aa_408
                                        value_411 = _Cell(value_410)
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = "values"
                                        value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_412,))
                                        _stmt_stack[-1].append(value_413)
                                        value_414 = _Cell(value_413)
                                        _stmt_stack[-1].append(value_414)
                                        value_415 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_411, value_414)
                                        _stmt_stack[-1].append(value_415)
                                        local_t2p_l6938_3da2d68dc3_415 = value_415
                                        _roots.scopes[-1].append(local_t2p_l6938_3da2d68dc3_415)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_417 = local_t2p_l6937_b4be1474aa_408
                                        value_418 = _Cell(value_417)
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = local_t2p_l6938_3da2d68dc3_415
                                        value_420 = _Cell(value_419)
                                        _stmt_stack[-1].append(value_420)
                                        value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_418, value_420)
                                        _stmt_stack[-1].append(value_421)
                                        local_t2p_l6939_926f7b1324_421 = value_421
                                        _roots.scopes[-1].append(local_t2p_l6939_926f7b1324_421)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_423 = local_t2p_l6939_926f7b1324_421
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = local_t2p_l6937_b4be1474aa_408
                                    value_426 = _Cell(value_425)
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = local_t2p_l6938_3da2d68dc3_415
                                    value_428 = _Cell(value_427)
                                    _stmt_stack[-1].append(value_428)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_429 = local_t2p_l6904_9253c1ead3_13.get()
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = _Cell(value_429)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = _Cell("children")
                                            _stmt_stack[-1].append(value_431)
                                            value_432 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_430, value_431)
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = _Cell(value_432)
                                            _stmt_stack[-1].append(value_433)
                                            value_434 = _roots.keep(_Vector([value_433], 1))
                                            local_t2p_l6940_73a2f333eb_434 = _roots.bind(_Cell(value_434))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_436 = _roots.keep(local_t2p_l6940_73a2f333eb_434)
                                        value_437 = value_436
                                    value_438 = _Cell(value_437)
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_424, value_426, value_428, value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = value_439
                                local_t2p_l6941_0bd144af07_440 = value_440
                                _roots.scopes[-1].append(local_t2p_l6941_0bd144af07_440)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_442 = local_t2p_l6941_0bd144af07_440
                                value_443 = _Cell(value_442)
                                _stmt_stack[-1].append(value_443)
                                value_444 = "some"
                                value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_444,))
                                _stmt_stack[-1].append(value_445)
                                value_446 = _Cell(value_445)
                                _stmt_stack[-1].append(value_446)
                                value_447 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_443, value_446)
                                _stmt_stack[-1].append(value_447)
                                local_t2p_l6942_a77d90166b_447 = value_447
                                _roots.scopes[-1].append(local_t2p_l6942_a77d90166b_447)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_449 = local_t2p_l6941_0bd144af07_440
                                value_450 = _Cell(value_449)
                                _stmt_stack[-1].append(value_450)
                                value_451 = local_t2p_l6942_a77d90166b_447
                                value_452 = _Cell(value_451)
                                _stmt_stack[-1].append(value_452)
                                value_453 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_450, value_452)
                                _stmt_stack[-1].append(value_453)
                                local_t2p_l6943_cc4eaef3e8_453 = value_453
                                _roots.scopes[-1].append(local_t2p_l6943_cc4eaef3e8_453)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_455 = local_t2p_l6943_cc4eaef3e8_453
                            value_456 = _Cell(value_455)
                            _stmt_stack[-1].append(value_456)
                            value_457 = local_t2p_l6941_0bd144af07_440
                            value_458 = _Cell(value_457)
                            _stmt_stack[-1].append(value_458)
                            value_459 = local_t2p_l6942_a77d90166b_447
                            value_460 = _Cell(value_459)
                            _stmt_stack[-1].append(value_460)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_461 = _Cell("")
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = _Cell("spec=>spec.kind===`chain`")
                                    _stmt_stack[-1].append(value_463)
                                    value_464 = _Cell(False)
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = _Cell(True)
                                    _stmt_stack[-1].append(value_465)
                                    def value_466():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_70592____6493d96d18(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_466()
                                        return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_70592____6493d96d18, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_70592____6493d96d18), (state, ))
                                    value_467 = _roots.keep(value_466())
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_461, value_462, value_463, value_464, value_465, value_468)
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _roots.keep(_Vector([value_470], 1))
                                    local_t2p_l6944_02a6daef81_471 = _roots.bind(_Cell(value_471))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_473 = _roots.keep(local_t2p_l6944_02a6daef81_471)
                                value_474 = value_473
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_456, value_458, value_460, value_475)
                            _stmt_stack[-1].append(value_476)
                            value_477 = value_476
                        value_478 = _Cell(value_477)
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_478)
                        if value_479:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_480 = local_t2p_l6909_2826a54cad_24
                                        value_481 = _Cell(value_480)
                                        _stmt_stack[-1].append(value_481)
                                        value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_481)
                                        _stmt_stack[-1].append(value_482)
                                        local_t2p_l6945_c5bc2759b8_482 = value_482
                                        _roots.scopes[-1].append(local_t2p_l6945_c5bc2759b8_482)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_484 = "renderSlotChain"
                                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_484,))
                                        local_t2p_l6946_6f4cff8fc8_485 = value_485
                                        _roots.scopes[-1].append(local_t2p_l6946_6f4cff8fc8_485)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_487 = local_t2p_l6895_91b54014d8_4.get()
                                            _stmt_stack[-1].append(value_487)
                                            value_488 = _Cell(value_487)
                                            _stmt_stack[-1].append(value_488)
                                            value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488)
                                            _stmt_stack[-1].append(value_489)
                                            value_490 = _Cell(value_489)
                                            _stmt_stack[-1].append(value_490)
                                            value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                            _stmt_stack[-1].append(value_491)
                                            value_492 = _Cell(value_491)
                                            _stmt_stack[-1].append(value_492)
                                            def value_493():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_494 = local_t2p_l6903_a0eb429ec4_12.get()
                                                        value_495 = _Cell(value_494)
                                                        value_496 = local_t2p_l6904_9253c1ead3_13.get()
                                                        value_497 = _Cell(value_496)
                                                        value_498 = _Vector([value_495, value_497], 2)
                                                        local_t2p_l6947_fc52ab0661_498 = _roots.bind(_Cell(value_498))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_500 = _roots.keep(local_t2p_l6947_fc52ab0661_498)
                                                    value_501 = value_500
                                                return value_501
                                            value_502 = _roots.keep(value_493())
                                            value_503 = _Cell(value_502)
                                            _stmt_stack[-1].append(value_503)
                                            value_504 = _Cell("boundRenderSlotChain")
                                            _stmt_stack[-1].append(value_504)
                                            value_505 = _Cell(True)
                                            _stmt_stack[-1].append(value_505)
                                            value_506 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_490, value_492, value_503, value_504, value_505)
                                            _stmt_stack[-1].append(value_506)
                                            local_t2p_l6948_26cf595b48_506 = value_506
                                            _roots.scopes[-1].append(local_t2p_l6948_26cf595b48_506)
                                        _stmt_stack.append([])
                                        try:
                                            value_508 = local_t2p_l6945_c5bc2759b8_482
                                            value_509 = _Cell(value_508)
                                            _stmt_stack[-1].append(value_509)
                                            value_510 = local_t2p_l6946_6f4cff8fc8_485
                                            value_511 = _Cell(value_510)
                                            _stmt_stack[-1].append(value_511)
                                            value_512 = local_t2p_l6948_26cf595b48_506
                                            value_513 = _Cell(value_512)
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = _Cell(True)
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_509, value_511, value_513, value_514)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_516 = local_t2p_l6948_26cf595b48_506
                                        value_517 = value_516
                                    value_518 = _roots.keep(value_517)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_519 = _Cell("Object")
                                        _stmt_stack[-1].append(value_519)
                                        value_520 = _Cell(True)
                                        _stmt_stack[-1].append(value_520)
                                        value_521 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_519, value_520)
                                        _stmt_stack[-1].append(value_521)
                                        local_t2p_l6949_baf8406556_521 = value_521
                                        _roots.scopes[-1].append(local_t2p_l6949_baf8406556_521)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_523 = local_t2p_l6949_baf8406556_521
                                        value_524 = _Cell(value_523)
                                        _stmt_stack[-1].append(value_524)
                                        value_525 = "values"
                                        value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_525,))
                                        _stmt_stack[-1].append(value_526)
                                        value_527 = _Cell(value_526)
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_524, value_527)
                                        _stmt_stack[-1].append(value_528)
                                        local_t2p_l6950_6686cd2221_528 = value_528
                                        _roots.scopes[-1].append(local_t2p_l6950_6686cd2221_528)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_530 = local_t2p_l6949_baf8406556_521
                                        value_531 = _Cell(value_530)
                                        _stmt_stack[-1].append(value_531)
                                        value_532 = local_t2p_l6950_6686cd2221_528
                                        value_533 = _Cell(value_532)
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_531, value_533)
                                        _stmt_stack[-1].append(value_534)
                                        local_t2p_l6951_8c9e690a74_534 = value_534
                                        _roots.scopes[-1].append(local_t2p_l6951_8c9e690a74_534)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_536 = local_t2p_l6951_8c9e690a74_534
                                    value_537 = _Cell(value_536)
                                    _stmt_stack[-1].append(value_537)
                                    value_538 = local_t2p_l6949_baf8406556_521
                                    value_539 = _Cell(value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = local_t2p_l6950_6686cd2221_528
                                    value_541 = _Cell(value_540)
                                    _stmt_stack[-1].append(value_541)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_542 = local_t2p_l6904_9253c1ead3_13.get()
                                            _stmt_stack[-1].append(value_542)
                                            value_543 = _Cell(value_542)
                                            _stmt_stack[-1].append(value_543)
                                            value_544 = _Cell("children")
                                            _stmt_stack[-1].append(value_544)
                                            value_545 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_543, value_544)
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = _Cell(value_545)
                                            _stmt_stack[-1].append(value_546)
                                            value_547 = _roots.keep(_Vector([value_546], 1))
                                            local_t2p_l6952_cfbc250225_547 = _roots.bind(_Cell(value_547))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_549 = _roots.keep(local_t2p_l6952_cfbc250225_547)
                                        value_550 = value_549
                                    value_551 = _Cell(value_550)
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_537, value_539, value_541, value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = value_552
                                local_t2p_l6953_35481ac164_553 = value_553
                                _roots.scopes[-1].append(local_t2p_l6953_35481ac164_553)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_555 = local_t2p_l6953_35481ac164_553
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                value_557 = "some"
                                value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_557,))
                                _stmt_stack[-1].append(value_558)
                                value_559 = _Cell(value_558)
                                _stmt_stack[-1].append(value_559)
                                value_560 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_556, value_559)
                                _stmt_stack[-1].append(value_560)
                                local_t2p_l6954_988215dbdc_560 = value_560
                                _roots.scopes[-1].append(local_t2p_l6954_988215dbdc_560)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_562 = local_t2p_l6953_35481ac164_553
                                value_563 = _Cell(value_562)
                                _stmt_stack[-1].append(value_563)
                                value_564 = local_t2p_l6954_988215dbdc_560
                                value_565 = _Cell(value_564)
                                _stmt_stack[-1].append(value_565)
                                value_566 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_563, value_565)
                                _stmt_stack[-1].append(value_566)
                                local_t2p_l6955_33fee13fb0_566 = value_566
                                _roots.scopes[-1].append(local_t2p_l6955_33fee13fb0_566)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_568 = local_t2p_l6955_33fee13fb0_566
                            value_569 = _Cell(value_568)
                            _stmt_stack[-1].append(value_569)
                            value_570 = local_t2p_l6953_35481ac164_553
                            value_571 = _Cell(value_570)
                            _stmt_stack[-1].append(value_571)
                            value_572 = local_t2p_l6954_988215dbdc_560
                            value_573 = _Cell(value_572)
                            _stmt_stack[-1].append(value_573)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_574 = _Cell("")
                                    _stmt_stack[-1].append(value_574)
                                    value_575 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_575)
                                    value_576 = _Cell("spec=>spec.scope!==`root`")
                                    _stmt_stack[-1].append(value_576)
                                    value_577 = _Cell(False)
                                    _stmt_stack[-1].append(value_577)
                                    value_578 = _Cell(True)
                                    _stmt_stack[-1].append(value_578)
                                    def value_579():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_resource_0_mjs_t2p_call_70713____32b80bd152(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_579()
                                        return _Function(fn_resource_0_mjs_t2p_call_70713____32b80bd152, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_70713____32b80bd152), (state, ))
                                    value_580 = _roots.keep(value_579())
                                    value_581 = _Cell(value_580)
                                    _stmt_stack[-1].append(value_581)
                                    value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_574, value_575, value_576, value_577, value_578, value_581)
                                    _stmt_stack[-1].append(value_582)
                                    value_583 = _Cell(value_582)
                                    _stmt_stack[-1].append(value_583)
                                    value_584 = _roots.keep(_Vector([value_583], 1))
                                    local_t2p_l6956_ea06cc128a_584 = _roots.bind(_Cell(value_584))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_586 = _roots.keep(local_t2p_l6956_ea06cc128a_584)
                                value_587 = value_586
                            value_588 = _Cell(value_587)
                            _stmt_stack[-1].append(value_588)
                            value_589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_569, value_571, value_573, value_588)
                            _stmt_stack[-1].append(value_589)
                            value_590 = value_589
                        value_591 = _Cell(value_590)
                        _stmt_stack[-1].append(value_591)
                        value_592 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_591)
                        if value_592:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_593 = _Cell("adapter")
                                    _stmt_stack[-1].append(value_593)
                                    value_594 = _Cell(False)
                                    _stmt_stack[-1].append(value_594)
                                    value_595 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_593, value_594)
                                    _stmt_stack[-1].append(value_595)
                                    local_t2p_l6957_aa469a174d_595 = _roots.bind(_Cell(value_595))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_597 = local_t2p_l6957_aa469a174d_595.get()
                                    _stmt_stack[-1].append(value_597)
                                    value_598 = _Cell(value_597)
                                    _stmt_stack[-1].append(value_598)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_599 = local_t2p_l6903_a0eb429ec4_12.get()
                                            local_t2p_l6958_e5c604ac04_599 = value_599
                                            _roots.scopes[-1].append(local_t2p_l6958_e5c604ac04_599)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_601 = local_t2p_l6958_e5c604ac04_599
                                            value_602 = _Cell(value_601)
                                            _stmt_stack[-1].append(value_602)
                                            value_603 = "scope"
                                            value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_603,))
                                            _stmt_stack[-1].append(value_604)
                                            value_605 = _Cell(value_604)
                                            _stmt_stack[-1].append(value_605)
                                            value_606 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_602, value_605)
                                            _stmt_stack[-1].append(value_606)
                                            local_t2p_l6959_5d39d05d06_606 = value_606
                                            _roots.scopes[-1].append(local_t2p_l6959_5d39d05d06_606)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_608 = local_t2p_l6958_e5c604ac04_599
                                            value_609 = _Cell(value_608)
                                            _stmt_stack[-1].append(value_609)
                                            value_610 = local_t2p_l6959_5d39d05d06_606
                                            value_611 = _Cell(value_610)
                                            _stmt_stack[-1].append(value_611)
                                            value_612 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_609, value_611)
                                            _stmt_stack[-1].append(value_612)
                                            local_t2p_l6960_e541034e45_612 = value_612
                                            _roots.scopes[-1].append(local_t2p_l6960_e541034e45_612)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_614 = local_t2p_l6960_e541034e45_612
                                        value_615 = _Cell(value_614)
                                        _stmt_stack[-1].append(value_615)
                                        value_616 = local_t2p_l6958_e5c604ac04_599
                                        value_617 = _Cell(value_616)
                                        _stmt_stack[-1].append(value_617)
                                        value_618 = local_t2p_l6959_5d39d05d06_606
                                        value_619 = _Cell(value_618)
                                        _stmt_stack[-1].append(value_619)
                                        def value_620():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_621 = "session"
                                                    value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_621,))
                                                    value_623 = _Cell(value_622)
                                                    value_624 = _Vector([value_623], 1)
                                                    local_t2p_l6961_98ac622fb6_624 = _roots.bind(_Cell(value_624))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_626 = _roots.keep(local_t2p_l6961_98ac622fb6_624)
                                                value_627 = value_626
                                            return value_627
                                        value_628 = _roots.keep(value_620())
                                        value_629 = _Cell(value_628)
                                        _stmt_stack[-1].append(value_629)
                                        value_630 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_615, value_617, value_619, value_629)
                                        _stmt_stack[-1].append(value_630)
                                        value_631 = value_630
                                    value_632 = _Cell(value_631)
                                    _stmt_stack[-1].append(value_632)
                                    value_633 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_598, value_632)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_634 = local_t2p_l6957_aa469a174d_595.get()
                                    _stmt_stack[-1].append(value_634)
                                    value_635 = _Cell(value_634)
                                    _stmt_stack[-1].append(value_635)
                                    value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                                    _stmt_stack[-1].append(value_636)
                                    value_637 = _Cell(value_636)
                                    _stmt_stack[-1].append(value_637)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_638 = 0.0
                                            value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_638,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_640)
                                        value_641 = value_640
                                    value_642 = _Cell(value_641)
                                    _stmt_stack[-1].append(value_642)
                                    value_643 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_637, value_642)
                                    value_644 = value_643
                                    value_645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_644,))
                                    _stmt_stack[-1].append(value_645)
                                    value_646 = _Cell(value_645)
                                    _stmt_stack[-1].append(value_646)
                                    value_647 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_646)
                                    if value_647:
                                        def value_648():
                                            with _roots.heap.statement_context:
                                                value_649 = local_t2p_l6891_45b0384eab_0.get()
                                                _stmt_stack[-1].append(value_649)
                                                value_650 = _Cell(value_649)
                                                _stmt_stack[-1].append(value_650)
                                                value_651 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_650)
                                                _stmt_stack[-1].append(value_651)
                                                value_652 = _Cell(value_651)
                                                _stmt_stack[-1].append(value_652)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_653 = "entry declares a session child without an installed 'session' scope adapter"
                                                        value_654 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_653,))
                                                        value_655 = _Cell(value_654)
                                                        value_656 = _Vector([value_655], 1)
                                                        local_t2p_l6962_fe9d277f57_656 = _roots.bind(_Cell(value_656))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_658 = _roots.keep(local_t2p_l6962_fe9d277f57_656)
                                                    value_659 = value_658
                                                value_660 = _Cell(value_659)
                                                _stmt_stack[-1].append(value_660)
                                                value_661 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_652, value_660)
                                                _stmt_stack[-1].append(value_661)
                                                raise _Thrown("_exception_1aae260824799b", value_661, True)
                                        value_648()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_662 = local_t2p_l6909_2826a54cad_24
                                            value_663 = _Cell(value_662)
                                            _stmt_stack[-1].append(value_663)
                                            value_664 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_663)
                                            _stmt_stack[-1].append(value_664)
                                            local_t2p_l6963_4a59a26d25_664 = _roots.bind(_Cell(value_664))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_666 = "SessionProvider"
                                            value_667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_666,))
                                            local_t2p_l6964_da5fd9159a_667 = _roots.bind(_Cell(value_667))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_669():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_670 = local_t2p_l6898_002b5ede22_7.get()
                                                    _stmt_stack[-1].append(value_670)
                                                    value_671 = _Cell(value_670)
                                                    _stmt_stack[-1].append(value_671)
                                                    value_672 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_671)
                                                    _stmt_stack[-1].append(value_672)
                                                    value_673 = _Cell(value_672)
                                                    _stmt_stack[-1].append(value_673)
                                                    value_674 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = _Cell(value_674)
                                                    _stmt_stack[-1].append(value_675)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_676 = local_t2p_l6957_aa469a174d_595.get()
                                                            _stmt_stack[-1].append(value_676)
                                                            value_677 = _Cell(value_676)
                                                            _stmt_stack[-1].append(value_677)
                                                            value_678 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_677)
                                                            _stmt_stack[-1].append(value_678)
                                                            value_679 = _Cell(value_678)
                                                            _stmt_stack[-1].append(value_679)
                                                            value_680 = _roots.keep(_Vector([value_679], 1))
                                                            local_t2p_l6965_2c37cf1118_680 = _roots.bind(_Cell(value_680))
                                                        value_682 = _roots.keep(local_t2p_l6965_2c37cf1118_680)
                                                        value_683 = value_682
                                                    value_684 = _Cell(value_683)
                                                    _stmt_stack[-1].append(value_684)
                                                    value_685 = _Cell("scopeAreaProvider")
                                                    _stmt_stack[-1].append(value_685)
                                                    value_686 = _Cell(True)
                                                    _stmt_stack[-1].append(value_686)
                                                    value_687 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_673, value_675, value_684, value_685, value_686)
                                                    _stmt_stack[-1].append(value_687)
                                                    local_t2p_l6966_a5f72a6ff3_687 = value_687
                                                    _roots.scopes[-1].append(local_t2p_l6966_a5f72a6ff3_687)
                                                _stmt_stack.append([])
                                                try:
                                                    value_689 = local_t2p_l6963_4a59a26d25_664.get()
                                                    _stmt_stack[-1].append(value_689)
                                                    value_690 = _Cell(value_689)
                                                    _stmt_stack[-1].append(value_690)
                                                    value_691 = local_t2p_l6964_da5fd9159a_667.get()
                                                    _stmt_stack[-1].append(value_691)
                                                    value_692 = _Cell(value_691)
                                                    _stmt_stack[-1].append(value_692)
                                                    value_693 = local_t2p_l6966_a5f72a6ff3_687
                                                    value_694 = _Cell(value_693)
                                                    _stmt_stack[-1].append(value_694)
                                                    value_695 = _Cell(True)
                                                    _stmt_stack[-1].append(value_695)
                                                    value_696 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_690, value_692, value_694, value_695)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_697 = local_t2p_l6966_a5f72a6ff3_687
                                                value_698 = value_697
                                            return value_698
                                        value_699 = _roots.keep(value_669())
                                        value_700 = value_699
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_701 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_701)
                        local_t2p_l6967_12f18bf05a_701 = value_701
                        _roots.scopes[-1].append(local_t2p_l6967_12f18bf05a_701)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_703 = local_t2p_l6967_12f18bf05a_701
                        value_704 = _Cell(value_703)
                        _stmt_stack[-1].append(value_704)
                        value_705 = _Cell("kit")
                        _stmt_stack[-1].append(value_705)
                        value_706 = local_t2p_l6909_2826a54cad_24
                        value_707 = _Cell(value_706)
                        _stmt_stack[-1].append(value_707)
                        value_708 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_707)
                        _stmt_stack[-1].append(value_708)
                        value_709 = _Cell(value_708)
                        _stmt_stack[-1].append(value_709)
                        value_710 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_704, value_705, value_709)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_711 = local_t2p_l6967_12f18bf05a_701
                        value_712 = _Cell(value_711)
                        _stmt_stack[-1].append(value_712)
                        value_713 = _Cell("standard")
                        _stmt_stack[-1].append(value_713)
                        value_714 = local_t2p_l6908_2d2cec6172_20
                        value_715 = _Cell(value_714)
                        _stmt_stack[-1].append(value_715)
                        value_716 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_715)
                        _stmt_stack[-1].append(value_716)
                        value_717 = _Cell(value_716)
                        _stmt_stack[-1].append(value_717)
                        value_718 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_712, value_713, value_717)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_719 = local_t2p_l6967_12f18bf05a_701
                        value_720 = _Cell(value_719)
                        _stmt_stack[-1].append(value_720)
                        value_721 = _Cell("actions")
                        _stmt_stack[-1].append(value_721)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_722 = local_t2p_l6911_34a31fb16b_32
                                value_723 = _Cell(value_722)
                                _stmt_stack[-1].append(value_723)
                                value_724 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_723)
                                _stmt_stack[-1].append(value_724)
                                local_t2p_l6968_09e75c19b5_724 = value_724
                                _roots.scopes[-1].append(local_t2p_l6968_09e75c19b5_724)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_726 = local_t2p_l6968_09e75c19b5_724
                            value_727 = value_726.tag
                            value_728 = value_727 == 0
                            value_729 = value_728
                            if not value_728:
                                value_730 = local_t2p_l6968_09e75c19b5_724
                                value_731 = value_730.tag
                                value_732 = value_731 == 1
                                value_729 = value_732
                            if value_729:
                                value_734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_734)
                                value_733 = value_734
                            else:
                                value_735 = local_t2p_l6968_09e75c19b5_724
                                value_736 = _Cell(value_735)
                                _stmt_stack[-1].append(value_736)
                                value_737 = _Cell("actions")
                                _stmt_stack[-1].append(value_737)
                                value_738 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_736, value_737)
                                _stmt_stack[-1].append(value_738)
                                value_733 = value_738
                            value_739 = _roots.keep(value_733)
                        value_740 = _Cell(value_739)
                        _stmt_stack[-1].append(value_740)
                        value_741 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_720, value_721, value_740)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_742 = local_t2p_l6967_12f18bf05a_701
                    value_743 = value_742
                raise _Return(value_743)
            except (_Return, _Thrown) as _stmt_error:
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
                value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_744)
                raise _Return(value_744)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_78460____410cf9c680 = False
def fn_resource_0_mjs_t2p_fn_78460____410cf9c680(state, local_t2p_l7507_61eddf488d_0, local_t2p_l7508_959b2bdb0a_1, local_t2p_l7509_bfedf1925e_2, local_t2p_l7510_fa57674f74_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_78460____410cf9c680"
    global _linked_fn_resource_0_mjs_t2p_fn_78460____410cf9c680, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_78460____410cf9c680:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_78460____410cf9c680 = True
    with state._heap.frame(state, (local_t2p_l7507_61eddf488d_0, local_t2p_l7508_959b2bdb0a_1, local_t2p_l7509_bfedf1925e_2, local_t2p_l7510_fa57674f74_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7510_fa57674f74_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("scope")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "root"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_9, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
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

_linked_fn_resource_0_mjs_t2p_fn_82494____30ecf98898 = False
def fn_resource_0_mjs_t2p_fn_82494____30ecf98898(state, local_t2p_l7901_d7417eb20c_0, local_t2p_l7902_1536b363cc_1, local_t2p_l7903_42d17b8e73_2, local_t2p_l7904_fd7ddf5c31_3, local_t2p_l7905_9136c67718_4, local_t2p_l7906_1f178b5a00_5, local_t2p_l7907_1ab6e3e26b_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_82494____30ecf98898"
    global _linked_fn_resource_0_mjs_t2p_fn_82494____30ecf98898, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_82494____30ecf98898:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_82494____30ecf98898 = True
    with state._heap.frame(state, (local_t2p_l7901_d7417eb20c_0, local_t2p_l7902_1536b363cc_1, local_t2p_l7903_42d17b8e73_2, local_t2p_l7904_fd7ddf5c31_3, local_t2p_l7905_9136c67718_4, local_t2p_l7906_1f178b5a00_5, local_t2p_l7907_1ab6e3e26b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l7903_42d17b8e73_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l7908_0821b12feb_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l7908_0821b12feb_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l7908_0821b12feb_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "reportFactoryError"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l7909_602c2548d6_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l7909_602c2548d6_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l7908_0821b12feb_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l7909_602c2548d6_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l7910_bb93d91b78_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l7910_bb93d91b78_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l7910_bb93d91b78_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l7908_0821b12feb_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l7909_602c2548d6_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l7901_d7417eb20c_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l7902_1536b363cc_1.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l7907_1ab6e3e26b_6.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_32, value_34, value_36], 3)
                            local_t2p_l7911_e39a7e2409_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l7911_e39a7e2409_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_26, value_28, value_30, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_44)
                return value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_83754____92280da46b = False
def fn_resource_0_mjs_t2p_fn_83754____92280da46b(state, local_t2p_l8035_e3fc8e3d2b_0, local_t2p_l8036_e52a0f1d12_1, local_t2p_l8037_a63d3145ad_2, local_t2p_l8038_4a1c1ccfd0_3, local_t2p_l8039_ddf6ce9f8b_4, local_t2p_l8040_0bc78e8a0a_5, local_t2p_l8041_b84e7f7368_6, local_t2p_l8042_b2a781f472_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_83754____92280da46b"
    global _linked_fn_resource_0_mjs_t2p_fn_83754____92280da46b, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_83754____92280da46b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_83754____92280da46b = True
    with state._heap.frame(state, (local_t2p_l8035_e3fc8e3d2b_0, local_t2p_l8036_e52a0f1d12_1, local_t2p_l8037_a63d3145ad_2, local_t2p_l8038_4a1c1ccfd0_3, local_t2p_l8039_ddf6ce9f8b_4, local_t2p_l8040_0bc78e8a0a_5, local_t2p_l8041_b84e7f7368_6, local_t2p_l8042_b2a781f472_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_9,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l8035_e3fc8e3d2b_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell("jsx")
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8036_e52a0f1d12_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l8043_a267261aa7_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l8043_a267261aa7_25)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_27 = local_t2p_l8043_a267261aa7_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("children")
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l8037_a63d3145ad_2.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                with _roots.heap.scope_context:
                                    try:
                                        value_34 = local_t2p_l8041_b84e7f7368_6.get()
                                        value_35 = _Cell(value_34)
                                        value_36 = local_t2p_l8042_b2a781f472_7.get()
                                        value_37 = _Cell(value_36)
                                        value_38 = _Vector([value_35, value_37], 2)
                                        local_t2p_l8044_2448fe8c62_38 = _roots.bind(_Cell(value_38))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_40 = _roots.keep(local_t2p_l8044_2448fe8c62_38)
                                    value_41 = value_40
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("renderInner")
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(True)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_31, value_33, value_42, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_28, value_29, value_46)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = local_t2p_l8043_a267261aa7_25
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _roots.keep(_Vector([value_24, value_50], 2))
                        local_t2p_l8045_6ddb93af8a_51 = _roots.bind(_Cell(value_51))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l8045_6ddb93af8a_51)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_18, value_20, value_55, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_84989____6f94bd1e95 = False
def fn_resource_0_mjs_t2p_call_84989____6f94bd1e95(state, local_t2p_l8255_a35be723f0_0, local_t2p_l8256_f9c385c66b_1, local_t2p_l8257_c1ad064def_2, local_t2p_l8258_7a6fa46bec_3):
    "Generated function: fn_resource_0_mjs_t2p_call_84989____6f94bd1e95"
    global _linked_fn_resource_0_mjs_t2p_call_84989____6f94bd1e95, unit_2d3b924127bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_84989____6f94bd1e95:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_84989____6f94bd1e95 = True
    with state._heap.frame(state, (local_t2p_l8255_a35be723f0_0, local_t2p_l8256_f9c385c66b_1, local_t2p_l8257_c1ad064def_2, local_t2p_l8258_7a6fa46bec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8258_7a6fa46bec_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l8255_a35be723f0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8256_f9c385c66b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8257_c1ad064def_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8258_7a6fa46bec_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8258_7a6fa46bec_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_84989____9e2538121b(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_86927____a61fb5a0be = False
def fn_resource_0_mjs_t2p_call_86927____a61fb5a0be(state, local_t2p_l8534_4e021badc9_0, local_t2p_l8535_d87360946a_1, local_t2p_l8536_934b69e37e_2, local_t2p_l8537_3d3a7acf51_3, local_t2p_l8538_37de640bc0_4, local_t2p_l8539_9b22c7a542_5, local_t2p_l8540_1ca609cbf3_6, local_t2p_l8541_8ae9e60167_7, local_t2p_l8542_54f35f6e6c_8, local_t2p_l8543_2d45bc8b64_9, local_t2p_l8544_87c517df1c_10):
    "Generated function: fn_resource_0_mjs_t2p_call_86927____a61fb5a0be"
    global _linked_fn_resource_0_mjs_t2p_call_86927____a61fb5a0be, unit_e54da5a4103e, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_86927____a61fb5a0be:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_86927____a61fb5a0be = True
    with state._heap.frame(state, (local_t2p_l8534_4e021badc9_0, local_t2p_l8535_d87360946a_1, local_t2p_l8536_934b69e37e_2, local_t2p_l8537_3d3a7acf51_3, local_t2p_l8538_37de640bc0_4, local_t2p_l8539_9b22c7a542_5, local_t2p_l8540_1ca609cbf3_6, local_t2p_l8541_8ae9e60167_7, local_t2p_l8542_54f35f6e6c_8, local_t2p_l8543_2d45bc8b64_9, local_t2p_l8544_87c517df1c_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l8534_4e021badc9_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8535_d87360946a_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8536_934b69e37e_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8537_3d3a7acf51_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8538_37de640bc0_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8539_9b22c7a542_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8540_1ca609cbf3_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8544_87c517df1c_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8541_8ae9e60167_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l8542_54f35f6e6c_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8543_2d45bc8b64_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l8544_87c517df1c_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_86927____c851db581e(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_38)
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

_linked_fn_resource_0_mjs_t2p_call_106641____2d28ea052b = False
def fn_resource_0_mjs_t2p_call_106641____2d28ea052b(state, local_t2p_l9544_2419750622_0, local_t2p_l9545_3683cfe09b_1, local_t2p_l9546_7c141ea3fd_2, local_t2p_l9547_a88180bef9_3):
    "Generated function: fn_resource_0_mjs_t2p_call_106641____2d28ea052b"
    global _linked_fn_resource_0_mjs_t2p_call_106641____2d28ea052b, unit_508c2b477129, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_106641____2d28ea052b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_106641____2d28ea052b = True
    with state._heap.frame(state, (local_t2p_l9544_2419750622_0, local_t2p_l9545_3683cfe09b_1, local_t2p_l9546_7c141ea3fd_2, local_t2p_l9547_a88180bef9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9547_a88180bef9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9544_2419750622_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9545_3683cfe09b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9546_7c141ea3fd_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9547_a88180bef9_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_106641____d47fec2781(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_resource_0_mjs_t2p_fn_113827____bc44d66193 = False
def fn_resource_0_mjs_t2p_fn_113827____bc44d66193(state, local_t2p_l9688_1c5dbbe921_0, local_t2p_l9689_03827097c6_1, local_t2p_l9690_7721a6d5cb_2, local_t2p_l9691_0b49e63d09_3, local_t2p_l9692_d5fd143175_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_113827____bc44d66193"
    global _linked_fn_resource_0_mjs_t2p_fn_113827____bc44d66193, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_113827____bc44d66193:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_113827____bc44d66193 = True
    with state._heap.frame(state, (local_t2p_l9688_1c5dbbe921_0, local_t2p_l9689_03827097c6_1, local_t2p_l9690_7721a6d5cb_2, local_t2p_l9691_0b49e63d09_3, local_t2p_l9692_d5fd143175_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l9689_03827097c6_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l9693_351ad3ab2c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l9693_351ad3ab2c_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l9693_351ad3ab2c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "render"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l9694_d7cd46d49f_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l9694_d7cd46d49f_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l9693_351ad3ab2c_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l9694_d7cd46d49f_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l9695_aab024753f_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l9695_aab024753f_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l9695_aab024753f_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l9693_351ad3ab2c_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l9694_d7cd46d49f_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l9688_1c5dbbe921_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                try:
                                    value_33 = _Vector([], 0)
                                    local_t2p_l9696_b7e6ac0d8c_33 = _roots.bind(_Cell(value_33))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = _roots.keep(local_t2p_l9696_b7e6ac0d8c_33)
                                value_36 = value_35
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("app")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCallSource_89504____8545d7eeeb(state, value_30, value_32, value_37, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l9697_229bc46a09_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l9697_229bc46a09_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_24, value_26, value_28, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_generator_115814_1158_992c1cef19 = False
def fn_resource_0_mjs_t2p_generator_115814_1158_992c1cef19(state, local_t2p_l9787_d835d58847_0, local_t2p_l9788_7c5980a6d3_1, local_t2p_l9789_1cdde549d6_2) -> None:
    "Generated function: fn_resource_0_mjs_t2p_generator_115814_1158_992c1cef19"
    global _linked_fn_resource_0_mjs_t2p_generator_115814_1158_992c1cef19, unit_48257737a064, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_generator_115814_1158_992c1cef19:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_generator_115814_1158_992c1cef19 = True
    with state._heap.frame(state, (local_t2p_l9787_d835d58847_0, local_t2p_l9788_7c5980a6d3_1, local_t2p_l9789_1cdde549d6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9789_1cdde549d6_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9789_1cdde549d6_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9787_d835d58847_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9788_7c5980a6d3_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_generator_115814_1159_0861cdd60f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_1aae260824799b(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_14(value_17, value_19)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_generator_115814_1159_0861cdd60f, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_generator_115814_1159_0861cdd60f), (state, capture0, capture1,))
                value_20 = _roots.keep(value_14(value_11, value_13))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_5, value_9, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_generator_115814____22a920ff60 = False
def fn_resource_0_mjs_t2p_generator_115814____22a920ff60(state, local_t2p_l9822_0a37367580_0, local_t2p_l9823_ee7e238a2b_1, local_t2p_l9824_dd6e7045ee_2, local_t2p_l9825_c5e510cf1b_3, local_t2p_l9826_488f00e1a3_4):
    "Generated function: fn_resource_0_mjs_t2p_generator_115814____22a920ff60"
    global _linked_fn_resource_0_mjs_t2p_generator_115814____22a920ff60, unit_36522bb3f655, unit_9c1b629d12e9
    if not _linked_fn_resource_0_mjs_t2p_generator_115814____22a920ff60:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        _linked_fn_resource_0_mjs_t2p_generator_115814____22a920ff60 = True
    with state._heap.frame(state, (local_t2p_l9822_0a37367580_0, local_t2p_l9823_ee7e238a2b_1, local_t2p_l9824_dd6e7045ee_2, local_t2p_l9825_c5e510cf1b_3, local_t2p_l9826_488f00e1a3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9824_dd6e7045ee_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9825_c5e510cf1b_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9826_488f00e1a3_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9822_0a37367580_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9823_ee7e238a2b_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_1aae260824799b(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        return value_16(value_19, value_21)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_generator_115814_1158_b5ebac1955), (state, capture0, capture1,))
                value_22 = _roots.keep(value_16(value_13, value_15))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, value_7, value_9, value_11, value_23)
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

_linked_fn_resource_0_mjs_t2p_call_51111____8d0db787e1 = False
def fn_resource_0_mjs_t2p_call_51111____8d0db787e1(state, local_t2p_l9953_58a7de5f0f_0, local_t2p_l9954_a189286bcd_1, local_t2p_l9955_75cb27439f_2, local_t2p_l9956_1b21a0623f_3, local_t2p_l9957_2bb43c75b8_4, local_t2p_l9958_f4a765cf42_5, local_t2p_l9959_7d715aaf17_6, local_t2p_l9960_1e90b3a9cc_7):
    "Generated function: fn_resource_0_mjs_t2p_call_51111____8d0db787e1"
    global _linked_fn_resource_0_mjs_t2p_call_51111____8d0db787e1, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_call_51111____8d0db787e1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_call_51111____8d0db787e1 = True
    with state._heap.frame(state, (local_t2p_l9953_58a7de5f0f_0, local_t2p_l9954_a189286bcd_1, local_t2p_l9955_75cb27439f_2, local_t2p_l9956_1b21a0623f_3, local_t2p_l9957_2bb43c75b8_4, local_t2p_l9958_f4a765cf42_5, local_t2p_l9959_7d715aaf17_6, local_t2p_l9960_1e90b3a9cc_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l9953_58a7de5f0f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9954_a189286bcd_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9955_75cb27439f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9956_1b21a0623f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9960_1e90b3a9cc_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l9957_2bb43c75b8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9958_f4a765cf42_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l9959_7d715aaf17_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_51111____e1ca0e7c43(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_52332____c8745a7e30 = False
def fn_resource_0_mjs_t2p_fn_52332____c8745a7e30(state, local_t2p_l10063_5c98e95302_0, local_t2p_l10064_f41b9db3ff_1, local_t2p_l10065_944baa7417_2, local_t2p_l10066_ad4058643a_3, local_t2p_l10067_4f7b039c8d_4, local_t2p_l10068_016ffa6c72_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_52332____c8745a7e30"
    global _linked_fn_resource_0_mjs_t2p_fn_52332____c8745a7e30, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_52332____c8745a7e30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_52332____c8745a7e30 = True
    with state._heap.frame(state, (local_t2p_l10063_5c98e95302_0, local_t2p_l10064_f41b9db3ff_1, local_t2p_l10065_944baa7417_2, local_t2p_l10066_ad4058643a_3, local_t2p_l10067_4f7b039c8d_4, local_t2p_l10068_016ffa6c72_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l10067_4f7b039c8d_4.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l10068_016ffa6c72_5.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_8, value_10)
                                value_12 = value_11
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l10069_817c40d437_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l10069_817c40d437_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l10069_817c40d437_13
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_16)
                            if value_17:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_19 = 0.0
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = local_t2p_l10067_4f7b039c8d_4.get()
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_21, value_23)
                                        value_25 = not (value_24)
                                        value_26 = value_25
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_26,))
                                        _stmt_stack[-1].append(value_27)
                                        local_t2p_l10070_3c484b19eb_27 = value_27
                                        _roots.scopes[-1].append(local_t2p_l10070_3c484b19eb_27)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_29 = local_t2p_l10070_3c484b19eb_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_30)
                                    if value_31:
                                        value_33 = local_t2p_l10070_3c484b19eb_27
                                        value_32 = value_33
                                    else:
                                        value_34 = 1.0
                                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_34,))
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = local_t2p_l10067_4f7b039c8d_4.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDivide_359107____3a382e9e02(state, value_36, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = 1.0
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l10068_016ffa6c72_5.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDivide_359107____3a382e9e02(state, value_43, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_40, value_47)
                                        value_49 = value_48
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        value_32 = value_50
                                    value_51 = _roots.keep(value_32)
                                value_18 = value_51
                            else:
                                value_52 = local_t2p_l10069_817c40d437_13
                                value_18 = value_52
                            value_53 = _roots.keep(value_18)
                        local_t2p_l10071_0051f30581_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l10071_0051f30581_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l10071_0051f30581_53
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_56)
                    if value_57:
                        value_59 = local_t2p_l10071_0051f30581_53
                        value_58 = value_59
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l10067_4f7b039c8d_4.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l10067_4f7b039c8d_4.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_61, value_63)
                                value_65 = not (value_64)
                                value_66 = value_65
                                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_66,))
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l10072_8aec521917_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l10072_8aec521917_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l10072_8aec521917_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_70)
                            if value_71:
                                value_73 = local_t2p_l10068_016ffa6c72_5.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l10068_016ffa6c72_5.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_74, value_76)
                                value_78 = not (value_77)
                                value_79 = value_78
                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_79,))
                                _stmt_stack[-1].append(value_80)
                                value_72 = value_80
                            else:
                                value_81 = local_t2p_l10072_8aec521917_67
                                value_72 = value_81
                            value_82 = _roots.keep(value_72)
                        value_58 = value_82
                    value_83 = _roots.keep(value_58)
                _roots.operands[0].append(value_83)
                return value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_56794____970695a6be = False
def fn_resource_0_mjs_t2p_call_56794____970695a6be(state, local_t2p_l10311_15174a0c83_0, local_t2p_l10312_6fa9649048_1, local_t2p_l10313_4467832a38_2, local_t2p_l10314_52d66a6acb_3):
    "Generated function: fn_resource_0_mjs_t2p_call_56794____970695a6be"
    global _linked_fn_resource_0_mjs_t2p_call_56794____970695a6be, unit_891d62c5f64a, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_56794____970695a6be:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_56794____970695a6be = True
    with state._heap.frame(state, (local_t2p_l10311_15174a0c83_0, local_t2p_l10312_6fa9649048_1, local_t2p_l10313_4467832a38_2, local_t2p_l10314_52d66a6acb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10314_52d66a6acb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10311_15174a0c83_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10312_6fa9649048_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10314_52d66a6acb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_56794____d947047a1d(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_call_95458____e1b1cc0835 = False
def fn_resource_0_mjs_t2p_call_95458____e1b1cc0835(state, local_t2p_l10983_d88ef2dfbf_0, local_t2p_l10984_b870bac4aa_1, local_t2p_l10985_c823ba6d36_2, local_t2p_l10986_a4986710dd_3, local_t2p_l10987_df691f44e2_4, local_t2p_l10988_22f1c2ead5_5, local_t2p_l10989_7aa6245f27_6, local_t2p_l10990_44514f1b53_7, local_t2p_l10991_ca6faf6bb9_8, local_t2p_l10992_1b67cf6985_9, local_t2p_l10993_4f67ccdaa4_10):
    "Generated function: fn_resource_0_mjs_t2p_call_95458____e1b1cc0835"
    global _linked_fn_resource_0_mjs_t2p_call_95458____e1b1cc0835, unit_0f7ae018257e, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_95458____e1b1cc0835:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_95458____e1b1cc0835 = True
    with state._heap.frame(state, (local_t2p_l10983_d88ef2dfbf_0, local_t2p_l10984_b870bac4aa_1, local_t2p_l10985_c823ba6d36_2, local_t2p_l10986_a4986710dd_3, local_t2p_l10987_df691f44e2_4, local_t2p_l10988_22f1c2ead5_5, local_t2p_l10989_7aa6245f27_6, local_t2p_l10990_44514f1b53_7, local_t2p_l10991_ca6faf6bb9_8, local_t2p_l10992_1b67cf6985_9, local_t2p_l10993_4f67ccdaa4_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l10983_d88ef2dfbf_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10984_b870bac4aa_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10985_c823ba6d36_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10986_a4986710dd_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10987_df691f44e2_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10988_22f1c2ead5_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10989_7aa6245f27_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10990_44514f1b53_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10992_1b67cf6985_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l10991_ca6faf6bb9_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l10993_4f67ccdaa4_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_95458____217efdbd8c(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_96550____006bf176c7 = False
def fn_resource_0_mjs_t2p_call_96550____006bf176c7(state, local_t2p_l11163_0386469a1e_0, local_t2p_l11164_08915b6953_1, local_t2p_l11165_0a622a03ba_2, local_t2p_l11166_312b9a55ed_3, local_t2p_l11167_f5ba9d1677_4, local_t2p_l11168_e431374844_5, local_t2p_l11169_3675d3cdb6_6, local_t2p_l11170_c62edaf11f_7):
    "Generated function: fn_resource_0_mjs_t2p_call_96550____006bf176c7"
    global _linked_fn_resource_0_mjs_t2p_call_96550____006bf176c7, unit_6f581fc356f0
    if not _linked_fn_resource_0_mjs_t2p_call_96550____006bf176c7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        _linked_fn_resource_0_mjs_t2p_call_96550____006bf176c7 = True
    with state._heap.frame(state, (local_t2p_l11163_0386469a1e_0, local_t2p_l11164_08915b6953_1, local_t2p_l11165_0a622a03ba_2, local_t2p_l11166_312b9a55ed_3, local_t2p_l11167_f5ba9d1677_4, local_t2p_l11168_e431374844_5, local_t2p_l11169_3675d3cdb6_6, local_t2p_l11170_c62edaf11f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l11163_0386469a1e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11164_08915b6953_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11165_0a622a03ba_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l11166_312b9a55ed_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11170_c62edaf11f_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l11167_f5ba9d1677_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11168_e431374844_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_96550____c61095feea(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_99894____ba408aa787 = False
def fn_resource_0_mjs_t2p_call_99894____ba408aa787(state, local_t2p_l11814_66f4e4247c_0, local_t2p_l11815_404f463290_1, local_t2p_l11816_ee5cdd3659_2, local_t2p_l11817_bc962d5692_3, local_t2p_l11818_65d83ef787_4, local_t2p_l11819_50ca1f0397_5):
    "Generated function: fn_resource_0_mjs_t2p_call_99894____ba408aa787"
    global _linked_fn_resource_0_mjs_t2p_call_99894____ba408aa787, unit_2a4ff9200202, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_99894____ba408aa787:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_99894____ba408aa787 = True
    with state._heap.frame(state, (local_t2p_l11814_66f4e4247c_0, local_t2p_l11815_404f463290_1, local_t2p_l11816_ee5cdd3659_2, local_t2p_l11817_bc962d5692_3, local_t2p_l11818_65d83ef787_4, local_t2p_l11819_50ca1f0397_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11814_66f4e4247c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11815_404f463290_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11819_50ca1f0397_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11816_ee5cdd3659_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l11817_bc962d5692_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11819_50ca1f0397_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_99894____83e65d10d6(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b = False
def fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b(state, local_t2p_l11855_fe588bbd2a_0, local_t2p_l11856_1c4d916d2a_1, local_t2p_l11857_908c3fc4d6_2, local_t2p_l11858_8ab75dfc13_3, local_t2p_l11859_07e76abb94_4, local_t2p_l11860_9db8fcbb00_5, local_t2p_l11861_c5c6468590_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b"
    global _linked_fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_100166____abd1cbcf6b = True
    with state._heap.frame(state, (local_t2p_l11855_fe588bbd2a_0, local_t2p_l11856_1c4d916d2a_1, local_t2p_l11857_908c3fc4d6_2, local_t2p_l11858_8ab75dfc13_3, local_t2p_l11859_07e76abb94_4, local_t2p_l11860_9db8fcbb00_5, local_t2p_l11861_c5c6468590_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l11856_1c4d916d2a_1.get()
                        local_t2p_l11862_2dab1c7c75_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l11862_2dab1c7c75_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l11862_2dab1c7c75_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "retainFactoryOccurrence"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l11863_6811891736_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l11863_6811891736_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l11862_2dab1c7c75_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l11863_6811891736_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l11864_a00b655ee3_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l11864_a00b655ee3_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l11864_a00b655ee3_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l11862_2dab1c7c75_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l11863_6811891736_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l11860_9db8fcbb00_5.get()
                            value_30 = _Cell(value_29)
                            value_31 = local_t2p_l11861_c5c6468590_6.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_30, value_32], 2)
                            local_t2p_l11865_de247496de_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l11865_de247496de_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_24, value_26, value_28, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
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

_linked_fn_resource_0_mjs_t2p_call_100374____e390599915 = False
def fn_resource_0_mjs_t2p_call_100374____e390599915(state, local_t2p_l11915_7d10cdb172_0, local_t2p_l11916_850623d321_1, local_t2p_l11917_ed0717a085_2, local_t2p_l11918_4fa955f2ea_3, local_t2p_l11919_0da79ae2e4_4, local_t2p_l11920_4bf224d202_5):
    "Generated function: fn_resource_0_mjs_t2p_call_100374____e390599915"
    global _linked_fn_resource_0_mjs_t2p_call_100374____e390599915, unit_ea6b3ecffbf5, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_100374____e390599915:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_100374____e390599915 = True
    with state._heap.frame(state, (local_t2p_l11915_7d10cdb172_0, local_t2p_l11916_850623d321_1, local_t2p_l11917_ed0717a085_2, local_t2p_l11918_4fa955f2ea_3, local_t2p_l11919_0da79ae2e4_4, local_t2p_l11920_4bf224d202_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11915_7d10cdb172_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11916_850623d321_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11920_4bf224d202_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11917_ed0717a085_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l11918_4fa955f2ea_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11920_4bf224d202_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_100374____407a42cd06(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_construct_107037____dbebd16019 = False
def fn_resource_0_mjs_t2p_construct_107037____dbebd16019(state, local_t2p_l12637_8b733d8b46_0, local_t2p_l12638_ddc2d2255b_1, local_t2p_l12639_9659a19380_2, local_t2p_l12640_0f98d3f9e6_3):
    "Generated function: fn_resource_0_mjs_t2p_construct_107037____dbebd16019"
    global _linked_fn_resource_0_mjs_t2p_construct_107037____dbebd16019, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_construct_107037____dbebd16019:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_construct_107037____dbebd16019 = True
    with state._heap.frame(state, (local_t2p_l12637_8b733d8b46_0, local_t2p_l12638_ddc2d2255b_1, local_t2p_l12639_9659a19380_2, local_t2p_l12640_0f98d3f9e6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l12637_8b733d8b46_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l12638_ddc2d2255b_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l12640_0f98d3f9e6_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a75de213592d.fn_resource_0_mjs_t2p_ctor_107037____2eec0a9f37(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_114616____e84723ea49 = False
def fn_resource_0_mjs_t2p_call_114616____e84723ea49(state, local_t2p_l13296_f11a560688_0, local_t2p_l13297_e53e726c57_1, local_t2p_l13298_9892dc5167_2, local_t2p_l13299_a31a5a8752_3, local_t2p_l13300_6440c245e9_4, local_t2p_l13301_550422856c_5):
    "Generated function: fn_resource_0_mjs_t2p_call_114616____e84723ea49"
    global _linked_fn_resource_0_mjs_t2p_call_114616____e84723ea49, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_114616____e84723ea49:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_114616____e84723ea49 = True
    with state._heap.frame(state, (local_t2p_l13296_f11a560688_0, local_t2p_l13297_e53e726c57_1, local_t2p_l13298_9892dc5167_2, local_t2p_l13299_a31a5a8752_3, local_t2p_l13300_6440c245e9_4, local_t2p_l13301_550422856c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l13296_f11a560688_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l13297_e53e726c57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l13301_550422856c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l13298_9892dc5167_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l13299_a31a5a8752_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_114616____2f5959e2bd(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_49629____86785bdd9c = False
def fn_resource_0_mjs_t2p_call_49629____86785bdd9c(state, local_t2p_l13735_6b8de23312_0, local_t2p_l13736_39dfc4ecbb_1, local_t2p_l13737_908e8a89fa_2, local_t2p_l13738_590915eb82_3, local_t2p_l13739_00ac707e6c_4):
    "Generated function: fn_resource_0_mjs_t2p_call_49629____86785bdd9c"
    global _linked_fn_resource_0_mjs_t2p_call_49629____86785bdd9c, unit_ad0ba3e4a0c1, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_call_49629____86785bdd9c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_call_49629____86785bdd9c = True
    with state._heap.frame(state, (local_t2p_l13735_6b8de23312_0, local_t2p_l13736_39dfc4ecbb_1, local_t2p_l13737_908e8a89fa_2, local_t2p_l13738_590915eb82_3, local_t2p_l13739_00ac707e6c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l13735_6b8de23312_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l13739_00ac707e6c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l13736_39dfc4ecbb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l13737_908e8a89fa_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l13739_00ac707e6c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101113____812f4b770f(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_49629____55c23652bd(state, value_7, value_9, value_11, value_13, value_18)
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
