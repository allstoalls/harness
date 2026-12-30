# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead = False
def fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead(state, local_t2p_l560_5d6fc149fa_0, local_t2p_l561_b018810c9d_1, local_t2p_l562_5ff29ab6b7_2, local_t2p_l563_4270d02cdb_3, local_t2p_l564_efa1141083_4, local_t2p_l565_579a05e406_5, local_t2p_l566_9f1d9cc683_6, local_t2p_l567_87123bd059_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead, unit_010ddc700f9b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead = True
    with state._heap.frame(state, (local_t2p_l560_5d6fc149fa_0, local_t2p_l561_b018810c9d_1, local_t2p_l562_5ff29ab6b7_2, local_t2p_l563_4270d02cdb_3, local_t2p_l564_efa1141083_4, local_t2p_l565_579a05e406_5, local_t2p_l566_9f1d9cc683_6, local_t2p_l567_87123bd059_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l560_5d6fc149fa_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l561_b018810c9d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l562_5ff29ab6b7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l563_4270d02cdb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l567_87123bd059_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l564_efa1141083_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l565_579a05e406_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l566_9f1d9cc683_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l567_87123bd059_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_32637____22d4bb7d8a(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd = False
def fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd(state, local_t2p_l612_762577214f_0, local_t2p_l613_d8b1291d46_1, local_t2p_l614_a15f3c9119_2, local_t2p_l615_35d3ad9da5_3, local_t2p_l616_95e6760c10_4, local_t2p_l617_d121c3d9aa_5, local_t2p_l618_d76d2823e2_6, local_t2p_l619_1075a75d17_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd, unit_b7330de0a65b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd = True
    with state._heap.frame(state, (local_t2p_l612_762577214f_0, local_t2p_l613_d8b1291d46_1, local_t2p_l614_a15f3c9119_2, local_t2p_l615_35d3ad9da5_3, local_t2p_l616_95e6760c10_4, local_t2p_l617_d121c3d9aa_5, local_t2p_l618_d76d2823e2_6, local_t2p_l619_1075a75d17_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l612_762577214f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l613_d8b1291d46_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l614_a15f3c9119_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l615_35d3ad9da5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l619_1075a75d17_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l616_95e6760c10_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l617_d121c3d9aa_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l618_d76d2823e2_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l619_1075a75d17_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_35507____310914503a(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4 = False
def fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e4a160effbf3, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3444____158f234dc4 = True
    with state._heap.frame(state, (local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("element")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l923_8eaca52f49_9 = value_9
                _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("handler")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l924_90476d8159_13 = value_13
                _roots.scopes[-1].append(local_t2p_l924_90476d8159_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l923_8eaca52f49_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l921_7b8cf40a5a_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("scrollElement")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l923_8eaca52f49_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                value_28 = not (value_27)
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                if value_32:
                    try:
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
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
                value_34 = local_t2p_l924_90476d8159_13
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("handler")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(0.0)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("()=>{cb({width:element.innerWidth,height:element.innerHeight})}")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l922_ec6882db8b_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l923_8eaca52f49_9
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_3530____a7d10d1ec9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        return value_45(value_48, value_50)
                    return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_3530____a7d10d1ec9, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_3530____a7d10d1ec9), (state, capture0, capture1,))
                value_51 = _roots.keep(value_45(value_42, value_44))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_36, value_37, value_38, value_39, value_40, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l924_90476d8159_13
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = _Vector([], 0)
                        local_t2p_l925_62f5dd8f2e_62 = _roots.bind(_Cell(value_62))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l925_62f5dd8f2e_62)
                    value_65 = value_64
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("handler")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_59, value_61, value_66, value_67, value_68)
                _stmt_stack[-1].append(value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_70 = local_t2p_l923_8eaca52f49_9
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l926_b296909323_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l926_b296909323_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "addEventListener"
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l927_7bd715d3ff_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l927_7bd715d3ff_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l926_b296909323_72
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l927_7bd715d3ff_79
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l928_9ea648a8e3_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l928_9ea648a8e3_85
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l926_b296909323_72
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l927_7bd715d3ff_79
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_93 = "resize"
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l924_90476d8159_13
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l917_2f1829726b_0.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _roots.keep(_Vector([value_95, value_99, value_103], 3))
                            local_t2p_l929_04d031ed53_104 = _roots.bind(_Cell(value_104))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_106 = _roots.keep(local_t2p_l929_04d031ed53_104)
                        value_107 = value_106
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = value_109
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = _Cell("")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(0.0)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("()=>{element.removeEventListener(`resize`,handler)}")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(False)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(True)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l923_8eaca52f49_9
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l924_90476d8159_13
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture1.get()
                        value_124 = _Cell(value_123)
                        return value_120(value_122, value_124)
                    return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f), (state, capture0, capture1,))
                value_125 = _roots.keep(value_120(value_117, value_119))
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_111, value_112, value_113, value_114, value_115, value_126)
                _stmt_stack[-1].append(value_127)
                _roots.operands[0].append(value_127)
                return value_127
            except (_Return, _Thrown) as _stmt_error:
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
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_128)
                return value_128
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70(state, local_t2p_l1055_c754651b30_0, local_t2p_l1056_07a6cac437_1, local_t2p_l1057_38a370793d_2, local_t2p_l1058_45c2ad1b1e_3, local_t2p_l1059_28710943fe_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4763____86d2dbba70 = True
    with state._heap.frame(state, (local_t2p_l1055_c754651b30_0, local_t2p_l1056_07a6cac437_1, local_t2p_l1057_38a370793d_2, local_t2p_l1058_45c2ad1b1e_3, local_t2p_l1059_28710943fe_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("horizontal")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1060_b52a25be5c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1060_b52a25be5c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("isRtl")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1061_5e89641294_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1061_5e89641294_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1055_c754651b30_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("options")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1062_6b4fc901c6_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1062_6b4fc901c6_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1060_b52a25be5c_8
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1062_6b4fc901c6_19
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("horizontal")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1061_5e89641294_12
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1062_6b4fc901c6_19
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("isRtl")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1060_b52a25be5c_8
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    value_43 = local_t2p_l1059_28710943fe_4.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell("scrollLeft")
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1061_5e89641294_12
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l1063_0832bcb60b_50 = value_50
                                    _roots.scopes[-1].append(local_t2p_l1063_0832bcb60b_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_52 = local_t2p_l1063_0832bcb60b_50
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                                if value_54:
                                    value_56 = 1.0
                                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_55 = value_59
                                else:
                                    value_60 = local_t2p_l1063_0832bcb60b_50
                                    value_55 = value_60
                                value_61 = _roots.keep(value_55)
                            local_t2p_l1064_86bb99a3f7_61 = value_61
                            _roots.scopes[-1].append(local_t2p_l1064_86bb99a3f7_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_63 = local_t2p_l1064_86bb99a3f7_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                        if value_65:
                            value_67 = local_t2p_l1064_86bb99a3f7_61
                            value_66 = value_67
                        else:
                            value_68 = 1.0
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                            _stmt_stack[-1].append(value_69)
                            value_66 = value_69
                        value_70 = _roots.keep(value_66)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_47, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_42 = value_72
                else:
                    value_73 = local_t2p_l1059_28710943fe_4.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell("scrollTop")
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_42 = value_76
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_77)
                return value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e = False
def fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e(state, local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1250_b33f2a40c3_2, local_t2p_l1251_5e5d7c8318_3, local_t2p_l1252_ccf57baf2e_4, local_t2p_l1253_e44fae6421_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e = True
    with state._heap.frame(state, (local_t2p_l1248_b638bb0326_0, local_t2p_l1249_20ebb28f4c_1, local_t2p_l1250_b33f2a40c3_2, local_t2p_l1251_5e5d7c8318_3, local_t2p_l1252_ccf57baf2e_4, local_t2p_l1253_e44fae6421_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1248_b638bb0326_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1249_20ebb28f4c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1253_e44fae6421_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1250_b33f2a40c3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1251_5e5d7c8318_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691 = False
def fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691(state, local_t2p_l2003_7af383778a_0, local_t2p_l2004_c38ca3cb0f_1, local_t2p_l2005_5e6587bdf0_2, local_t2p_l2006_4eeafad773_3, local_t2p_l2007_8fcd3faea7_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691 = True
    with state._heap.frame(state, (local_t2p_l2003_7af383778a_0, local_t2p_l2004_c38ca3cb0f_1, local_t2p_l2005_5e6587bdf0_2, local_t2p_l2006_4eeafad773_3, local_t2p_l2007_8fcd3faea7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2004_c38ca3cb0f_1.get()
                        local_t2p_l2008_5f870fe065_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2008_5f870fe065_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "_iosTouching"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l2009_f670b30780_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2009_f670b30780_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_11 = True
                            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                            local_t2p_l2010_212b194a15_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l2010_212b194a15_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l2008_5f870fe065_6
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l2009_f670b30780_9
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l2010_212b194a15_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l2010_212b194a15_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_25 = local_t2p_l2004_c38ca3cb0f_1.get()
                        local_t2p_l2011_a12269e2a2_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2011_a12269e2a2_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_27 = "_iosJustTouchEnded"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        local_t2p_l2012_bae27620fb_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l2012_bae27620fb_28)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_30 = False
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                            local_t2p_l2013_55024c2d40_31 = value_31
                            _roots.scopes[-1].append(local_t2p_l2013_55024c2d40_31)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l2011_a12269e2a2_25
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l2012_bae27620fb_28
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l2013_55024c2d40_31
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_34, value_36, value_38, value_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = local_t2p_l2013_55024c2d40_31
                        value_42 = value_41
                    value_43 = _roots.keep(value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = local_t2p_l2004_c38ca3cb0f_1.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("_iosTouchEndTimerId")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_48, value_50)
                        value_52 = not (value_51)
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2014_0259681da8_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2014_0259681da8_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l2014_0259681da8_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                    if value_58:
                        value_60 = local_t2p_l2004_c38ca3cb0f_1.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("targetWindow")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_64, value_66)
                        value_68 = not (value_67)
                        value_69 = value_68
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_59 = value_70
                    else:
                        value_71 = local_t2p_l2014_0259681da8_54
                        value_59 = value_71
                    value_72 = _roots.keep(value_59)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                if value_74:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_75 = local_t2p_l2004_c38ca3cb0f_1.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell("targetWindow")
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l2015_5f0ad967f0_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l2015_5f0ad967f0_78)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l2015_5f0ad967f0_78
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = "clearTimeout"
                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_81, value_84)
                                _stmt_stack[-1].append(value_85)
                                local_t2p_l2016_ca709060e8_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l2016_ca709060e8_85)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l2015_5f0ad967f0_78
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l2016_ca709060e8_85
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                                _stmt_stack[-1].append(value_91)
                                local_t2p_l2017_f3861869a8_91 = value_91
                                _roots.scopes[-1].append(local_t2p_l2017_f3861869a8_91)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = local_t2p_l2017_f3861869a8_91
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l2015_5f0ad967f0_78
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l2016_ca709060e8_85
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l2004_c38ca3cb0f_1.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("_iosTouchEndTimerId")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _roots.keep(_Vector([value_103], 1))
                                    local_t2p_l2018_b7ee36701f_104 = _roots.bind(_Cell(value_104))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_106 = _roots.keep(local_t2p_l2018_b7ee36701f_104)
                                value_107 = value_106
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_94, value_96, value_98, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = value_109
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_111 = local_t2p_l2004_c38ca3cb0f_1.get()
                                local_t2p_l2019_15fb981a03_111 = value_111
                                _roots.scopes[-1].append(local_t2p_l2019_15fb981a03_111)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_113 = "_iosTouchEndTimerId"
                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                                local_t2p_l2020_a4e788f130_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l2020_a4e788f130_114)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l2021_6c11494aa6_116 = value_116
                                    _roots.scopes[-1].append(local_t2p_l2021_6c11494aa6_116)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l2019_15fb981a03_111
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l2020_a4e788f130_114
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = local_t2p_l2021_6c11494aa6_116
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(True)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_119, value_121, value_123, value_124)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_126 = local_t2p_l2021_6c11494aa6_116
                                value_127 = value_126
                            value_128 = _roots.keep(value_127)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_129)
                return value_129
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b = False
def fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b(state, local_t2p_l2316_c84f0e425d_0, local_t2p_l2317_ae34ba79f8_1, local_t2p_l2318_98d28950ba_2, local_t2p_l2319_1924a1e5c4_3, local_t2p_l2320_6cf7db83e5_4, local_t2p_l2321_3677a5889c_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b, unit_4e31027b0653
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        _linked_fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b = True
    with state._heap.frame(state, (local_t2p_l2316_c84f0e425d_0, local_t2p_l2317_ae34ba79f8_1, local_t2p_l2318_98d28950ba_2, local_t2p_l2319_1924a1e5c4_3, local_t2p_l2320_6cf7db83e5_4, local_t2p_l2321_3677a5889c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2316_c84f0e425d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2317_ae34ba79f8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2321_3677a5889c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2318_98d28950ba_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2319_1924a1e5c4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b = False
def fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b(state, local_t2p_l2409_3809eed3a7_0, local_t2p_l2410_073e2042a6_1, local_t2p_l2411_6b69dab564_2, local_t2p_l2412_688feffcb4_3, local_t2p_l2413_9752f6d49a_4, local_t2p_l2414_3b0b36a685_5, local_t2p_l2415_94af04defd_6, local_t2p_l2416_b193d931da_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9e9201baafa1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_15750____47b42ad45b = True
    with state._heap.frame(state, (local_t2p_l2409_3809eed3a7_0, local_t2p_l2410_073e2042a6_1, local_t2p_l2411_6b69dab564_2, local_t2p_l2412_688feffcb4_3, local_t2p_l2413_9752f6d49a_4, local_t2p_l2414_3b0b36a685_5, local_t2p_l2415_94af04defd_6, local_t2p_l2416_b193d931da_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2415_94af04defd_6.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2417_81cac4db57_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2417_81cac4db57_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2417_81cac4db57_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("count")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2418_b1236133c1_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2417_81cac4db57_11
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("paddingStart")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l2419_b020fd77bd_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2417_81cac4db57_11
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("scrollMargin")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l2420_5f8d40f5de_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2417_81cac4db57_11
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("getItemKey")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l2421_01107d367e_31 = _roots.bind(_Cell(value_31))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2417_81cac4db57_11
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("enabled")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l2422_d11a2ed80d_36 = value_36
                _roots.scopes[-1].append(local_t2p_l2422_d11a2ed80d_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l2417_81cac4db57_11
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("lanes")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l2423_81d544b1c5_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l2417_81cac4db57_11
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("laneAssignmentMode")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l2424_712b84b5cb_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l2417_81cac4db57_11
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("gap")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l2425_df8ff3e925_51 = _roots.bind(_Cell(value_51))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = _Cell("itemSizeCache")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l2426_d559016a14_55 = _roots.bind(_Cell(value_55))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = _Cell("min")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l2427_473be28c5c_59 = _roots.bind(_Cell(value_59))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = _Cell("measurements")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(False)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l2428_80b17c7690_63 = _roots.bind(_Cell(value_63))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = _Cell("laneLastIndex")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l2429_f0a598bf9f_67 = _roots.bind(_Cell(value_67))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = _Cell("laneEnds")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(False)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l2430_32489bd4f0_71 = _roots.bind(_Cell(value_71))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = _Cell("filledLanes")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l2431_5391f508e6_75 = _roots.bind(_Cell(value_75))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l2426_d559016a14_55.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l2410_073e2042a6_1.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("itemSizeCache")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2422_d11a2ed80d_36
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_86)
                value_88 = not (value_87)
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                if value_92:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_93 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2432_aefe558300_93 = value_93
                                _roots.scopes[-1].append(local_t2p_l2432_aefe558300_93)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_95 = "measurementsCache"
                                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                local_t2p_l2433_d9b92b555e_96 = value_96
                                _roots.scopes[-1].append(local_t2p_l2433_d9b92b555e_96)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_98 = _Vector([], 0)
                                            local_t2p_l2434_8b4f865e85_98 = _roots.bind(_Cell(value_98))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_100 = _roots.keep(local_t2p_l2434_8b4f865e85_98)
                                        value_101 = value_100
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    local_t2p_l2435_e2d637ac33_103 = value_103
                                    _roots.scopes[-1].append(local_t2p_l2435_e2d637ac33_103)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l2432_aefe558300_93
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l2433_d9b92b555e_96
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l2435_e2d637ac33_103
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(True)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_113 = local_t2p_l2435_e2d637ac33_103
                                value_114 = value_113
                            value_115 = _roots.keep(value_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_116 = local_t2p_l2410_073e2042a6_1.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell("itemSizeCache")
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                _stmt_stack[-1].append(value_119)
                                local_t2p_l2436_95b0ca7cbf_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l2436_95b0ca7cbf_119)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l2436_95b0ca7cbf_119
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = "clear"
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_122, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l2437_5a2191b9b0_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l2437_5a2191b9b0_126)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l2436_95b0ca7cbf_119
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = local_t2p_l2437_5a2191b9b0_126
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_129, value_131)
                                _stmt_stack[-1].append(value_132)
                                local_t2p_l2438_489e55d1fb_132 = value_132
                                _roots.scopes[-1].append(local_t2p_l2438_489e55d1fb_132)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_134 = local_t2p_l2438_489e55d1fb_132
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l2436_95b0ca7cbf_119
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l2437_5a2191b9b0_126
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            with _roots.heap.scope_context:
                                try:
                                    value_140 = _Vector([], 0)
                                    local_t2p_l2439_76ef112ef2_140 = _roots.bind(_Cell(value_140))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_142 = _roots.keep(local_t2p_l2439_76ef112ef2_140)
                                value_143 = value_142
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_135, value_137, value_139, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = value_145
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_147 = local_t2p_l2410_073e2042a6_1.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell("laneAssignments")
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_148, value_149)
                                _stmt_stack[-1].append(value_150)
                                local_t2p_l2440_51d05a4ade_150 = value_150
                                _roots.scopes[-1].append(local_t2p_l2440_51d05a4ade_150)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_152 = local_t2p_l2440_51d05a4ade_150
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = "clear"
                                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_153, value_156)
                                _stmt_stack[-1].append(value_157)
                                local_t2p_l2441_ef1319cc27_157 = value_157
                                _roots.scopes[-1].append(local_t2p_l2441_ef1319cc27_157)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l2440_51d05a4ade_150
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = local_t2p_l2441_ef1319cc27_157
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_160, value_162)
                                _stmt_stack[-1].append(value_163)
                                local_t2p_l2442_d1de26613c_163 = value_163
                                _roots.scopes[-1].append(local_t2p_l2442_d1de26613c_163)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_165 = local_t2p_l2442_d1de26613c_163
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l2440_51d05a4ade_150
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l2441_ef1319cc27_157
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            with _roots.heap.scope_context:
                                try:
                                    value_171 = _Vector([], 0)
                                    local_t2p_l2443_fea6db5a37_171 = _roots.bind(_Cell(value_171))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_173 = _roots.keep(local_t2p_l2443_fea6db5a37_171)
                                value_174 = value_173
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_166, value_168, value_170, value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = value_176
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_178 = _Vector([], 0)
                                local_t2p_l2444_e63c9e0969_178 = _roots.bind(_Cell(value_178))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_180 = _roots.keep(local_t2p_l2444_e63c9e0969_178)
                            value_181 = value_180
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_182)
                        _stmt_stack[-1].append(value_183)
                        raise _Return(value_183)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_184 = local_t2p_l2410_073e2042a6_1.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("laneAssignments")
                _stmt_stack[-1].append(value_186)
                value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("size")
                _stmt_stack[-1].append(value_189)
                value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_188, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l2418_b1236133c1_16.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("Gt")
                _stmt_stack[-1].append(value_194)
                value_195 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_191, value_193, value_194)
                value_196 = value_195
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_196,))
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_198)
                if value_199:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_200 = local_t2p_l2410_073e2042a6_1.get()
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = _Cell(value_200)
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = _Cell("laneAssignments")
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_201, value_202)
                                        _stmt_stack[-1].append(value_203)
                                        local_t2p_l2445_cfae4eb089_203 = value_203
                                        _roots.scopes[-1].append(local_t2p_l2445_cfae4eb089_203)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_205 = local_t2p_l2445_cfae4eb089_203
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = "keys"
                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_206, value_209)
                                        _stmt_stack[-1].append(value_210)
                                        local_t2p_l2446_64ab0a8afa_210 = value_210
                                        _roots.scopes[-1].append(local_t2p_l2446_64ab0a8afa_210)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_212 = local_t2p_l2445_cfae4eb089_203
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = local_t2p_l2446_64ab0a8afa_210
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_213, value_215)
                                        _stmt_stack[-1].append(value_216)
                                        local_t2p_l2447_a7ea26a893_216 = value_216
                                        _roots.scopes[-1].append(local_t2p_l2447_a7ea26a893_216)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_218 = local_t2p_l2447_a7ea26a893_216
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = local_t2p_l2445_cfae4eb089_203
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = local_t2p_l2446_64ab0a8afa_210
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_224 = _Vector([], 0)
                                            local_t2p_l2448_150f760444_224 = _roots.bind(_Cell(value_224))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_226 = _roots.keep(local_t2p_l2448_150f760444_224)
                                        value_227 = value_226
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_219, value_221, value_223, value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = value_229
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_231)
                                _stmt_stack[-1].append(value_232)
                                local_t2p_l2449_b8a9244297_232 = _roots.bind(_Cell(value_232))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_234 = local_t2p_l2449_b8a9244297_232.get()
                                _stmt_stack[-1].append(value_234)
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = _Cell(0.0)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_235, value_236)
                                local_t2p_l2450_94a4688321_237 = value_237
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_239 = None
                                try:
                                    try:
                                        def value_241():
                                            nonlocal local_t2p_l2450_94a4688321_237
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_242 = local_t2p_l2450_94a4688321_237
                                                        value_243 = value_242 >= 0.0
                                                        value_244 = value_243
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_244:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_245 = local_t2p_l2449_b8a9244297_232.get()
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = _Cell(value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = local_t2p_l2450_94a4688321_237
                                                                value_248 = _Cell(value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_246, value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                local_t2p_l2451_e67bed8ef2_249 = value_249
                                                                _roots.scopes[-1].append(local_t2p_l2451_e67bed8ef2_249)
                                                            with _roots.heap.statement_context:
                                                                value_251 = local_t2p_l2451_e67bed8ef2_249
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = local_t2p_l2418_b1236133c1_16.get()
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell("Ge")
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_252, value_254, value_255)
                                                                value_257 = value_256
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                                                                if value_260:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_261 = local_t2p_l2410_073e2042a6_1.get()
                                                                                _stmt_stack[-1].append(value_261)
                                                                                value_262 = _Cell(value_261)
                                                                                _stmt_stack[-1].append(value_262)
                                                                                value_263 = _Cell("laneAssignments")
                                                                                _stmt_stack[-1].append(value_263)
                                                                                value_264 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_262, value_263)
                                                                                _stmt_stack[-1].append(value_264)
                                                                                local_t2p_l2452_101c308f0b_264 = value_264
                                                                                _roots.scopes[-1].append(local_t2p_l2452_101c308f0b_264)
                                                                            with _roots.heap.statement_context:
                                                                                value_266 = local_t2p_l2452_101c308f0b_264
                                                                                value_267 = _Cell(value_266)
                                                                                _stmt_stack[-1].append(value_267)
                                                                                value_268 = "delete"
                                                                                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                                                                _stmt_stack[-1].append(value_269)
                                                                                value_270 = _Cell(value_269)
                                                                                _stmt_stack[-1].append(value_270)
                                                                                value_271 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_267, value_270)
                                                                                _stmt_stack[-1].append(value_271)
                                                                                local_t2p_l2453_b3eef3dbe4_271 = value_271
                                                                                _roots.scopes[-1].append(local_t2p_l2453_b3eef3dbe4_271)
                                                                            with _roots.heap.statement_context:
                                                                                value_273 = local_t2p_l2452_101c308f0b_264
                                                                                value_274 = _Cell(value_273)
                                                                                _stmt_stack[-1].append(value_274)
                                                                                value_275 = local_t2p_l2453_b3eef3dbe4_271
                                                                                value_276 = _Cell(value_275)
                                                                                _stmt_stack[-1].append(value_276)
                                                                                value_277 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_274, value_276)
                                                                                _stmt_stack[-1].append(value_277)
                                                                                local_t2p_l2454_9eb3b13c12_277 = value_277
                                                                                _roots.scopes[-1].append(local_t2p_l2454_9eb3b13c12_277)
                                                                            value_279 = local_t2p_l2454_9eb3b13c12_277
                                                                            value_280 = _Cell(value_279)
                                                                            _stmt_stack[-1].append(value_280)
                                                                            value_281 = local_t2p_l2452_101c308f0b_264
                                                                            value_282 = _Cell(value_281)
                                                                            _stmt_stack[-1].append(value_282)
                                                                            value_283 = local_t2p_l2453_b3eef3dbe4_271
                                                                            value_284 = _Cell(value_283)
                                                                            _stmt_stack[-1].append(value_284)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_285 = local_t2p_l2451_e67bed8ef2_249
                                                                                    value_286 = _Cell(value_285)
                                                                                    value_287 = _Vector([value_286], 1)
                                                                                    local_t2p_l2455_fb9c441385_287 = _roots.bind(_Cell(value_287))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_289 = _roots.keep(local_t2p_l2455_fb9c441385_287)
                                                                                value_290 = value_289
                                                                            value_291 = _Cell(value_290)
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_280, value_282, value_284, value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = value_292
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_294 = local_t2p_l2449_b8a9244297_232.get()
                                                            _stmt_stack[-1].append(value_294)
                                                            value_295 = _Cell(value_294)
                                                            _stmt_stack[-1].append(value_295)
                                                            value_296 = local_t2p_l2450_94a4688321_237
                                                            value_297 = value_296 + 1.0
                                                            value_298 = _Cell(value_297)
                                                            _stmt_stack[-1].append(value_298)
                                                            value_299 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_295, value_298)
                                                            local_t2p_l2450_94a4688321_237 = value_299
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_241()
                                    except _Thrown as value_240:
                                        if value_240.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l2456_4cc45a7726_299 = _roots.bind(_Cell(value_240.value))
                                                with _roots.heap.statement_context:
                                                    value_301 = None
                                                    try:
                                                        try:
                                                            def value_303():
                                                                nonlocal local_t2p_l2450_94a4688321_237
                                                                with _roots.heap.statement_context:
                                                                    value_304 = local_t2p_l2449_b8a9244297_232.get()
                                                                    _stmt_stack[-1].append(value_304)
                                                                    value_305 = _Cell(value_304)
                                                                    _stmt_stack[-1].append(value_305)
                                                                    value_306 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_305)
                                                            value_303()
                                                        except _Thrown as value_302:
                                                            if value_302.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l2457_9f6f6f6ea3_306 = _roots.bind(_Cell(value_302.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_302:
                                                        value_301 = value_302
                                                    if not isinstance(value_301, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_301):
                                                                pass
                                                        except BaseException as value_302:
                                                            value_301 = value_302
                                                    if value_301 is not None:
                                                        raise value_301
                                                _stmt_stack.append([])
                                                try:
                                                    value_308 = local_t2p_l2456_4cc45a7726_299.get()
                                                    _stmt_stack[-1].append(value_308)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_308, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_240:
                                    value_239 = value_240
                                if not isinstance(value_239, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_239):
                                            def value_309():
                                                nonlocal local_t2p_l2450_94a4688321_237
                                                _stmt_stack.append([])
                                                try:
                                                    value_310 = local_t2p_l2449_b8a9244297_232.get()
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = _Cell(value_310)
                                                    _stmt_stack[-1].append(value_311)
                                                    value_312 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_311)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_309()
                                    except BaseException as value_240:
                                        value_239 = value_240
                                if value_239 is not None:
                                    raise value_239
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_313 = local_t2p_l2410_073e2042a6_1.get()
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell("lanesChangedFlag")
                _stmt_stack[-1].append(value_315)
                value_316 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_314, value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_317)
                if value_318:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_319 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2458_3038aeeae7_319 = value_319
                                _roots.scopes[-1].append(local_t2p_l2458_3038aeeae7_319)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_321 = "lanesChangedFlag"
                                value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                local_t2p_l2459_fbdadc2596_322 = value_322
                                _roots.scopes[-1].append(local_t2p_l2459_fbdadc2596_322)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_324 = False
                                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_324,))
                                    local_t2p_l2460_906edaa89e_325 = value_325
                                    _roots.scopes[-1].append(local_t2p_l2460_906edaa89e_325)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_327 = local_t2p_l2458_3038aeeae7_319
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = local_t2p_l2459_fbdadc2596_322
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = local_t2p_l2460_906edaa89e_325
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell(True)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_328, value_330, value_332, value_333)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_335 = local_t2p_l2460_906edaa89e_325
                                value_336 = value_335
                            value_337 = _roots.keep(value_336)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_338 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2461_abb745b547_338 = value_338
                                _roots.scopes[-1].append(local_t2p_l2461_abb745b547_338)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_340 = "lanesSettling"
                                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                                local_t2p_l2462_b2c53a0912_341 = value_341
                                _roots.scopes[-1].append(local_t2p_l2462_b2c53a0912_341)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_343 = True
                                    value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_343,))
                                    local_t2p_l2463_2848b3f9ca_344 = value_344
                                    _roots.scopes[-1].append(local_t2p_l2463_2848b3f9ca_344)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_346 = local_t2p_l2461_abb745b547_338
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = local_t2p_l2462_b2c53a0912_341
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = local_t2p_l2463_2848b3f9ca_344
                                    value_351 = _Cell(value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(True)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_347, value_349, value_351, value_352)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_354 = local_t2p_l2463_2848b3f9ca_344
                                value_355 = value_354
                            value_356 = _roots.keep(value_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_357 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2464_84c289acfe_357 = value_357
                                _roots.scopes[-1].append(local_t2p_l2464_84c289acfe_357)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_359 = "measurementsCache"
                                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                                local_t2p_l2465_780bb27ad6_360 = value_360
                                _roots.scopes[-1].append(local_t2p_l2465_780bb27ad6_360)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_362 = _Vector([], 0)
                                            local_t2p_l2466_3e6af022c2_362 = _roots.bind(_Cell(value_362))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_364 = _roots.keep(local_t2p_l2466_3e6af022c2_362)
                                        value_365 = value_364
                                    value_366 = _Cell(value_365)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_366)
                                    _stmt_stack[-1].append(value_367)
                                    local_t2p_l2467_37015ba4b4_367 = value_367
                                    _roots.scopes[-1].append(local_t2p_l2467_37015ba4b4_367)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_369 = local_t2p_l2464_84c289acfe_357
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = local_t2p_l2465_780bb27ad6_360
                                    value_372 = _Cell(value_371)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = local_t2p_l2467_37015ba4b4_367
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = _Cell(True)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_370, value_372, value_374, value_375)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_377 = local_t2p_l2467_37015ba4b4_367
                                value_378 = value_377
                            value_379 = _roots.keep(value_378)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_380 = local_t2p_l2410_073e2042a6_1.get()
                                _stmt_stack[-1].append(value_380)
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = _Cell("itemSizeCache")
                                _stmt_stack[-1].append(value_382)
                                value_383 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_381, value_382)
                                _stmt_stack[-1].append(value_383)
                                local_t2p_l2468_49bea95f7b_383 = value_383
                                _roots.scopes[-1].append(local_t2p_l2468_49bea95f7b_383)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_385 = local_t2p_l2468_49bea95f7b_383
                                value_386 = _Cell(value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = "clear"
                                value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                                _stmt_stack[-1].append(value_388)
                                value_389 = _Cell(value_388)
                                _stmt_stack[-1].append(value_389)
                                value_390 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_386, value_389)
                                _stmt_stack[-1].append(value_390)
                                local_t2p_l2469_0abe71dbcf_390 = value_390
                                _roots.scopes[-1].append(local_t2p_l2469_0abe71dbcf_390)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_392 = local_t2p_l2468_49bea95f7b_383
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                value_394 = local_t2p_l2469_0abe71dbcf_390
                                value_395 = _Cell(value_394)
                                _stmt_stack[-1].append(value_395)
                                value_396 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_393, value_395)
                                _stmt_stack[-1].append(value_396)
                                local_t2p_l2470_7d04291b05_396 = value_396
                                _roots.scopes[-1].append(local_t2p_l2470_7d04291b05_396)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_398 = local_t2p_l2470_7d04291b05_396
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = local_t2p_l2468_49bea95f7b_383
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            value_402 = local_t2p_l2469_0abe71dbcf_390
                            value_403 = _Cell(value_402)
                            _stmt_stack[-1].append(value_403)
                            with _roots.heap.scope_context:
                                try:
                                    value_404 = _Vector([], 0)
                                    local_t2p_l2471_eb2834472f_404 = _roots.bind(_Cell(value_404))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_406 = _roots.keep(local_t2p_l2471_eb2834472f_404)
                                value_407 = value_406
                            value_408 = _Cell(value_407)
                            _stmt_stack[-1].append(value_408)
                            value_409 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_399, value_401, value_403, value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = value_409
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_411 = local_t2p_l2410_073e2042a6_1.get()
                                _stmt_stack[-1].append(value_411)
                                value_412 = _Cell(value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = _Cell("laneAssignments")
                                _stmt_stack[-1].append(value_413)
                                value_414 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_412, value_413)
                                _stmt_stack[-1].append(value_414)
                                local_t2p_l2472_1dd63f55ca_414 = value_414
                                _roots.scopes[-1].append(local_t2p_l2472_1dd63f55ca_414)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_416 = local_t2p_l2472_1dd63f55ca_414
                                value_417 = _Cell(value_416)
                                _stmt_stack[-1].append(value_417)
                                value_418 = "clear"
                                value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                                _stmt_stack[-1].append(value_419)
                                value_420 = _Cell(value_419)
                                _stmt_stack[-1].append(value_420)
                                value_421 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_417, value_420)
                                _stmt_stack[-1].append(value_421)
                                local_t2p_l2473_648257109e_421 = value_421
                                _roots.scopes[-1].append(local_t2p_l2473_648257109e_421)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_423 = local_t2p_l2472_1dd63f55ca_414
                                value_424 = _Cell(value_423)
                                _stmt_stack[-1].append(value_424)
                                value_425 = local_t2p_l2473_648257109e_421
                                value_426 = _Cell(value_425)
                                _stmt_stack[-1].append(value_426)
                                value_427 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_424, value_426)
                                _stmt_stack[-1].append(value_427)
                                local_t2p_l2474_9d82f96cae_427 = value_427
                                _roots.scopes[-1].append(local_t2p_l2474_9d82f96cae_427)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_429 = local_t2p_l2474_9d82f96cae_427
                            value_430 = _Cell(value_429)
                            _stmt_stack[-1].append(value_430)
                            value_431 = local_t2p_l2472_1dd63f55ca_414
                            value_432 = _Cell(value_431)
                            _stmt_stack[-1].append(value_432)
                            value_433 = local_t2p_l2473_648257109e_421
                            value_434 = _Cell(value_433)
                            _stmt_stack[-1].append(value_434)
                            with _roots.heap.scope_context:
                                try:
                                    value_435 = _Vector([], 0)
                                    local_t2p_l2475_4c16e8c6e2_435 = _roots.bind(_Cell(value_435))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_437 = _roots.keep(local_t2p_l2475_4c16e8c6e2_435)
                                value_438 = value_437
                            value_439 = _Cell(value_438)
                            _stmt_stack[-1].append(value_439)
                            value_440 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_430, value_432, value_434, value_439)
                            _stmt_stack[-1].append(value_440)
                            value_441 = value_440
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_442 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2476_09940a1f15_442 = value_442
                                _roots.scopes[-1].append(local_t2p_l2476_09940a1f15_442)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_444 = "pendingMin"
                                value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_444,))
                                local_t2p_l2477_e40d9d8c69_445 = value_445
                                _roots.scopes[-1].append(local_t2p_l2477_e40d9d8c69_445)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l2478_b2fda79303_447 = value_447
                                    _roots.scopes[-1].append(local_t2p_l2478_b2fda79303_447)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_449 = local_t2p_l2476_09940a1f15_442
                                    value_450 = _Cell(value_449)
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = local_t2p_l2477_e40d9d8c69_445
                                    value_452 = _Cell(value_451)
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = local_t2p_l2478_b2fda79303_447
                                    value_454 = _Cell(value_453)
                                    _stmt_stack[-1].append(value_454)
                                    value_455 = _Cell(True)
                                    _stmt_stack[-1].append(value_455)
                                    value_456 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_450, value_452, value_454, value_455)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_457 = local_t2p_l2478_b2fda79303_447
                                value_458 = value_457
                            value_459 = _roots.keep(value_458)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_460 = local_t2p_l2410_073e2042a6_1.get()
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell("measurementsCache")
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_461, value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = _Cell("length")
                        _stmt_stack[-1].append(value_465)
                        value_466 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_464, value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = 0.0
                        value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_468,))
                        _stmt_stack[-1].append(value_469)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_467, value_470)
                        value_472 = value_471
                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_472,))
                        _stmt_stack[-1].append(value_473)
                        local_t2p_l2479_deeb509f92_473 = value_473
                        _roots.scopes[-1].append(local_t2p_l2479_deeb509f92_473)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_475 = local_t2p_l2479_deeb509f92_473
                    value_476 = _Cell(value_475)
                    _stmt_stack[-1].append(value_476)
                    value_477 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_476)
                    if value_477:
                        value_479 = local_t2p_l2410_073e2042a6_1.get()
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell("lanesSettling")
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_480, value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_483)
                        value_485 = not (value_484)
                        value_486 = value_485
                        value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_486,))
                        _stmt_stack[-1].append(value_487)
                        value_478 = value_487
                    else:
                        value_488 = local_t2p_l2479_deeb509f92_473
                        value_478 = value_488
                    value_489 = _roots.keep(value_478)
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_490)
                if value_491:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_492 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2480_39ca7350e3_492 = value_492
                                _roots.scopes[-1].append(local_t2p_l2480_39ca7350e3_492)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_494 = "measurementsCache"
                                value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_494,))
                                local_t2p_l2481_fb58b9ced0_495 = value_495
                                _roots.scopes[-1].append(local_t2p_l2481_fb58b9ced0_495)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_497 = local_t2p_l2410_073e2042a6_1.get()
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = _Cell(value_497)
                                    _stmt_stack[-1].append(value_498)
                                    value_499 = _Cell("options")
                                    _stmt_stack[-1].append(value_499)
                                    value_500 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_498, value_499)
                                    _stmt_stack[-1].append(value_500)
                                    value_501 = _Cell(value_500)
                                    _stmt_stack[-1].append(value_501)
                                    value_502 = _Cell("initialMeasurementsCache")
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_501, value_502)
                                    _stmt_stack[-1].append(value_503)
                                    local_t2p_l2482_0eba94ae0f_503 = value_503
                                    _roots.scopes[-1].append(local_t2p_l2482_0eba94ae0f_503)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_505 = local_t2p_l2480_39ca7350e3_492
                                    value_506 = _Cell(value_505)
                                    _stmt_stack[-1].append(value_506)
                                    value_507 = local_t2p_l2481_fb58b9ced0_495
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = local_t2p_l2482_0eba94ae0f_503
                                    value_510 = _Cell(value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = _Cell(True)
                                    _stmt_stack[-1].append(value_511)
                                    value_512 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_506, value_508, value_510, value_511)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_513 = local_t2p_l2482_0eba94ae0f_503
                                value_514 = value_513
                            value_515 = _roots.keep(value_514)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_516 = local_t2p_l2410_073e2042a6_1.get()
                                _stmt_stack[-1].append(value_516)
                                value_517 = _Cell(value_516)
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell("measurementsCache")
                                _stmt_stack[-1].append(value_518)
                                value_519 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_517, value_518)
                                _stmt_stack[-1].append(value_519)
                                local_t2p_l2483_0218ec63cd_519 = value_519
                                _roots.scopes[-1].append(local_t2p_l2483_0218ec63cd_519)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_521 = local_t2p_l2483_0218ec63cd_519
                                value_522 = _Cell(value_521)
                                _stmt_stack[-1].append(value_522)
                                value_523 = "forEach"
                                value_524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_523,))
                                _stmt_stack[-1].append(value_524)
                                value_525 = _Cell(value_524)
                                _stmt_stack[-1].append(value_525)
                                value_526 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_522, value_525)
                                _stmt_stack[-1].append(value_526)
                                local_t2p_l2484_685fbd6362_526 = value_526
                                _roots.scopes[-1].append(local_t2p_l2484_685fbd6362_526)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_528 = local_t2p_l2483_0218ec63cd_519
                                value_529 = _Cell(value_528)
                                _stmt_stack[-1].append(value_529)
                                value_530 = local_t2p_l2484_685fbd6362_526
                                value_531 = _Cell(value_530)
                                _stmt_stack[-1].append(value_531)
                                value_532 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_529, value_531)
                                _stmt_stack[-1].append(value_532)
                                local_t2p_l2485_7e5f9709db_532 = value_532
                                _roots.scopes[-1].append(local_t2p_l2485_7e5f9709db_532)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_534 = local_t2p_l2485_7e5f9709db_532
                            value_535 = _Cell(value_534)
                            _stmt_stack[-1].append(value_535)
                            value_536 = local_t2p_l2483_0218ec63cd_519
                            value_537 = _Cell(value_536)
                            _stmt_stack[-1].append(value_537)
                            value_538 = local_t2p_l2484_685fbd6362_526
                            value_539 = _Cell(value_538)
                            _stmt_stack[-1].append(value_539)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_540 = _Cell("")
                                    _stmt_stack[-1].append(value_540)
                                    value_541 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_541)
                                    value_542 = _Cell("item=>{this.itemSizeCache.set(item.key,item.size)}")
                                    _stmt_stack[-1].append(value_542)
                                    value_543 = _Cell(False)
                                    _stmt_stack[-1].append(value_543)
                                    value_544 = _Cell(True)
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = local_t2p_l2409_3809eed3a7_0.get()
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = _Cell(value_545)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = local_t2p_l2410_073e2042a6_1.get()
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = _Cell(value_547)
                                    _stmt_stack[-1].append(value_548)
                                    def value_549(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_550 = capture0.get()
                                            value_551 = _Cell(value_550)
                                            value_552 = capture1.get()
                                            value_553 = _storage._copy_e18b50ad06c684(value_552, True)
                                            value_554 = _Cell(value_553)
                                            return value_549(value_551, value_554)
                                        return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_16467___0bdf4f0f6b), (state, capture0, capture1,))
                                    value_555 = _roots.keep(value_549(value_546, value_548))
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_540, value_541, value_542, value_543, value_544, value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = _roots.keep(_Vector([value_558], 1))
                                    local_t2p_l2486_f5e8b2ce39_559 = _roots.bind(_Cell(value_559))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_561 = _roots.keep(local_t2p_l2486_f5e8b2ce39_559)
                                value_562 = value_561
                            value_563 = _Cell(value_562)
                            _stmt_stack[-1].append(value_563)
                            value_564 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_535, value_537, value_539, value_563)
                            _stmt_stack[-1].append(value_564)
                            value_565 = value_564
                    except (_Return, _Thrown) as _stmt_error:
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
                value_566 = local_t2p_l2427_473be28c5c_59.get()
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                value_568 = local_t2p_l2410_073e2042a6_1.get()
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell("lanesSettling")
                _stmt_stack[-1].append(value_570)
                value_571 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_569, value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_572)
                if value_573:
                    value_575 = 0.0
                    value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_575,))
                    _stmt_stack[-1].append(value_576)
                    value_574 = value_576
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_577 = local_t2p_l2410_073e2042a6_1.get()
                            _stmt_stack[-1].append(value_577)
                            value_578 = _Cell(value_577)
                            _stmt_stack[-1].append(value_578)
                            value_579 = _Cell("pendingMin")
                            _stmt_stack[-1].append(value_579)
                            value_580 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_578, value_579)
                            _stmt_stack[-1].append(value_580)
                            local_t2p_l2487_86a6c07906_580 = value_580
                            _roots.scopes[-1].append(local_t2p_l2487_86a6c07906_580)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_582 = local_t2p_l2487_86a6c07906_580
                        value_583 = value_582.tag
                        value_584 = value_583 == 0
                        value_585 = value_584
                        if not value_584:
                            value_586 = local_t2p_l2487_86a6c07906_580
                            value_587 = value_586.tag
                            value_588 = value_587 == 1
                            value_585 = value_588
                        if value_585:
                            value_590 = 0.0
                            value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_590,))
                            _stmt_stack[-1].append(value_591)
                            value_589 = value_591
                        else:
                            value_592 = local_t2p_l2487_86a6c07906_580
                            value_589 = value_592
                        value_593 = _roots.keep(value_589)
                    value_574 = value_593
                value_594 = _Cell(value_574)
                _stmt_stack[-1].append(value_594)
                value_595 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_567, value_594)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_596 = local_t2p_l2410_073e2042a6_1.get()
                        local_t2p_l2488_bd340704ae_596 = value_596
                        _roots.scopes[-1].append(local_t2p_l2488_bd340704ae_596)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_598 = "pendingMin"
                        value_599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_598,))
                        local_t2p_l2489_cb340ed380_599 = value_599
                        _roots.scopes[-1].append(local_t2p_l2489_cb340ed380_599)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l2490_26289bbcad_601 = value_601
                            _roots.scopes[-1].append(local_t2p_l2490_26289bbcad_601)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_603 = local_t2p_l2488_bd340704ae_596
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l2489_cb340ed380_599
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            value_607 = local_t2p_l2490_26289bbcad_601
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            value_609 = _Cell(True)
                            _stmt_stack[-1].append(value_609)
                            value_610 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_604, value_606, value_608, value_609)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_611 = local_t2p_l2490_26289bbcad_601
                        value_612 = value_611
                    value_613 = _roots.keep(value_612)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_614 = local_t2p_l2410_073e2042a6_1.get()
                        _stmt_stack[-1].append(value_614)
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        value_616 = _Cell("lanesSettling")
                        _stmt_stack[-1].append(value_616)
                        value_617 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_615, value_616)
                        _stmt_stack[-1].append(value_617)
                        local_t2p_l2491_5427362200_617 = value_617
                        _roots.scopes[-1].append(local_t2p_l2491_5427362200_617)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_619 = local_t2p_l2491_5427362200_617
                    value_620 = _Cell(value_619)
                    _stmt_stack[-1].append(value_620)
                    value_621 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_620)
                    if value_621:
                        value_623 = local_t2p_l2410_073e2042a6_1.get()
                        _stmt_stack[-1].append(value_623)
                        value_624 = _Cell(value_623)
                        _stmt_stack[-1].append(value_624)
                        value_625 = _Cell("measurementsCache")
                        _stmt_stack[-1].append(value_625)
                        value_626 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_624, value_625)
                        _stmt_stack[-1].append(value_626)
                        value_627 = _Cell(value_626)
                        _stmt_stack[-1].append(value_627)
                        value_628 = _Cell("length")
                        _stmt_stack[-1].append(value_628)
                        value_629 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_627, value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = local_t2p_l2418_b1236133c1_16.get()
                        _stmt_stack[-1].append(value_631)
                        value_632 = _Cell(value_631)
                        _stmt_stack[-1].append(value_632)
                        value_633 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_630, value_632)
                        value_634 = value_633
                        value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_634,))
                        _stmt_stack[-1].append(value_635)
                        value_622 = value_635
                    else:
                        value_636 = local_t2p_l2491_5427362200_617
                        value_622 = value_636
                    value_637 = _roots.keep(value_622)
                value_638 = _Cell(value_637)
                _stmt_stack[-1].append(value_638)
                value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_638)
                if value_639:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_640 = local_t2p_l2410_073e2042a6_1.get()
                                local_t2p_l2492_b9faeb7ac9_640 = value_640
                                _roots.scopes[-1].append(local_t2p_l2492_b9faeb7ac9_640)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_642 = "lanesSettling"
                                value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_642,))
                                local_t2p_l2493_7c5d8d9b30_643 = value_643
                                _roots.scopes[-1].append(local_t2p_l2493_7c5d8d9b30_643)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_645 = False
                                    value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_645,))
                                    local_t2p_l2494_0722de456a_646 = value_646
                                    _roots.scopes[-1].append(local_t2p_l2494_0722de456a_646)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_648 = local_t2p_l2492_b9faeb7ac9_640
                                    value_649 = _Cell(value_648)
                                    _stmt_stack[-1].append(value_649)
                                    value_650 = local_t2p_l2493_7c5d8d9b30_643
                                    value_651 = _Cell(value_650)
                                    _stmt_stack[-1].append(value_651)
                                    value_652 = local_t2p_l2494_0722de456a_646
                                    value_653 = _Cell(value_652)
                                    _stmt_stack[-1].append(value_653)
                                    value_654 = _Cell(True)
                                    _stmt_stack[-1].append(value_654)
                                    value_655 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_649, value_651, value_653, value_654)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_656 = local_t2p_l2494_0722de456a_646
                                value_657 = value_656
                            value_658 = _roots.keep(value_657)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_659 = local_t2p_l2423_81d544b1c5_41.get()
                _stmt_stack[-1].append(value_659)
                value_660 = _Cell(value_659)
                _stmt_stack[-1].append(value_660)
                value_661 = 1.0
                value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_661,))
                _stmt_stack[-1].append(value_662)
                value_663 = _Cell(value_662)
                _stmt_stack[-1].append(value_663)
                value_664 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_660, value_663)
                value_665 = value_664
                value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_665,))
                _stmt_stack[-1].append(value_666)
                value_667 = _Cell(value_666)
                _stmt_stack[-1].append(value_667)
                value_668 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_667)
                if value_668:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_669 = _Cell("need")
                            _stmt_stack[-1].append(value_669)
                            value_670 = _Cell(False)
                            _stmt_stack[-1].append(value_670)
                            value_671 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_669, value_670)
                            _stmt_stack[-1].append(value_671)
                            local_t2p_l2495_13b9f85965_671 = _roots.bind(_Cell(value_671))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_673 = _Cell("flat")
                            _stmt_stack[-1].append(value_673)
                            value_674 = _Cell(True)
                            _stmt_stack[-1].append(value_674)
                            value_675 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_673, value_674)
                            _stmt_stack[-1].append(value_675)
                            local_t2p_l2496_cc2474c345_675 = _roots.bind(_Cell(value_675))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_677 = _Cell("runningStart")
                            _stmt_stack[-1].append(value_677)
                            value_678 = _Cell(True)
                            _stmt_stack[-1].append(value_678)
                            value_679 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_677, value_678)
                            _stmt_stack[-1].append(value_679)
                            local_t2p_l2497_7055b39e26_679 = _roots.bind(_Cell(value_679))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_681 = _Cell("view")
                            _stmt_stack[-1].append(value_681)
                            value_682 = _Cell(False)
                            _stmt_stack[-1].append(value_682)
                            value_683 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_681, value_682)
                            _stmt_stack[-1].append(value_683)
                            local_t2p_l2498_a9388efdb3_683 = value_683
                            _roots.scopes[-1].append(local_t2p_l2498_a9388efdb3_683)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_685 = local_t2p_l2495_13b9f85965_671.get()
                            _stmt_stack[-1].append(value_685)
                            value_686 = _Cell(value_685)
                            _stmt_stack[-1].append(value_686)
                            value_687 = local_t2p_l2418_b1236133c1_16.get()
                            _stmt_stack[-1].append(value_687)
                            value_688 = _Cell(value_687)
                            _stmt_stack[-1].append(value_688)
                            value_689 = 2.0
                            value_690 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_689,))
                            _stmt_stack[-1].append(value_690)
                            value_691 = _Cell(value_690)
                            _stmt_stack[-1].append(value_691)
                            value_692 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_688, value_691)
                            _stmt_stack[-1].append(value_692)
                            value_693 = _Cell(value_692)
                            _stmt_stack[-1].append(value_693)
                            value_694 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_686, value_693)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_695 = local_t2p_l2496_cc2474c345_675.get()
                            _stmt_stack[-1].append(value_695)
                            value_696 = _Cell(value_695)
                            _stmt_stack[-1].append(value_696)
                            value_697 = local_t2p_l2410_073e2042a6_1.get()
                            _stmt_stack[-1].append(value_697)
                            value_698 = _Cell(value_697)
                            _stmt_stack[-1].append(value_698)
                            value_699 = _Cell("_flatMeasurements")
                            _stmt_stack[-1].append(value_699)
                            value_700 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_698, value_699)
                            _stmt_stack[-1].append(value_700)
                            value_701 = _Cell(value_700)
                            _stmt_stack[-1].append(value_701)
                            value_702 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_696, value_701)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_703 = local_t2p_l2496_cc2474c345_675.get()
                                    _stmt_stack[-1].append(value_703)
                                    value_704 = _Cell(value_703)
                                    _stmt_stack[-1].append(value_704)
                                    value_705 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_704)
                                    _stmt_stack[-1].append(value_705)
                                    value_706 = _Cell(value_705)
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_706)
                                    value_708 = not (value_707)
                                    value_709 = value_708
                                    value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_709,))
                                    _stmt_stack[-1].append(value_710)
                                    local_t2p_l2499_5ceae92f47_710 = value_710
                                    _roots.scopes[-1].append(local_t2p_l2499_5ceae92f47_710)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_712 = local_t2p_l2499_5ceae92f47_710
                                value_713 = _Cell(value_712)
                                _stmt_stack[-1].append(value_713)
                                value_714 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_713)
                                if value_714:
                                    value_716 = local_t2p_l2499_5ceae92f47_710
                                    value_715 = value_716
                                else:
                                    value_717 = local_t2p_l2496_cc2474c345_675.get()
                                    _stmt_stack[-1].append(value_717)
                                    value_718 = _Cell(value_717)
                                    _stmt_stack[-1].append(value_718)
                                    value_719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_718)
                                    _stmt_stack[-1].append(value_719)
                                    value_720 = _Cell(value_719)
                                    _stmt_stack[-1].append(value_720)
                                    value_721 = _Cell("length")
                                    _stmt_stack[-1].append(value_721)
                                    value_722 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_720, value_721)
                                    _stmt_stack[-1].append(value_722)
                                    value_723 = _Cell(value_722)
                                    _stmt_stack[-1].append(value_723)
                                    value_724 = local_t2p_l2495_13b9f85965_671.get()
                                    _stmt_stack[-1].append(value_724)
                                    value_725 = _Cell(value_724)
                                    _stmt_stack[-1].append(value_725)
                                    value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_725)
                                    _stmt_stack[-1].append(value_726)
                                    value_727 = _Cell(value_726)
                                    _stmt_stack[-1].append(value_727)
                                    value_728 = _Cell("Lt")
                                    _stmt_stack[-1].append(value_728)
                                    value_729 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_723, value_727, value_728)
                                    value_730 = value_729
                                    value_731 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_730,))
                                    _stmt_stack[-1].append(value_731)
                                    value_715 = value_731
                                value_732 = _roots.keep(value_715)
                            value_733 = _Cell(value_732)
                            _stmt_stack[-1].append(value_733)
                            value_734 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_733)
                            if value_734:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_735 = _Cell("next")
                                        _stmt_stack[-1].append(value_735)
                                        value_736 = _Cell(False)
                                        _stmt_stack[-1].append(value_736)
                                        value_737 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_735, value_736)
                                        _stmt_stack[-1].append(value_737)
                                        local_t2p_l2500_fc8fcd43c5_737 = _roots.bind(_Cell(value_737))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_739 = local_t2p_l2500_fc8fcd43c5_737.get()
                                        _stmt_stack[-1].append(value_739)
                                        value_740 = _Cell(value_739)
                                        _stmt_stack[-1].append(value_740)
                                        value_741 = _Cell("Float64Array")
                                        _stmt_stack[-1].append(value_741)
                                        value_742 = _Cell(True)
                                        _stmt_stack[-1].append(value_742)
                                        value_743 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_741, value_742)
                                        _stmt_stack[-1].append(value_743)
                                        value_744 = _Cell(value_743)
                                        _stmt_stack[-1].append(value_744)
                                        def value_745():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_746 = local_t2p_l2495_13b9f85965_671.get()
                                                    _stmt_stack[-1].append(value_746)
                                                    value_747 = _Cell(value_746)
                                                    _stmt_stack[-1].append(value_747)
                                                    value_748 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_747)
                                                    _stmt_stack[-1].append(value_748)
                                                    value_749 = _Cell(value_748)
                                                    _stmt_stack[-1].append(value_749)
                                                    value_750 = _roots.keep(_Vector([value_749], 1))
                                                    local_t2p_l2501_fd99b11bf2_750 = _roots.bind(_Cell(value_750))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_752 = _roots.keep(local_t2p_l2501_fd99b11bf2_750)
                                                value_753 = value_752
                                            return value_753
                                        value_754 = _roots.keep(value_745())
                                        value_755 = _Cell(value_754)
                                        _stmt_stack[-1].append(value_755)
                                        value_756 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_744, value_755)
                                        _stmt_stack[-1].append(value_756)
                                        value_757 = _Cell(value_756)
                                        _stmt_stack[-1].append(value_757)
                                        value_758 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_740, value_757)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_759():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_760 = local_t2p_l2496_cc2474c345_675.get()
                                                    _stmt_stack[-1].append(value_760)
                                                    value_761 = _Cell(value_760)
                                                    _stmt_stack[-1].append(value_761)
                                                    value_762 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_761)
                                                    _stmt_stack[-1].append(value_762)
                                                    local_t2p_l2502_fdcfea9e7c_762 = value_762
                                                    _roots.scopes[-1].append(local_t2p_l2502_fdcfea9e7c_762)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_764 = local_t2p_l2502_fdcfea9e7c_762
                                                value_765 = _Cell(value_764)
                                                _stmt_stack[-1].append(value_765)
                                                value_766 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_765)
                                                if value_766:
                                                    value_768 = local_t2p_l2427_473be28c5c_59.get()
                                                    _stmt_stack[-1].append(value_768)
                                                    value_769 = _Cell(value_768)
                                                    _stmt_stack[-1].append(value_769)
                                                    value_770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_769)
                                                    _stmt_stack[-1].append(value_770)
                                                    value_771 = _Cell(value_770)
                                                    _stmt_stack[-1].append(value_771)
                                                    value_772 = 0.0
                                                    value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_772,))
                                                    _stmt_stack[-1].append(value_773)
                                                    value_774 = _Cell(value_773)
                                                    _stmt_stack[-1].append(value_774)
                                                    value_775 = _Cell("Gt")
                                                    _stmt_stack[-1].append(value_775)
                                                    value_776 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_771, value_774, value_775)
                                                    value_777 = value_776
                                                    value_778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_777,))
                                                    _stmt_stack[-1].append(value_778)
                                                    value_767 = value_778
                                                else:
                                                    value_779 = local_t2p_l2502_fdcfea9e7c_762
                                                    value_767 = value_779
                                                value_780 = _roots.keep(value_767)
                                            return value_780
                                        value_781 = _roots.keep(value_759())
                                        value_782 = _Cell(value_781)
                                        _stmt_stack[-1].append(value_782)
                                        value_783 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_782)
                                        if value_783:
                                            def value_784():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_785 = local_t2p_l2500_fc8fcd43c5_737.get()
                                                            _stmt_stack[-1].append(value_785)
                                                            value_786 = _Cell(value_785)
                                                            _stmt_stack[-1].append(value_786)
                                                            value_787 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_786)
                                                            _stmt_stack[-1].append(value_787)
                                                            local_t2p_l2503_c261f21df5_787 = value_787
                                                            _roots.scopes[-1].append(local_t2p_l2503_c261f21df5_787)
                                                        with _roots.heap.statement_context:
                                                            value_789 = local_t2p_l2503_c261f21df5_787
                                                            value_790 = _Cell(value_789)
                                                            _stmt_stack[-1].append(value_790)
                                                            value_791 = "set"
                                                            value_792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_791,))
                                                            _stmt_stack[-1].append(value_792)
                                                            value_793 = _Cell(value_792)
                                                            _stmt_stack[-1].append(value_793)
                                                            value_794 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_790, value_793)
                                                            _stmt_stack[-1].append(value_794)
                                                            local_t2p_l2504_d6031db121_794 = value_794
                                                            _roots.scopes[-1].append(local_t2p_l2504_d6031db121_794)
                                                        with _roots.heap.statement_context:
                                                            value_796 = local_t2p_l2503_c261f21df5_787
                                                            value_797 = _Cell(value_796)
                                                            _stmt_stack[-1].append(value_797)
                                                            value_798 = local_t2p_l2504_d6031db121_794
                                                            value_799 = _Cell(value_798)
                                                            _stmt_stack[-1].append(value_799)
                                                            value_800 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_797, value_799)
                                                            _stmt_stack[-1].append(value_800)
                                                            local_t2p_l2505_1c3aa28386_800 = value_800
                                                            _roots.scopes[-1].append(local_t2p_l2505_1c3aa28386_800)
                                                        value_802 = local_t2p_l2505_1c3aa28386_800
                                                        value_803 = _Cell(value_802)
                                                        _stmt_stack[-1].append(value_803)
                                                        value_804 = local_t2p_l2503_c261f21df5_787
                                                        value_805 = _Cell(value_804)
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = local_t2p_l2504_d6031db121_794
                                                        value_807 = _Cell(value_806)
                                                        _stmt_stack[-1].append(value_807)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_808 = local_t2p_l2496_cc2474c345_675.get()
                                                                        _stmt_stack[-1].append(value_808)
                                                                        value_809 = _Cell(value_808)
                                                                        _stmt_stack[-1].append(value_809)
                                                                        value_810 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_809)
                                                                        _stmt_stack[-1].append(value_810)
                                                                        local_t2p_l2506_34ed1a4d15_810 = value_810
                                                                        _roots.scopes[-1].append(local_t2p_l2506_34ed1a4d15_810)
                                                                    with _roots.heap.statement_context:
                                                                        value_812 = local_t2p_l2506_34ed1a4d15_810
                                                                        value_813 = _Cell(value_812)
                                                                        _stmt_stack[-1].append(value_813)
                                                                        value_814 = "subarray"
                                                                        value_815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_814,))
                                                                        _stmt_stack[-1].append(value_815)
                                                                        value_816 = _Cell(value_815)
                                                                        _stmt_stack[-1].append(value_816)
                                                                        value_817 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_813, value_816)
                                                                        _stmt_stack[-1].append(value_817)
                                                                        local_t2p_l2507_bb95c5d350_817 = value_817
                                                                        _roots.scopes[-1].append(local_t2p_l2507_bb95c5d350_817)
                                                                    with _roots.heap.statement_context:
                                                                        value_819 = local_t2p_l2506_34ed1a4d15_810
                                                                        value_820 = _Cell(value_819)
                                                                        _stmt_stack[-1].append(value_820)
                                                                        value_821 = local_t2p_l2507_bb95c5d350_817
                                                                        value_822 = _Cell(value_821)
                                                                        _stmt_stack[-1].append(value_822)
                                                                        value_823 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_820, value_822)
                                                                        _stmt_stack[-1].append(value_823)
                                                                        local_t2p_l2508_dd3d0ef52f_823 = value_823
                                                                        _roots.scopes[-1].append(local_t2p_l2508_dd3d0ef52f_823)
                                                                    value_825 = local_t2p_l2508_dd3d0ef52f_823
                                                                    value_826 = _Cell(value_825)
                                                                    _stmt_stack[-1].append(value_826)
                                                                    value_827 = local_t2p_l2506_34ed1a4d15_810
                                                                    value_828 = _Cell(value_827)
                                                                    _stmt_stack[-1].append(value_828)
                                                                    value_829 = local_t2p_l2507_bb95c5d350_817
                                                                    value_830 = _Cell(value_829)
                                                                    _stmt_stack[-1].append(value_830)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_831 = 0.0
                                                                            value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_831,))
                                                                            _stmt_stack[-1].append(value_832)
                                                                            value_833 = _Cell(value_832)
                                                                            _stmt_stack[-1].append(value_833)
                                                                            value_834 = local_t2p_l2427_473be28c5c_59.get()
                                                                            _stmt_stack[-1].append(value_834)
                                                                            value_835 = _Cell(value_834)
                                                                            _stmt_stack[-1].append(value_835)
                                                                            value_836 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_835)
                                                                            _stmt_stack[-1].append(value_836)
                                                                            value_837 = _Cell(value_836)
                                                                            _stmt_stack[-1].append(value_837)
                                                                            value_838 = 2.0
                                                                            value_839 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_838,))
                                                                            _stmt_stack[-1].append(value_839)
                                                                            value_840 = _Cell(value_839)
                                                                            _stmt_stack[-1].append(value_840)
                                                                            value_841 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_837, value_840)
                                                                            _stmt_stack[-1].append(value_841)
                                                                            value_842 = _Cell(value_841)
                                                                            _stmt_stack[-1].append(value_842)
                                                                            value_843 = _roots.keep(_Vector([value_833, value_842], 2))
                                                                            local_t2p_l2509_1ef07e09bb_843 = _roots.bind(_Cell(value_843))
                                                                        value_845 = _roots.keep(local_t2p_l2509_1ef07e09bb_843)
                                                                        value_846 = value_845
                                                                    value_847 = _Cell(value_846)
                                                                    _stmt_stack[-1].append(value_847)
                                                                    value_848 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_826, value_828, value_830, value_847)
                                                                    _stmt_stack[-1].append(value_848)
                                                                    value_849 = value_848
                                                                value_850 = _Cell(value_849)
                                                                _stmt_stack[-1].append(value_850)
                                                                value_851 = _roots.keep(_Vector([value_850], 1))
                                                                local_t2p_l2510_bf52f78d02_851 = _roots.bind(_Cell(value_851))
                                                            value_853 = _roots.keep(local_t2p_l2510_bf52f78d02_851)
                                                            value_854 = value_853
                                                        value_855 = _Cell(value_854)
                                                        _stmt_stack[-1].append(value_855)
                                                        value_856 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_803, value_805, value_807, value_855)
                                                        _stmt_stack[-1].append(value_856)
                                                        value_857 = value_856
                                            value_784()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_858():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_859 = local_t2p_l2500_fc8fcd43c5_737.get()
                                                        _stmt_stack[-1].append(value_859)
                                                        value_860 = _Cell(value_859)
                                                        _stmt_stack[-1].append(value_860)
                                                        value_861 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_860)
                                                        _stmt_stack[-1].append(value_861)
                                                        local_t2p_l2511_967afc32c6_861 = value_861
                                                        _roots.scopes[-1].append(local_t2p_l2511_967afc32c6_861)
                                                    with _roots.heap.statement_context:
                                                        value_863 = local_t2p_l2496_cc2474c345_675.get()
                                                        _stmt_stack[-1].append(value_863)
                                                        value_864 = _Cell(value_863)
                                                        _stmt_stack[-1].append(value_864)
                                                        value_865 = local_t2p_l2511_967afc32c6_861
                                                        value_866 = _Cell(value_865)
                                                        _stmt_stack[-1].append(value_866)
                                                        value_867 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_864, value_866)
                                                    value_868 = local_t2p_l2511_967afc32c6_861
                                                    value_869 = value_868
                                                value_870 = _roots.keep(value_869)
                                            return value_870
                                        value_871 = _roots.keep(value_858())
                                    with _roots.heap.statement_context:
                                        def value_872():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_873 = local_t2p_l2410_073e2042a6_1.get()
                                                    local_t2p_l2512_7a89aa214d_873 = value_873
                                                    _roots.scopes[-1].append(local_t2p_l2512_7a89aa214d_873)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_875 = "_flatMeasurements"
                                                    value_876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_875,))
                                                    local_t2p_l2513_fb6ed2aafc_876 = value_876
                                                    _roots.scopes[-1].append(local_t2p_l2513_fb6ed2aafc_876)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_878 = local_t2p_l2496_cc2474c345_675.get()
                                                        _stmt_stack[-1].append(value_878)
                                                        value_879 = _Cell(value_878)
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_879)
                                                        _stmt_stack[-1].append(value_880)
                                                        local_t2p_l2514_d404c8bb22_880 = value_880
                                                        _roots.scopes[-1].append(local_t2p_l2514_d404c8bb22_880)
                                                    with _roots.heap.statement_context:
                                                        value_882 = local_t2p_l2512_7a89aa214d_873
                                                        value_883 = _Cell(value_882)
                                                        _stmt_stack[-1].append(value_883)
                                                        value_884 = local_t2p_l2513_fb6ed2aafc_876
                                                        value_885 = _Cell(value_884)
                                                        _stmt_stack[-1].append(value_885)
                                                        value_886 = local_t2p_l2514_d404c8bb22_880
                                                        value_887 = _Cell(value_886)
                                                        _stmt_stack[-1].append(value_887)
                                                        value_888 = _Cell(True)
                                                        _stmt_stack[-1].append(value_888)
                                                        value_889 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_883, value_885, value_887, value_888)
                                                    value_890 = local_t2p_l2514_d404c8bb22_880
                                                    value_891 = value_890
                                                value_892 = _roots.keep(value_891)
                                            return value_892
                                        value_893 = _roots.keep(value_872())
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_894 = local_t2p_l2497_7055b39e26_679.get()
                            _stmt_stack[-1].append(value_894)
                            value_895 = _Cell(value_894)
                            _stmt_stack[-1].append(value_895)
                            value_896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_896)
                            value_897 = _Cell(value_896)
                            _stmt_stack[-1].append(value_897)
                            value_898 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_895, value_897)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_899 = local_t2p_l2427_473be28c5c_59.get()
                            _stmt_stack[-1].append(value_899)
                            value_900 = _Cell(value_899)
                            _stmt_stack[-1].append(value_900)
                            value_901 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_900)
                            _stmt_stack[-1].append(value_901)
                            value_902 = _Cell(value_901)
                            _stmt_stack[-1].append(value_902)
                            value_903 = 0.0
                            value_904 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_903,))
                            _stmt_stack[-1].append(value_904)
                            value_905 = _Cell(value_904)
                            _stmt_stack[-1].append(value_905)
                            value_906 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_902, value_905)
                            value_907 = value_906
                            value_908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_907,))
                            _stmt_stack[-1].append(value_908)
                            value_909 = _Cell(value_908)
                            _stmt_stack[-1].append(value_909)
                            value_910 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_909)
                            if value_910:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_911():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_912 = local_t2p_l2419_b020fd77bd_21.get()
                                                    _stmt_stack[-1].append(value_912)
                                                    value_913 = _Cell(value_912)
                                                    _stmt_stack[-1].append(value_913)
                                                    value_914 = local_t2p_l2420_5f8d40f5de_26.get()
                                                    _stmt_stack[-1].append(value_914)
                                                    value_915 = _Cell(value_914)
                                                    _stmt_stack[-1].append(value_915)
                                                    value_916 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_913, value_915)
                                                    _stmt_stack[-1].append(value_916)
                                                    local_t2p_l2515_c880718888_916 = value_916
                                                    _roots.scopes[-1].append(local_t2p_l2515_c880718888_916)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_918 = local_t2p_l2497_7055b39e26_679.get()
                                                    _stmt_stack[-1].append(value_918)
                                                    value_919 = _Cell(value_918)
                                                    _stmt_stack[-1].append(value_919)
                                                    value_920 = local_t2p_l2515_c880718888_916
                                                    value_921 = _Cell(value_920)
                                                    _stmt_stack[-1].append(value_921)
                                                    value_922 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_919, value_921)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_923 = local_t2p_l2515_c880718888_916
                                                value_924 = value_923
                                            return value_924
                                        value_925 = _roots.keep(value_911())
                                        value_926 = value_925
                                except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_927 = _Cell("prevIdx")
                                        _stmt_stack[-1].append(value_927)
                                        value_928 = _Cell(False)
                                        _stmt_stack[-1].append(value_928)
                                        value_929 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_927, value_928)
                                        _stmt_stack[-1].append(value_929)
                                        local_t2p_l2516_1a41a36510_929 = _roots.bind(_Cell(value_929))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_931 = local_t2p_l2516_1a41a36510_929.get()
                                        _stmt_stack[-1].append(value_931)
                                        value_932 = _Cell(value_931)
                                        _stmt_stack[-1].append(value_932)
                                        value_933 = local_t2p_l2427_473be28c5c_59.get()
                                        _stmt_stack[-1].append(value_933)
                                        value_934 = _Cell(value_933)
                                        _stmt_stack[-1].append(value_934)
                                        value_935 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_934)
                                        _stmt_stack[-1].append(value_935)
                                        value_936 = _Cell(value_935)
                                        _stmt_stack[-1].append(value_936)
                                        value_937 = 1.0
                                        value_938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_937,))
                                        _stmt_stack[-1].append(value_938)
                                        value_939 = _Cell(value_938)
                                        _stmt_stack[-1].append(value_939)
                                        value_940 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_936, value_939)
                                        _stmt_stack[-1].append(value_940)
                                        value_941 = _Cell(value_940)
                                        _stmt_stack[-1].append(value_941)
                                        value_942 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_932, value_941)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_943():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_944 = local_t2p_l2496_cc2474c345_675.get()
                                                        _stmt_stack[-1].append(value_944)
                                                        value_945 = _Cell(value_944)
                                                        _stmt_stack[-1].append(value_945)
                                                        value_946 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_945)
                                                        _stmt_stack[-1].append(value_946)
                                                        value_947 = _Cell(value_946)
                                                        _stmt_stack[-1].append(value_947)
                                                        value_948 = local_t2p_l2516_1a41a36510_929.get()
                                                        _stmt_stack[-1].append(value_948)
                                                        value_949 = _Cell(value_948)
                                                        _stmt_stack[-1].append(value_949)
                                                        value_950 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_949)
                                                        _stmt_stack[-1].append(value_950)
                                                        value_951 = _Cell(value_950)
                                                        _stmt_stack[-1].append(value_951)
                                                        value_952 = 2.0
                                                        value_953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_952,))
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = _Cell(value_953)
                                                        _stmt_stack[-1].append(value_954)
                                                        value_955 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_951, value_954)
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = _Cell(value_955)
                                                        _stmt_stack[-1].append(value_956)
                                                        value_957 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_947, value_956)
                                                        _stmt_stack[-1].append(value_957)
                                                        value_958 = _Cell(value_957)
                                                        _stmt_stack[-1].append(value_958)
                                                        value_959 = local_t2p_l2496_cc2474c345_675.get()
                                                        _stmt_stack[-1].append(value_959)
                                                        value_960 = _Cell(value_959)
                                                        _stmt_stack[-1].append(value_960)
                                                        value_961 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_960)
                                                        _stmt_stack[-1].append(value_961)
                                                        value_962 = _Cell(value_961)
                                                        _stmt_stack[-1].append(value_962)
                                                        value_963 = local_t2p_l2516_1a41a36510_929.get()
                                                        _stmt_stack[-1].append(value_963)
                                                        value_964 = _Cell(value_963)
                                                        _stmt_stack[-1].append(value_964)
                                                        value_965 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_964)
                                                        _stmt_stack[-1].append(value_965)
                                                        value_966 = _Cell(value_965)
                                                        _stmt_stack[-1].append(value_966)
                                                        value_967 = 2.0
                                                        value_968 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_967,))
                                                        _stmt_stack[-1].append(value_968)
                                                        value_969 = _Cell(value_968)
                                                        _stmt_stack[-1].append(value_969)
                                                        value_970 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_966, value_969)
                                                        _stmt_stack[-1].append(value_970)
                                                        value_971 = _Cell(value_970)
                                                        _stmt_stack[-1].append(value_971)
                                                        value_972 = 1.0
                                                        value_973 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_972,))
                                                        _stmt_stack[-1].append(value_973)
                                                        value_974 = _Cell(value_973)
                                                        _stmt_stack[-1].append(value_974)
                                                        value_975 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_971, value_974)
                                                        _stmt_stack[-1].append(value_975)
                                                        value_976 = _Cell(value_975)
                                                        _stmt_stack[-1].append(value_976)
                                                        value_977 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_962, value_976)
                                                        _stmt_stack[-1].append(value_977)
                                                        value_978 = _Cell(value_977)
                                                        _stmt_stack[-1].append(value_978)
                                                        value_979 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_958, value_978)
                                                        _stmt_stack[-1].append(value_979)
                                                        value_980 = _Cell(value_979)
                                                        _stmt_stack[-1].append(value_980)
                                                        value_981 = local_t2p_l2425_df8ff3e925_51.get()
                                                        _stmt_stack[-1].append(value_981)
                                                        value_982 = _Cell(value_981)
                                                        _stmt_stack[-1].append(value_982)
                                                        value_983 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_980, value_982)
                                                        _stmt_stack[-1].append(value_983)
                                                        local_t2p_l2517_e2a291c2ea_983 = value_983
                                                        _roots.scopes[-1].append(local_t2p_l2517_e2a291c2ea_983)
                                                    with _roots.heap.statement_context:
                                                        value_985 = local_t2p_l2497_7055b39e26_679.get()
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = _Cell(value_985)
                                                        _stmt_stack[-1].append(value_986)
                                                        value_987 = local_t2p_l2517_e2a291c2ea_983
                                                        value_988 = _Cell(value_987)
                                                        _stmt_stack[-1].append(value_988)
                                                        value_989 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_986, value_988)
                                                    value_990 = local_t2p_l2517_e2a291c2ea_983
                                                    value_991 = value_990
                                                value_992 = _roots.keep(value_991)
                                            return value_992
                                        value_993 = _roots.keep(value_943())
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_994 = _Cell("i")
                                    _stmt_stack[-1].append(value_994)
                                    value_995 = _Cell(True)
                                    _stmt_stack[-1].append(value_995)
                                    value_996 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_994, value_995)
                                    _stmt_stack[-1].append(value_996)
                                    local_t2p_l2518_949e473cf3_996 = _roots.bind(_Cell(value_996))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_998 = local_t2p_l2518_949e473cf3_996.get()
                                    _stmt_stack[-1].append(value_998)
                                    value_999 = _Cell(value_998)
                                    _stmt_stack[-1].append(value_999)
                                    value_1000 = local_t2p_l2427_473be28c5c_59.get()
                                    _stmt_stack[-1].append(value_1000)
                                    value_1001 = _Cell(value_1000)
                                    _stmt_stack[-1].append(value_1001)
                                    value_1002 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1001)
                                    _stmt_stack[-1].append(value_1002)
                                    value_1003 = _Cell(value_1002)
                                    _stmt_stack[-1].append(value_1003)
                                    value_1004 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_999, value_1003)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1005 = local_t2p_l2518_949e473cf3_996.get()
                                    _stmt_stack[-1].append(value_1005)
                                    value_1006 = _Cell(value_1005)
                                    _stmt_stack[-1].append(value_1006)
                                    value_1007 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_1006)
                                    _stmt_stack[-1].append(value_1007)
                                    local_t2p_l2518_949e473cf3_996.value = value_1007
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_1008 = local_t2p_l2518_949e473cf3_996.get()
                                            _stmt_stack[-1].append(value_1008)
                                            value_1009 = _Cell(value_1008)
                                            _stmt_stack[-1].append(value_1009)
                                            value_1010 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1009)
                                            _stmt_stack[-1].append(value_1010)
                                            value_1011 = _Cell(value_1010)
                                            _stmt_stack[-1].append(value_1011)
                                            value_1012 = local_t2p_l2418_b1236133c1_16.get()
                                            _stmt_stack[-1].append(value_1012)
                                            value_1013 = _Cell(value_1012)
                                            _stmt_stack[-1].append(value_1013)
                                            value_1014 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_1014)
                                            value_1015 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1011, value_1013, value_1014)
                                            value_1016 = value_1015
                                            value_1017 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1016,))
                                            _stmt_stack[-1].append(value_1017)
                                            value_1018 = _Cell(value_1017)
                                            _stmt_stack[-1].append(value_1018)
                                            value_1019 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1018)
                                            value_1020 = value_1019
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1020:
                                            break
                                        try:
                                            def value_1021():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1022 = _Cell("key")
                                                        _stmt_stack[-1].append(value_1022)
                                                        value_1023 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1023)
                                                        value_1024 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1022, value_1023)
                                                        _stmt_stack[-1].append(value_1024)
                                                        local_t2p_l2519_b42d282cda_1024 = value_1024
                                                        _roots.scopes[-1].append(local_t2p_l2519_b42d282cda_1024)
                                                    with _roots.heap.statement_context:
                                                        value_1026 = _Cell("measuredSize")
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1027)
                                                        value_1028 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1026, value_1027)
                                                        _stmt_stack[-1].append(value_1028)
                                                        local_t2p_l2520_16dbdfcc6a_1028 = value_1028
                                                        _roots.scopes[-1].append(local_t2p_l2520_16dbdfcc6a_1028)
                                                    with _roots.heap.statement_context:
                                                        value_1030 = _Cell("size")
                                                        _stmt_stack[-1].append(value_1030)
                                                        value_1031 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1031)
                                                        value_1032 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1030, value_1031)
                                                        _stmt_stack[-1].append(value_1032)
                                                        local_t2p_l2521_f60809a409_1032 = value_1032
                                                        _roots.scopes[-1].append(local_t2p_l2521_f60809a409_1032)
                                                    with _roots.heap.statement_context:
                                                        value_1034 = local_t2p_l2519_b42d282cda_1024
                                                        value_1035 = _Cell(value_1034)
                                                        _stmt_stack[-1].append(value_1035)
                                                        value_1036 = local_t2p_l2421_01107d367e_31.get()
                                                        _stmt_stack[-1].append(value_1036)
                                                        value_1037 = _Cell(value_1036)
                                                        _stmt_stack[-1].append(value_1037)
                                                        value_1038 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1038)
                                                        value_1039 = _Cell(value_1038)
                                                        _stmt_stack[-1].append(value_1039)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1040 = local_t2p_l2518_949e473cf3_996.get()
                                                                _stmt_stack[-1].append(value_1040)
                                                                value_1041 = _Cell(value_1040)
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1041)
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1043 = _Cell(value_1042)
                                                                _stmt_stack[-1].append(value_1043)
                                                                value_1044 = _roots.keep(_Vector([value_1043], 1))
                                                                local_t2p_l2522_df9b567791_1044 = _roots.bind(_Cell(value_1044))
                                                            value_1046 = _roots.keep(local_t2p_l2522_df9b567791_1044)
                                                            value_1047 = value_1046
                                                        value_1048 = _Cell(value_1047)
                                                        _stmt_stack[-1].append(value_1048)
                                                        value_1049 = _Cell("getItemKey")
                                                        _stmt_stack[-1].append(value_1049)
                                                        value_1050 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1050)
                                                        value_1051 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1037, value_1039, value_1048, value_1049, value_1050)
                                                        _stmt_stack[-1].append(value_1051)
                                                        value_1052 = _Cell(value_1051)
                                                        _stmt_stack[-1].append(value_1052)
                                                        value_1053 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1035, value_1052)
                                                    with _roots.heap.statement_context:
                                                        value_1054 = local_t2p_l2520_16dbdfcc6a_1028
                                                        value_1055 = _Cell(value_1054)
                                                        _stmt_stack[-1].append(value_1055)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1056 = local_t2p_l2426_d559016a14_55.get()
                                                                _stmt_stack[-1].append(value_1056)
                                                                value_1057 = _Cell(value_1056)
                                                                _stmt_stack[-1].append(value_1057)
                                                                value_1058 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1057)
                                                                _stmt_stack[-1].append(value_1058)
                                                                local_t2p_l2523_477ecb10a0_1058 = value_1058
                                                                _roots.scopes[-1].append(local_t2p_l2523_477ecb10a0_1058)
                                                            with _roots.heap.statement_context:
                                                                value_1060 = local_t2p_l2523_477ecb10a0_1058
                                                                value_1061 = _Cell(value_1060)
                                                                _stmt_stack[-1].append(value_1061)
                                                                value_1062 = "get"
                                                                value_1063 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1062,))
                                                                _stmt_stack[-1].append(value_1063)
                                                                value_1064 = _Cell(value_1063)
                                                                _stmt_stack[-1].append(value_1064)
                                                                value_1065 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1061, value_1064)
                                                                _stmt_stack[-1].append(value_1065)
                                                                local_t2p_l2524_9910aa2a64_1065 = value_1065
                                                                _roots.scopes[-1].append(local_t2p_l2524_9910aa2a64_1065)
                                                            with _roots.heap.statement_context:
                                                                value_1067 = local_t2p_l2523_477ecb10a0_1058
                                                                value_1068 = _Cell(value_1067)
                                                                _stmt_stack[-1].append(value_1068)
                                                                value_1069 = local_t2p_l2524_9910aa2a64_1065
                                                                value_1070 = _Cell(value_1069)
                                                                _stmt_stack[-1].append(value_1070)
                                                                value_1071 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1068, value_1070)
                                                                _stmt_stack[-1].append(value_1071)
                                                                local_t2p_l2525_1a196fdb1e_1071 = value_1071
                                                                _roots.scopes[-1].append(local_t2p_l2525_1a196fdb1e_1071)
                                                            value_1073 = local_t2p_l2525_1a196fdb1e_1071
                                                            value_1074 = _Cell(value_1073)
                                                            _stmt_stack[-1].append(value_1074)
                                                            value_1075 = local_t2p_l2523_477ecb10a0_1058
                                                            value_1076 = _Cell(value_1075)
                                                            _stmt_stack[-1].append(value_1076)
                                                            value_1077 = local_t2p_l2524_9910aa2a64_1065
                                                            value_1078 = _Cell(value_1077)
                                                            _stmt_stack[-1].append(value_1078)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1079 = local_t2p_l2519_b42d282cda_1024
                                                                    value_1080 = _Cell(value_1079)
                                                                    _stmt_stack[-1].append(value_1080)
                                                                    value_1081 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1080)
                                                                    _stmt_stack[-1].append(value_1081)
                                                                    value_1082 = _Cell(value_1081)
                                                                    _stmt_stack[-1].append(value_1082)
                                                                    value_1083 = _roots.keep(_Vector([value_1082], 1))
                                                                    local_t2p_l2526_f13d5c309f_1083 = _roots.bind(_Cell(value_1083))
                                                                value_1085 = _roots.keep(local_t2p_l2526_f13d5c309f_1083)
                                                                value_1086 = value_1085
                                                            value_1087 = _Cell(value_1086)
                                                            _stmt_stack[-1].append(value_1087)
                                                            value_1088 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1074, value_1076, value_1078, value_1087)
                                                            _stmt_stack[-1].append(value_1088)
                                                            value_1089 = value_1088
                                                        value_1090 = _Cell(value_1089)
                                                        _stmt_stack[-1].append(value_1090)
                                                        value_1091 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1055, value_1090)
                                                    with _roots.heap.statement_context:
                                                        value_1092 = local_t2p_l2521_f60809a409_1032
                                                        value_1093 = _Cell(value_1092)
                                                        _stmt_stack[-1].append(value_1093)
                                                        value_1094 = local_t2p_l2520_16dbdfcc6a_1028
                                                        value_1095 = _Cell(value_1094)
                                                        _stmt_stack[-1].append(value_1095)
                                                        value_1096 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1095)
                                                        _stmt_stack[-1].append(value_1096)
                                                        value_1097 = _Cell(value_1096)
                                                        _stmt_stack[-1].append(value_1097)
                                                        value_1098 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_1097)
                                                        value_1099 = value_1098
                                                        value_1100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1099,))
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = _Cell(value_1100)
                                                        _stmt_stack[-1].append(value_1101)
                                                        value_1102 = "number"
                                                        value_1103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1102,))
                                                        _stmt_stack[-1].append(value_1103)
                                                        value_1104 = _Cell(value_1103)
                                                        _stmt_stack[-1].append(value_1104)
                                                        value_1105 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1101, value_1104)
                                                        value_1106 = value_1105
                                                        value_1107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1106,))
                                                        _stmt_stack[-1].append(value_1107)
                                                        value_1108 = _Cell(value_1107)
                                                        _stmt_stack[-1].append(value_1108)
                                                        value_1109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1108)
                                                        if value_1109:
                                                            value_1111 = local_t2p_l2520_16dbdfcc6a_1028
                                                            value_1112 = _Cell(value_1111)
                                                            _stmt_stack[-1].append(value_1112)
                                                            value_1113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1112)
                                                            _stmt_stack[-1].append(value_1113)
                                                            value_1110 = value_1113
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1114 = local_t2p_l2410_073e2042a6_1.get()
                                                                    _stmt_stack[-1].append(value_1114)
                                                                    value_1115 = _Cell(value_1114)
                                                                    _stmt_stack[-1].append(value_1115)
                                                                    value_1116 = _Cell("options")
                                                                    _stmt_stack[-1].append(value_1116)
                                                                    value_1117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1115, value_1116)
                                                                    _stmt_stack[-1].append(value_1117)
                                                                    local_t2p_l2527_17ad3f677e_1117 = value_1117
                                                                    _roots.scopes[-1].append(local_t2p_l2527_17ad3f677e_1117)
                                                                with _roots.heap.statement_context:
                                                                    value_1119 = local_t2p_l2527_17ad3f677e_1117
                                                                    value_1120 = _Cell(value_1119)
                                                                    _stmt_stack[-1].append(value_1120)
                                                                    value_1121 = "estimateSize"
                                                                    value_1122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1121,))
                                                                    _stmt_stack[-1].append(value_1122)
                                                                    value_1123 = _Cell(value_1122)
                                                                    _stmt_stack[-1].append(value_1123)
                                                                    value_1124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1120, value_1123)
                                                                    _stmt_stack[-1].append(value_1124)
                                                                    local_t2p_l2528_f74761ad30_1124 = value_1124
                                                                    _roots.scopes[-1].append(local_t2p_l2528_f74761ad30_1124)
                                                                with _roots.heap.statement_context:
                                                                    value_1126 = local_t2p_l2527_17ad3f677e_1117
                                                                    value_1127 = _Cell(value_1126)
                                                                    _stmt_stack[-1].append(value_1127)
                                                                    value_1128 = local_t2p_l2528_f74761ad30_1124
                                                                    value_1129 = _Cell(value_1128)
                                                                    _stmt_stack[-1].append(value_1129)
                                                                    value_1130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1127, value_1129)
                                                                    _stmt_stack[-1].append(value_1130)
                                                                    local_t2p_l2529_a37789ac0e_1130 = value_1130
                                                                    _roots.scopes[-1].append(local_t2p_l2529_a37789ac0e_1130)
                                                                value_1132 = local_t2p_l2529_a37789ac0e_1130
                                                                value_1133 = _Cell(value_1132)
                                                                _stmt_stack[-1].append(value_1133)
                                                                value_1134 = local_t2p_l2527_17ad3f677e_1117
                                                                value_1135 = _Cell(value_1134)
                                                                _stmt_stack[-1].append(value_1135)
                                                                value_1136 = local_t2p_l2528_f74761ad30_1124
                                                                value_1137 = _Cell(value_1136)
                                                                _stmt_stack[-1].append(value_1137)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1138 = local_t2p_l2518_949e473cf3_996.get()
                                                                        _stmt_stack[-1].append(value_1138)
                                                                        value_1139 = _Cell(value_1138)
                                                                        _stmt_stack[-1].append(value_1139)
                                                                        value_1140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1139)
                                                                        _stmt_stack[-1].append(value_1140)
                                                                        value_1141 = _Cell(value_1140)
                                                                        _stmt_stack[-1].append(value_1141)
                                                                        value_1142 = _roots.keep(_Vector([value_1141], 1))
                                                                        local_t2p_l2530_56ff12cf1a_1142 = _roots.bind(_Cell(value_1142))
                                                                    value_1144 = _roots.keep(local_t2p_l2530_56ff12cf1a_1142)
                                                                    value_1145 = value_1144
                                                                value_1146 = _Cell(value_1145)
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1133, value_1135, value_1137, value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                value_1148 = value_1147
                                                            value_1110 = value_1148
                                                        value_1149 = _Cell(value_1110)
                                                        _stmt_stack[-1].append(value_1149)
                                                        value_1150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1093, value_1149)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1151 = local_t2p_l2496_cc2474c345_675.get()
                                                                _stmt_stack[-1].append(value_1151)
                                                                value_1152 = _Cell(value_1151)
                                                                _stmt_stack[-1].append(value_1152)
                                                                value_1153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1152)
                                                                _stmt_stack[-1].append(value_1153)
                                                                local_t2p_l2531_6034daefbf_1153 = value_1153
                                                                _roots.scopes[-1].append(local_t2p_l2531_6034daefbf_1153)
                                                            with _roots.heap.statement_context:
                                                                value_1155 = local_t2p_l2518_949e473cf3_996.get()
                                                                _stmt_stack[-1].append(value_1155)
                                                                value_1156 = _Cell(value_1155)
                                                                _stmt_stack[-1].append(value_1156)
                                                                value_1157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1156)
                                                                _stmt_stack[-1].append(value_1157)
                                                                value_1158 = _Cell(value_1157)
                                                                _stmt_stack[-1].append(value_1158)
                                                                value_1159 = 2.0
                                                                value_1160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1159,))
                                                                _stmt_stack[-1].append(value_1160)
                                                                value_1161 = _Cell(value_1160)
                                                                _stmt_stack[-1].append(value_1161)
                                                                value_1162 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_1158, value_1161)
                                                                _stmt_stack[-1].append(value_1162)
                                                                local_t2p_l2532_1399c4c736_1162 = value_1162
                                                                _roots.scopes[-1].append(local_t2p_l2532_1399c4c736_1162)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1164 = local_t2p_l2497_7055b39e26_679.get()
                                                                    _stmt_stack[-1].append(value_1164)
                                                                    value_1165 = _Cell(value_1164)
                                                                    _stmt_stack[-1].append(value_1165)
                                                                    value_1166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1165)
                                                                    _stmt_stack[-1].append(value_1166)
                                                                    local_t2p_l2533_5b7605ef2d_1166 = value_1166
                                                                    _roots.scopes[-1].append(local_t2p_l2533_5b7605ef2d_1166)
                                                                with _roots.heap.statement_context:
                                                                    value_1168 = local_t2p_l2531_6034daefbf_1153
                                                                    value_1169 = _Cell(value_1168)
                                                                    _stmt_stack[-1].append(value_1169)
                                                                    value_1170 = local_t2p_l2532_1399c4c736_1162
                                                                    value_1171 = _Cell(value_1170)
                                                                    _stmt_stack[-1].append(value_1171)
                                                                    value_1172 = local_t2p_l2533_5b7605ef2d_1166
                                                                    value_1173 = _Cell(value_1172)
                                                                    _stmt_stack[-1].append(value_1173)
                                                                    value_1174 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1174)
                                                                    value_1175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1169, value_1171, value_1173, value_1174)
                                                                value_1176 = local_t2p_l2533_5b7605ef2d_1166
                                                                value_1177 = value_1176
                                                            value_1178 = _roots.keep(value_1177)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1179 = local_t2p_l2496_cc2474c345_675.get()
                                                                _stmt_stack[-1].append(value_1179)
                                                                value_1180 = _Cell(value_1179)
                                                                _stmt_stack[-1].append(value_1180)
                                                                value_1181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1180)
                                                                _stmt_stack[-1].append(value_1181)
                                                                local_t2p_l2534_59802df045_1181 = value_1181
                                                                _roots.scopes[-1].append(local_t2p_l2534_59802df045_1181)
                                                            with _roots.heap.statement_context:
                                                                value_1183 = local_t2p_l2518_949e473cf3_996.get()
                                                                _stmt_stack[-1].append(value_1183)
                                                                value_1184 = _Cell(value_1183)
                                                                _stmt_stack[-1].append(value_1184)
                                                                value_1185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1184)
                                                                _stmt_stack[-1].append(value_1185)
                                                                value_1186 = _Cell(value_1185)
                                                                _stmt_stack[-1].append(value_1186)
                                                                value_1187 = 2.0
                                                                value_1188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1187,))
                                                                _stmt_stack[-1].append(value_1188)
                                                                value_1189 = _Cell(value_1188)
                                                                _stmt_stack[-1].append(value_1189)
                                                                value_1190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_1186, value_1189)
                                                                _stmt_stack[-1].append(value_1190)
                                                                value_1191 = _Cell(value_1190)
                                                                _stmt_stack[-1].append(value_1191)
                                                                value_1192 = 1.0
                                                                value_1193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1192,))
                                                                _stmt_stack[-1].append(value_1193)
                                                                value_1194 = _Cell(value_1193)
                                                                _stmt_stack[-1].append(value_1194)
                                                                value_1195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1191, value_1194)
                                                                _stmt_stack[-1].append(value_1195)
                                                                local_t2p_l2535_f6d4c1648e_1195 = value_1195
                                                                _roots.scopes[-1].append(local_t2p_l2535_f6d4c1648e_1195)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1197 = local_t2p_l2521_f60809a409_1032
                                                                    value_1198 = _Cell(value_1197)
                                                                    _stmt_stack[-1].append(value_1198)
                                                                    value_1199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1198)
                                                                    _stmt_stack[-1].append(value_1199)
                                                                    local_t2p_l2536_8bc1e3e160_1199 = value_1199
                                                                    _roots.scopes[-1].append(local_t2p_l2536_8bc1e3e160_1199)
                                                                with _roots.heap.statement_context:
                                                                    value_1201 = local_t2p_l2534_59802df045_1181
                                                                    value_1202 = _Cell(value_1201)
                                                                    _stmt_stack[-1].append(value_1202)
                                                                    value_1203 = local_t2p_l2535_f6d4c1648e_1195
                                                                    value_1204 = _Cell(value_1203)
                                                                    _stmt_stack[-1].append(value_1204)
                                                                    value_1205 = local_t2p_l2536_8bc1e3e160_1199
                                                                    value_1206 = _Cell(value_1205)
                                                                    _stmt_stack[-1].append(value_1206)
                                                                    value_1207 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1207)
                                                                    value_1208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1202, value_1204, value_1206, value_1207)
                                                                value_1209 = local_t2p_l2536_8bc1e3e160_1199
                                                                value_1210 = value_1209
                                                            value_1211 = _roots.keep(value_1210)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1212 = local_t2p_l2497_7055b39e26_679.get()
                                                                    _stmt_stack[-1].append(value_1212)
                                                                    value_1213 = _Cell(value_1212)
                                                                    _stmt_stack[-1].append(value_1213)
                                                                    value_1214 = _Cell("runningStart")
                                                                    _stmt_stack[-1].append(value_1214)
                                                                    value_1215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1213, value_1214)
                                                                    _stmt_stack[-1].append(value_1215)
                                                                    local_t2p_l2537_b88b4154ab_1215 = value_1215
                                                                    _roots.scopes[-1].append(local_t2p_l2537_b88b4154ab_1215)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1217 = local_t2p_l2537_b88b4154ab_1215
                                                                        value_1218 = _Cell(value_1217)
                                                                        _stmt_stack[-1].append(value_1218)
                                                                        value_1219 = local_t2p_l2521_f60809a409_1032
                                                                        value_1220 = _Cell(value_1219)
                                                                        _stmt_stack[-1].append(value_1220)
                                                                        value_1221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1220)
                                                                        _stmt_stack[-1].append(value_1221)
                                                                        value_1222 = _Cell(value_1221)
                                                                        _stmt_stack[-1].append(value_1222)
                                                                        value_1223 = local_t2p_l2425_df8ff3e925_51.get()
                                                                        _stmt_stack[-1].append(value_1223)
                                                                        value_1224 = _Cell(value_1223)
                                                                        _stmt_stack[-1].append(value_1224)
                                                                        value_1225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1222, value_1224)
                                                                        _stmt_stack[-1].append(value_1225)
                                                                        value_1226 = _Cell(value_1225)
                                                                        _stmt_stack[-1].append(value_1226)
                                                                        value_1227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1218, value_1226)
                                                                        _stmt_stack[-1].append(value_1227)
                                                                        local_t2p_l2538_280bc3d4f9_1227 = value_1227
                                                                        _roots.scopes[-1].append(local_t2p_l2538_280bc3d4f9_1227)
                                                                    with _roots.heap.statement_context:
                                                                        value_1229 = local_t2p_l2497_7055b39e26_679.get()
                                                                        _stmt_stack[-1].append(value_1229)
                                                                        value_1230 = _Cell(value_1229)
                                                                        _stmt_stack[-1].append(value_1230)
                                                                        value_1231 = local_t2p_l2538_280bc3d4f9_1227
                                                                        value_1232 = _Cell(value_1231)
                                                                        _stmt_stack[-1].append(value_1232)
                                                                        value_1233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1230, value_1232)
                                                                    value_1234 = local_t2p_l2538_280bc3d4f9_1227
                                                                    value_1235 = value_1234
                                                                value_1236 = _roots.keep(value_1235)
                                                            value_1237 = _roots.keep(value_1236)
                                            value_1021()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1238():
                                                _stmt_stack.append([])
                                                try:
                                                    value_1239 = local_t2p_l2518_949e473cf3_996.get()
                                                    _stmt_stack[-1].append(value_1239)
                                                    value_1240 = _Cell(value_1239)
                                                    _stmt_stack[-1].append(value_1240)
                                                    value_1241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_1240)
                                                    _stmt_stack[-1].append(value_1241)
                                                    local_t2p_l2518_949e473cf3_996.value = value_1241
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_1242 = local_t2p_l2518_949e473cf3_996.get()
                                                            _stmt_stack[-1].append(value_1242)
                                                            value_1243 = _Cell(value_1242)
                                                            _stmt_stack[-1].append(value_1243)
                                                            value_1244 = _Cell("i")
                                                            _stmt_stack[-1].append(value_1244)
                                                            value_1245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1243, value_1244)
                                                            _stmt_stack[-1].append(value_1245)
                                                            value_1246 = _Cell(value_1245)
                                                            _stmt_stack[-1].append(value_1246)
                                                            value_1247 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1246)
                                                            _stmt_stack[-1].append(value_1247)
                                                            local_t2p_l2539_daa7cef0fa_1247 = value_1247
                                                            _roots.scopes[-1].append(local_t2p_l2539_daa7cef0fa_1247)
                                                        with _roots.heap.statement_context:
                                                            value_1249 = local_t2p_l2539_daa7cef0fa_1247
                                                            value_1250 = _Cell(value_1249)
                                                            _stmt_stack[-1].append(value_1250)
                                                            value_1251 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_1251)
                                                            value_1252 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1250, value_1251)
                                                            _stmt_stack[-1].append(value_1252)
                                                            local_t2p_l2540_b2f77fab54_1252 = value_1252
                                                            _roots.scopes[-1].append(local_t2p_l2540_b2f77fab54_1252)
                                                        with _roots.heap.statement_context:
                                                            value_1254 = local_t2p_l2518_949e473cf3_996.get()
                                                            _stmt_stack[-1].append(value_1254)
                                                            value_1255 = _Cell(value_1254)
                                                            _stmt_stack[-1].append(value_1255)
                                                            value_1256 = local_t2p_l2540_b2f77fab54_1252
                                                            value_1257 = _Cell(value_1256)
                                                            _stmt_stack[-1].append(value_1257)
                                                            value_1258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1255, value_1257)
                                                        value_1259 = local_t2p_l2539_daa7cef0fa_1247
                                                        value_1260 = value_1259
                                            value_1238()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        _stmt_stack.append([])
                        try:
                            value_1261 = local_t2p_l2498_a9388efdb3_683
                            value_1262 = _Cell(value_1261)
                            _stmt_stack[-1].append(value_1262)
                            value_1263 = local_t2p_l2411_6b69dab564_2.get()
                            _stmt_stack[-1].append(value_1263)
                            value_1264 = _Cell(value_1263)
                            _stmt_stack[-1].append(value_1264)
                            value_1265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1264)
                            _stmt_stack[-1].append(value_1265)
                            value_1266 = _Cell(value_1265)
                            _stmt_stack[-1].append(value_1266)
                            value_1267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1267)
                            value_1268 = _Cell(value_1267)
                            _stmt_stack[-1].append(value_1268)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1269 = local_t2p_l2418_b1236133c1_16.get()
                                    _stmt_stack[-1].append(value_1269)
                                    value_1270 = _Cell(value_1269)
                                    _stmt_stack[-1].append(value_1270)
                                    value_1271 = local_t2p_l2496_cc2474c345_675.get()
                                    _stmt_stack[-1].append(value_1271)
                                    value_1272 = _Cell(value_1271)
                                    _stmt_stack[-1].append(value_1272)
                                    value_1273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1272)
                                    _stmt_stack[-1].append(value_1273)
                                    value_1274 = _Cell(value_1273)
                                    _stmt_stack[-1].append(value_1274)
                                    value_1275 = local_t2p_l2421_01107d367e_31.get()
                                    _stmt_stack[-1].append(value_1275)
                                    value_1276 = _Cell(value_1275)
                                    _stmt_stack[-1].append(value_1276)
                                    value_1277 = _roots.keep(_Vector([value_1270, value_1274, value_1276], 3))
                                    local_t2p_l2541_83c3150047_1277 = _roots.bind(_Cell(value_1277))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1279 = _roots.keep(local_t2p_l2541_83c3150047_1277)
                                value_1280 = value_1279
                            value_1281 = _Cell(value_1280)
                            _stmt_stack[-1].append(value_1281)
                            value_1282 = _Cell("createLazyMeasurementsView")
                            _stmt_stack[-1].append(value_1282)
                            value_1283 = _Cell(True)
                            _stmt_stack[-1].append(value_1283)
                            value_1284 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1266, value_1268, value_1281, value_1282, value_1283)
                            _stmt_stack[-1].append(value_1284)
                            value_1285 = _Cell(value_1284)
                            _stmt_stack[-1].append(value_1285)
                            value_1286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1262, value_1285)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_1287 = local_t2p_l2410_073e2042a6_1.get()
                                    local_t2p_l2542_315eb7567c_1287 = value_1287
                                    _roots.scopes[-1].append(local_t2p_l2542_315eb7567c_1287)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_1289 = "measurementsCache"
                                    value_1290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1289,))
                                    local_t2p_l2543_a58e259603_1290 = value_1290
                                    _roots.scopes[-1].append(local_t2p_l2543_a58e259603_1290)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1292 = local_t2p_l2498_a9388efdb3_683
                                        value_1293 = _Cell(value_1292)
                                        _stmt_stack[-1].append(value_1293)
                                        value_1294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1293)
                                        _stmt_stack[-1].append(value_1294)
                                        local_t2p_l2544_88d7b321d3_1294 = value_1294
                                        _roots.scopes[-1].append(local_t2p_l2544_88d7b321d3_1294)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1296 = local_t2p_l2542_315eb7567c_1287
                                        value_1297 = _Cell(value_1296)
                                        _stmt_stack[-1].append(value_1297)
                                        value_1298 = local_t2p_l2543_a58e259603_1290
                                        value_1299 = _Cell(value_1298)
                                        _stmt_stack[-1].append(value_1299)
                                        value_1300 = local_t2p_l2544_88d7b321d3_1294
                                        value_1301 = _Cell(value_1300)
                                        _stmt_stack[-1].append(value_1301)
                                        value_1302 = _Cell(True)
                                        _stmt_stack[-1].append(value_1302)
                                        value_1303 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1297, value_1299, value_1301, value_1302)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1304 = local_t2p_l2544_88d7b321d3_1294
                                    value_1305 = value_1304
                                value_1306 = _roots.keep(value_1305)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1307 = local_t2p_l2498_a9388efdb3_683
                            value_1308 = _Cell(value_1307)
                            _stmt_stack[-1].append(value_1308)
                            value_1309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1308)
                            _stmt_stack[-1].append(value_1309)
                            raise _Return(value_1309)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_1310 = local_t2p_l2428_80b17c7690_63.get()
                _stmt_stack[-1].append(value_1310)
                value_1311 = _Cell(value_1310)
                _stmt_stack[-1].append(value_1311)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1312 = local_t2p_l2410_073e2042a6_1.get()
                        _stmt_stack[-1].append(value_1312)
                        value_1313 = _Cell(value_1312)
                        _stmt_stack[-1].append(value_1313)
                        value_1314 = _Cell("measurementsCache")
                        _stmt_stack[-1].append(value_1314)
                        value_1315 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1313, value_1314)
                        _stmt_stack[-1].append(value_1315)
                        local_t2p_l2545_8807af011f_1315 = value_1315
                        _roots.scopes[-1].append(local_t2p_l2545_8807af011f_1315)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1317 = local_t2p_l2545_8807af011f_1315
                        value_1318 = _Cell(value_1317)
                        _stmt_stack[-1].append(value_1318)
                        value_1319 = "slice"
                        value_1320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1319,))
                        _stmt_stack[-1].append(value_1320)
                        value_1321 = _Cell(value_1320)
                        _stmt_stack[-1].append(value_1321)
                        value_1322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1318, value_1321)
                        _stmt_stack[-1].append(value_1322)
                        local_t2p_l2546_dce6c42f17_1322 = value_1322
                        _roots.scopes[-1].append(local_t2p_l2546_dce6c42f17_1322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1324 = local_t2p_l2545_8807af011f_1315
                        value_1325 = _Cell(value_1324)
                        _stmt_stack[-1].append(value_1325)
                        value_1326 = local_t2p_l2546_dce6c42f17_1322
                        value_1327 = _Cell(value_1326)
                        _stmt_stack[-1].append(value_1327)
                        value_1328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1325, value_1327)
                        _stmt_stack[-1].append(value_1328)
                        local_t2p_l2547_3033cc2a87_1328 = value_1328
                        _roots.scopes[-1].append(local_t2p_l2547_3033cc2a87_1328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1330 = local_t2p_l2547_3033cc2a87_1328
                    value_1331 = _Cell(value_1330)
                    _stmt_stack[-1].append(value_1331)
                    value_1332 = local_t2p_l2545_8807af011f_1315
                    value_1333 = _Cell(value_1332)
                    _stmt_stack[-1].append(value_1333)
                    value_1334 = local_t2p_l2546_dce6c42f17_1322
                    value_1335 = _Cell(value_1334)
                    _stmt_stack[-1].append(value_1335)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1336 = 0.0
                            value_1337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1336,))
                            _stmt_stack[-1].append(value_1337)
                            value_1338 = _Cell(value_1337)
                            _stmt_stack[-1].append(value_1338)
                            value_1339 = local_t2p_l2427_473be28c5c_59.get()
                            _stmt_stack[-1].append(value_1339)
                            value_1340 = _Cell(value_1339)
                            _stmt_stack[-1].append(value_1340)
                            value_1341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1340)
                            _stmt_stack[-1].append(value_1341)
                            value_1342 = _Cell(value_1341)
                            _stmt_stack[-1].append(value_1342)
                            value_1343 = _roots.keep(_Vector([value_1338, value_1342], 2))
                            local_t2p_l2548_f7114f6555_1343 = _roots.bind(_Cell(value_1343))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1345 = _roots.keep(local_t2p_l2548_f7114f6555_1343)
                        value_1346 = value_1345
                    value_1347 = _Cell(value_1346)
                    _stmt_stack[-1].append(value_1347)
                    value_1348 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1331, value_1333, value_1335, value_1347)
                    _stmt_stack[-1].append(value_1348)
                    value_1349 = value_1348
                value_1350 = _Cell(value_1349)
                _stmt_stack[-1].append(value_1350)
                value_1351 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1311, value_1350)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1352 = local_t2p_l2429_f0a598bf9f_67.get()
                _stmt_stack[-1].append(value_1352)
                value_1353 = _Cell(value_1352)
                _stmt_stack[-1].append(value_1353)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1354 = _Cell("Array")
                        _stmt_stack[-1].append(value_1354)
                        value_1355 = _Cell(True)
                        _stmt_stack[-1].append(value_1355)
                        value_1356 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1354, value_1355)
                        _stmt_stack[-1].append(value_1356)
                        value_1357 = _Cell(value_1356)
                        _stmt_stack[-1].append(value_1357)
                        with _roots.heap.scope_context:
                            try:
                                value_1358 = local_t2p_l2423_81d544b1c5_41.get()
                                value_1359 = _Cell(value_1358)
                                value_1360 = _Vector([value_1359], 1)
                                local_t2p_l2549_8e839331d5_1360 = _roots.bind(_Cell(value_1360))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1362 = _roots.keep(local_t2p_l2549_8e839331d5_1360)
                            value_1363 = value_1362
                        value_1364 = _Cell(value_1363)
                        _stmt_stack[-1].append(value_1364)
                        value_1365 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_1357, value_1364)
                        _stmt_stack[-1].append(value_1365)
                        local_t2p_l2550_631005aba6_1365 = value_1365
                        _roots.scopes[-1].append(local_t2p_l2550_631005aba6_1365)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1367 = local_t2p_l2550_631005aba6_1365
                        value_1368 = _Cell(value_1367)
                        _stmt_stack[-1].append(value_1368)
                        value_1369 = "fill"
                        value_1370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1369,))
                        _stmt_stack[-1].append(value_1370)
                        value_1371 = _Cell(value_1370)
                        _stmt_stack[-1].append(value_1371)
                        value_1372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1368, value_1371)
                        _stmt_stack[-1].append(value_1372)
                        local_t2p_l2551_8c75d7a2aa_1372 = value_1372
                        _roots.scopes[-1].append(local_t2p_l2551_8c75d7a2aa_1372)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1374 = local_t2p_l2550_631005aba6_1365
                        value_1375 = _Cell(value_1374)
                        _stmt_stack[-1].append(value_1375)
                        value_1376 = local_t2p_l2551_8c75d7a2aa_1372
                        value_1377 = _Cell(value_1376)
                        _stmt_stack[-1].append(value_1377)
                        value_1378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1375, value_1377)
                        _stmt_stack[-1].append(value_1378)
                        local_t2p_l2552_532de5ce98_1378 = value_1378
                        _roots.scopes[-1].append(local_t2p_l2552_532de5ce98_1378)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1380 = local_t2p_l2552_532de5ce98_1378
                    value_1381 = _Cell(value_1380)
                    _stmt_stack[-1].append(value_1381)
                    value_1382 = local_t2p_l2550_631005aba6_1365
                    value_1383 = _Cell(value_1382)
                    _stmt_stack[-1].append(value_1383)
                    value_1384 = local_t2p_l2551_8c75d7a2aa_1372
                    value_1385 = _Cell(value_1384)
                    _stmt_stack[-1].append(value_1385)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_1386 = 0.0
                                    value_1387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1386,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_1388)
                                value_1389 = value_1388
                            value_1390 = _Cell(value_1389)
                            _stmt_stack[-1].append(value_1390)
                            value_1391 = _roots.keep(_Vector([value_1390], 1))
                            local_t2p_l2553_eb9a87f8f5_1391 = _roots.bind(_Cell(value_1391))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1393 = _roots.keep(local_t2p_l2553_eb9a87f8f5_1391)
                        value_1394 = value_1393
                    value_1395 = _Cell(value_1394)
                    _stmt_stack[-1].append(value_1395)
                    value_1396 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1381, value_1383, value_1385, value_1395)
                    _stmt_stack[-1].append(value_1396)
                    value_1397 = value_1396
                value_1398 = _Cell(value_1397)
                _stmt_stack[-1].append(value_1398)
                value_1399 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1353, value_1398)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1400 = local_t2p_l2430_32489bd4f0_71.get()
                _stmt_stack[-1].append(value_1400)
                value_1401 = _Cell(value_1400)
                _stmt_stack[-1].append(value_1401)
                value_1402 = _Cell("Float64Array")
                _stmt_stack[-1].append(value_1402)
                value_1403 = _Cell(True)
                _stmt_stack[-1].append(value_1403)
                value_1404 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1402, value_1403)
                _stmt_stack[-1].append(value_1404)
                value_1405 = _Cell(value_1404)
                _stmt_stack[-1].append(value_1405)
                with _roots.heap.scope_context:
                    try:
                        value_1406 = local_t2p_l2423_81d544b1c5_41.get()
                        value_1407 = _Cell(value_1406)
                        value_1408 = _Vector([value_1407], 1)
                        local_t2p_l2554_6908a723ec_1408 = _roots.bind(_Cell(value_1408))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1410 = _roots.keep(local_t2p_l2554_6908a723ec_1408)
                    value_1411 = value_1410
                value_1412 = _Cell(value_1411)
                _stmt_stack[-1].append(value_1412)
                value_1413 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_1405, value_1412)
                _stmt_stack[-1].append(value_1413)
                value_1414 = _Cell(value_1413)
                _stmt_stack[-1].append(value_1414)
                value_1415 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1401, value_1414)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1416 = local_t2p_l2431_5391f508e6_75.get()
                _stmt_stack[-1].append(value_1416)
                value_1417 = _Cell(value_1416)
                _stmt_stack[-1].append(value_1417)
                value_1418 = 0.0
                value_1419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1418,))
                _stmt_stack[-1].append(value_1419)
                value_1420 = _Cell(value_1419)
                _stmt_stack[-1].append(value_1420)
                value_1421 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1417, value_1420)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1422 = _Cell("m")
                        _stmt_stack[-1].append(value_1422)
                        value_1423 = _Cell(True)
                        _stmt_stack[-1].append(value_1423)
                        value_1424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1422, value_1423)
                        _stmt_stack[-1].append(value_1424)
                        local_t2p_l2555_01ba3e12d7_1424 = _roots.bind(_Cell(value_1424))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1426 = local_t2p_l2555_01ba3e12d7_1424.get()
                        _stmt_stack[-1].append(value_1426)
                        value_1427 = _Cell(value_1426)
                        _stmt_stack[-1].append(value_1427)
                        value_1428 = 0.0
                        value_1429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1428,))
                        _stmt_stack[-1].append(value_1429)
                        value_1430 = _Cell(value_1429)
                        _stmt_stack[-1].append(value_1430)
                        value_1431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1427, value_1430)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1432 = local_t2p_l2555_01ba3e12d7_1424.get()
                        _stmt_stack[-1].append(value_1432)
                        value_1433 = _Cell(value_1432)
                        _stmt_stack[-1].append(value_1433)
                        value_1434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_1433)
                        _stmt_stack[-1].append(value_1434)
                        local_t2p_l2555_01ba3e12d7_1424.value = value_1434
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_1435 = local_t2p_l2555_01ba3e12d7_1424.get()
                                _stmt_stack[-1].append(value_1435)
                                value_1436 = _Cell(value_1435)
                                _stmt_stack[-1].append(value_1436)
                                value_1437 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1436)
                                _stmt_stack[-1].append(value_1437)
                                value_1438 = _Cell(value_1437)
                                _stmt_stack[-1].append(value_1438)
                                value_1439 = local_t2p_l2427_473be28c5c_59.get()
                                _stmt_stack[-1].append(value_1439)
                                value_1440 = _Cell(value_1439)
                                _stmt_stack[-1].append(value_1440)
                                value_1441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1440)
                                _stmt_stack[-1].append(value_1441)
                                value_1442 = _Cell(value_1441)
                                _stmt_stack[-1].append(value_1442)
                                value_1443 = _Cell("Lt")
                                _stmt_stack[-1].append(value_1443)
                                value_1444 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1438, value_1442, value_1443)
                                value_1445 = value_1444
                                value_1446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1445,))
                                _stmt_stack[-1].append(value_1446)
                                value_1447 = _Cell(value_1446)
                                _stmt_stack[-1].append(value_1447)
                                value_1448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1447)
                                value_1449 = value_1448
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_1449:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1450 = _Cell("item")
                                        _stmt_stack[-1].append(value_1450)
                                        value_1451 = _Cell(False)
                                        _stmt_stack[-1].append(value_1451)
                                        value_1452 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1450, value_1451)
                                        _stmt_stack[-1].append(value_1452)
                                        local_t2p_l2556_2afbeb431a_1452 = _roots.bind(_Cell(value_1452))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1454 = local_t2p_l2556_2afbeb431a_1452.get()
                                        _stmt_stack[-1].append(value_1454)
                                        value_1455 = _Cell(value_1454)
                                        _stmt_stack[-1].append(value_1455)
                                        value_1456 = local_t2p_l2428_80b17c7690_63.get()
                                        _stmt_stack[-1].append(value_1456)
                                        value_1457 = _Cell(value_1456)
                                        _stmt_stack[-1].append(value_1457)
                                        value_1458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1457)
                                        _stmt_stack[-1].append(value_1458)
                                        value_1459 = _Cell(value_1458)
                                        _stmt_stack[-1].append(value_1459)
                                        value_1460 = local_t2p_l2555_01ba3e12d7_1424.get()
                                        _stmt_stack[-1].append(value_1460)
                                        value_1461 = _Cell(value_1460)
                                        _stmt_stack[-1].append(value_1461)
                                        value_1462 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1461)
                                        _stmt_stack[-1].append(value_1462)
                                        value_1463 = _Cell(value_1462)
                                        _stmt_stack[-1].append(value_1463)
                                        value_1464 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1459, value_1463)
                                        _stmt_stack[-1].append(value_1464)
                                        value_1465 = _Cell(value_1464)
                                        _stmt_stack[-1].append(value_1465)
                                        value_1466 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1455, value_1465)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_1467 = local_t2p_l2556_2afbeb431a_1452.get()
                                        _stmt_stack[-1].append(value_1467)
                                        value_1468 = _Cell(value_1467)
                                        _stmt_stack[-1].append(value_1468)
                                        value_1469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1468)
                                        _stmt_stack[-1].append(value_1469)
                                        value_1470 = _Cell(value_1469)
                                        _stmt_stack[-1].append(value_1470)
                                        value_1471 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1470)
                                        if value_1471:
                                            def value_1472():
                                                with _roots.heap.statement_context:
                                                    value_1473 = local_t2p_l2429_f0a598bf9f_67.get()
                                                    _stmt_stack[-1].append(value_1473)
                                                    value_1474 = _Cell(value_1473)
                                                    _stmt_stack[-1].append(value_1474)
                                                    value_1475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1474)
                                                    _stmt_stack[-1].append(value_1475)
                                                    value_1476 = _Cell(value_1475)
                                                    _stmt_stack[-1].append(value_1476)
                                                    value_1477 = local_t2p_l2556_2afbeb431a_1452.get()
                                                    _stmt_stack[-1].append(value_1477)
                                                    value_1478 = _Cell(value_1477)
                                                    _stmt_stack[-1].append(value_1478)
                                                    value_1479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1478)
                                                    _stmt_stack[-1].append(value_1479)
                                                    value_1480 = _Cell(value_1479)
                                                    _stmt_stack[-1].append(value_1480)
                                                    value_1481 = _Cell("lane")
                                                    _stmt_stack[-1].append(value_1481)
                                                    value_1482 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1480, value_1481)
                                                    _stmt_stack[-1].append(value_1482)
                                                    value_1483 = _Cell(value_1482)
                                                    _stmt_stack[-1].append(value_1483)
                                                    value_1484 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1476, value_1483)
                                                    _stmt_stack[-1].append(value_1484)
                                                    value_1485 = _Cell(value_1484)
                                                    _stmt_stack[-1].append(value_1485)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_1486 = 0.0
                                                            value_1487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1486,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_1488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1488)
                                                        value_1489 = value_1488
                                                    value_1490 = _Cell(value_1489)
                                                    _stmt_stack[-1].append(value_1490)
                                                    value_1491 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1485, value_1490)
                                                    value_1492 = value_1491
                                                    value_1493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1492,))
                                                    _stmt_stack[-1].append(value_1493)
                                                    value_1494 = _Cell(value_1493)
                                                    _stmt_stack[-1].append(value_1494)
                                                    value_1495 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1494)
                                                    if value_1495:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1496 = local_t2p_l2431_5391f508e6_75.get()
                                                                    _stmt_stack[-1].append(value_1496)
                                                                    value_1497 = _Cell(value_1496)
                                                                    _stmt_stack[-1].append(value_1497)
                                                                    value_1498 = _Cell("filledLanes")
                                                                    _stmt_stack[-1].append(value_1498)
                                                                    value_1499 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1497, value_1498)
                                                                    _stmt_stack[-1].append(value_1499)
                                                                    value_1500 = _Cell(value_1499)
                                                                    _stmt_stack[-1].append(value_1500)
                                                                    value_1501 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1500)
                                                                    _stmt_stack[-1].append(value_1501)
                                                                    local_t2p_l2557_445ce459ce_1501 = value_1501
                                                                    _roots.scopes[-1].append(local_t2p_l2557_445ce459ce_1501)
                                                                with _roots.heap.statement_context:
                                                                    value_1503 = local_t2p_l2557_445ce459ce_1501
                                                                    value_1504 = _Cell(value_1503)
                                                                    _stmt_stack[-1].append(value_1504)
                                                                    value_1505 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_1505)
                                                                    value_1506 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1504, value_1505)
                                                                    _stmt_stack[-1].append(value_1506)
                                                                    local_t2p_l2558_a8d147778b_1506 = value_1506
                                                                    _roots.scopes[-1].append(local_t2p_l2558_a8d147778b_1506)
                                                                with _roots.heap.statement_context:
                                                                    value_1508 = local_t2p_l2431_5391f508e6_75.get()
                                                                    _stmt_stack[-1].append(value_1508)
                                                                    value_1509 = _Cell(value_1508)
                                                                    _stmt_stack[-1].append(value_1509)
                                                                    value_1510 = local_t2p_l2558_a8d147778b_1506
                                                                    value_1511 = _Cell(value_1510)
                                                                    _stmt_stack[-1].append(value_1511)
                                                                    value_1512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1509, value_1511)
                                                                value_1513 = local_t2p_l2557_445ce459ce_1501
                                                                value_1514 = value_1513
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1515 = local_t2p_l2429_f0a598bf9f_67.get()
                                                            _stmt_stack[-1].append(value_1515)
                                                            value_1516 = _Cell(value_1515)
                                                            _stmt_stack[-1].append(value_1516)
                                                            value_1517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1516)
                                                            _stmt_stack[-1].append(value_1517)
                                                            local_t2p_l2559_02f5992d46_1517 = value_1517
                                                            _roots.scopes[-1].append(local_t2p_l2559_02f5992d46_1517)
                                                        with _roots.heap.statement_context:
                                                            value_1519 = local_t2p_l2556_2afbeb431a_1452.get()
                                                            _stmt_stack[-1].append(value_1519)
                                                            value_1520 = _Cell(value_1519)
                                                            _stmt_stack[-1].append(value_1520)
                                                            value_1521 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1520)
                                                            _stmt_stack[-1].append(value_1521)
                                                            value_1522 = _Cell(value_1521)
                                                            _stmt_stack[-1].append(value_1522)
                                                            value_1523 = _Cell("lane")
                                                            _stmt_stack[-1].append(value_1523)
                                                            value_1524 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1522, value_1523)
                                                            _stmt_stack[-1].append(value_1524)
                                                            local_t2p_l2560_5c25be2b10_1524 = value_1524
                                                            _roots.scopes[-1].append(local_t2p_l2560_5c25be2b10_1524)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1526 = local_t2p_l2555_01ba3e12d7_1424.get()
                                                                _stmt_stack[-1].append(value_1526)
                                                                value_1527 = _Cell(value_1526)
                                                                _stmt_stack[-1].append(value_1527)
                                                                value_1528 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1527)
                                                                _stmt_stack[-1].append(value_1528)
                                                                local_t2p_l2561_a57989ca00_1528 = value_1528
                                                                _roots.scopes[-1].append(local_t2p_l2561_a57989ca00_1528)
                                                            with _roots.heap.statement_context:
                                                                value_1530 = local_t2p_l2559_02f5992d46_1517
                                                                value_1531 = _Cell(value_1530)
                                                                _stmt_stack[-1].append(value_1531)
                                                                value_1532 = local_t2p_l2560_5c25be2b10_1524
                                                                value_1533 = _Cell(value_1532)
                                                                _stmt_stack[-1].append(value_1533)
                                                                value_1534 = local_t2p_l2561_a57989ca00_1528
                                                                value_1535 = _Cell(value_1534)
                                                                _stmt_stack[-1].append(value_1535)
                                                                value_1536 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1536)
                                                                value_1537 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1531, value_1533, value_1535, value_1536)
                                                            value_1538 = local_t2p_l2561_a57989ca00_1528
                                                            value_1539 = value_1538
                                                        value_1540 = _roots.keep(value_1539)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1541 = local_t2p_l2430_32489bd4f0_71.get()
                                                            _stmt_stack[-1].append(value_1541)
                                                            value_1542 = _Cell(value_1541)
                                                            _stmt_stack[-1].append(value_1542)
                                                            value_1543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1542)
                                                            _stmt_stack[-1].append(value_1543)
                                                            local_t2p_l2562_38437dc815_1543 = value_1543
                                                            _roots.scopes[-1].append(local_t2p_l2562_38437dc815_1543)
                                                        with _roots.heap.statement_context:
                                                            value_1545 = local_t2p_l2556_2afbeb431a_1452.get()
                                                            _stmt_stack[-1].append(value_1545)
                                                            value_1546 = _Cell(value_1545)
                                                            _stmt_stack[-1].append(value_1546)
                                                            value_1547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1546)
                                                            _stmt_stack[-1].append(value_1547)
                                                            value_1548 = _Cell(value_1547)
                                                            _stmt_stack[-1].append(value_1548)
                                                            value_1549 = _Cell("lane")
                                                            _stmt_stack[-1].append(value_1549)
                                                            value_1550 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1548, value_1549)
                                                            _stmt_stack[-1].append(value_1550)
                                                            local_t2p_l2563_945700f8cb_1550 = value_1550
                                                            _roots.scopes[-1].append(local_t2p_l2563_945700f8cb_1550)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1552 = local_t2p_l2556_2afbeb431a_1452.get()
                                                                _stmt_stack[-1].append(value_1552)
                                                                value_1553 = _Cell(value_1552)
                                                                _stmt_stack[-1].append(value_1553)
                                                                value_1554 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1553)
                                                                _stmt_stack[-1].append(value_1554)
                                                                value_1555 = _Cell(value_1554)
                                                                _stmt_stack[-1].append(value_1555)
                                                                value_1556 = _Cell("end")
                                                                _stmt_stack[-1].append(value_1556)
                                                                value_1557 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1555, value_1556)
                                                                _stmt_stack[-1].append(value_1557)
                                                                local_t2p_l2564_b16b5e73f4_1557 = value_1557
                                                                _roots.scopes[-1].append(local_t2p_l2564_b16b5e73f4_1557)
                                                            with _roots.heap.statement_context:
                                                                value_1559 = local_t2p_l2562_38437dc815_1543
                                                                value_1560 = _Cell(value_1559)
                                                                _stmt_stack[-1].append(value_1560)
                                                                value_1561 = local_t2p_l2563_945700f8cb_1550
                                                                value_1562 = _Cell(value_1561)
                                                                _stmt_stack[-1].append(value_1562)
                                                                value_1563 = local_t2p_l2564_b16b5e73f4_1557
                                                                value_1564 = _Cell(value_1563)
                                                                _stmt_stack[-1].append(value_1564)
                                                                value_1565 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1565)
                                                                value_1566 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1560, value_1562, value_1564, value_1565)
                                                            value_1567 = local_t2p_l2564_b16b5e73f4_1557
                                                            value_1568 = value_1567
                                                        value_1569 = _roots.keep(value_1568)
                                            value_1472()
                                        else:
                                            pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_1570 = local_t2p_l2555_01ba3e12d7_1424.get()
                                    _stmt_stack[-1].append(value_1570)
                                    value_1571 = _Cell(value_1570)
                                    _stmt_stack[-1].append(value_1571)
                                    value_1572 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_1571)
                                    _stmt_stack[-1].append(value_1572)
                                    local_t2p_l2555_01ba3e12d7_1424.value = value_1572
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_1573 = local_t2p_l2555_01ba3e12d7_1424.get()
                                            _stmt_stack[-1].append(value_1573)
                                            value_1574 = _Cell(value_1573)
                                            _stmt_stack[-1].append(value_1574)
                                            value_1575 = _Cell("m")
                                            _stmt_stack[-1].append(value_1575)
                                            value_1576 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1574, value_1575)
                                            _stmt_stack[-1].append(value_1576)
                                            value_1577 = _Cell(value_1576)
                                            _stmt_stack[-1].append(value_1577)
                                            value_1578 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1577)
                                            _stmt_stack[-1].append(value_1578)
                                            local_t2p_l2565_90f0dea003_1578 = value_1578
                                            _roots.scopes[-1].append(local_t2p_l2565_90f0dea003_1578)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1580 = local_t2p_l2565_90f0dea003_1578
                                            value_1581 = _Cell(value_1580)
                                            _stmt_stack[-1].append(value_1581)
                                            value_1582 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_1582)
                                            value_1583 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1581, value_1582)
                                            _stmt_stack[-1].append(value_1583)
                                            local_t2p_l2566_a0bd36453a_1583 = value_1583
                                            _roots.scopes[-1].append(local_t2p_l2566_a0bd36453a_1583)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1585 = local_t2p_l2555_01ba3e12d7_1424.get()
                                            _stmt_stack[-1].append(value_1585)
                                            value_1586 = _Cell(value_1585)
                                            _stmt_stack[-1].append(value_1586)
                                            value_1587 = local_t2p_l2566_a0bd36453a_1583
                                            value_1588 = _Cell(value_1587)
                                            _stmt_stack[-1].append(value_1588)
                                            value_1589 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1586, value_1588)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1590 = local_t2p_l2565_90f0dea003_1578
                                        value_1591 = value_1590
                                except (_Return, _Thrown) as _stmt_error:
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
                                continue
                            except _Break:
                                break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1592 = _Cell("i")
                        _stmt_stack[-1].append(value_1592)
                        value_1593 = _Cell(True)
                        _stmt_stack[-1].append(value_1593)
                        value_1594 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1592, value_1593)
                        _stmt_stack[-1].append(value_1594)
                        local_t2p_l2567_2b1d7feea3_1594 = _roots.bind(_Cell(value_1594))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1596 = local_t2p_l2567_2b1d7feea3_1594.get()
                        _stmt_stack[-1].append(value_1596)
                        value_1597 = _Cell(value_1596)
                        _stmt_stack[-1].append(value_1597)
                        value_1598 = local_t2p_l2427_473be28c5c_59.get()
                        _stmt_stack[-1].append(value_1598)
                        value_1599 = _Cell(value_1598)
                        _stmt_stack[-1].append(value_1599)
                        value_1600 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1599)
                        _stmt_stack[-1].append(value_1600)
                        value_1601 = _Cell(value_1600)
                        _stmt_stack[-1].append(value_1601)
                        value_1602 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1597, value_1601)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1603 = local_t2p_l2567_2b1d7feea3_1594.get()
                        _stmt_stack[-1].append(value_1603)
                        value_1604 = _Cell(value_1603)
                        _stmt_stack[-1].append(value_1604)
                        value_1605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_1604)
                        _stmt_stack[-1].append(value_1605)
                        local_t2p_l2567_2b1d7feea3_1594.value = value_1605
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_1606 = local_t2p_l2567_2b1d7feea3_1594.get()
                                _stmt_stack[-1].append(value_1606)
                                value_1607 = _Cell(value_1606)
                                _stmt_stack[-1].append(value_1607)
                                value_1608 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1607)
                                _stmt_stack[-1].append(value_1608)
                                value_1609 = _Cell(value_1608)
                                _stmt_stack[-1].append(value_1609)
                                value_1610 = local_t2p_l2418_b1236133c1_16.get()
                                _stmt_stack[-1].append(value_1610)
                                value_1611 = _Cell(value_1610)
                                _stmt_stack[-1].append(value_1611)
                                value_1612 = _Cell("Lt")
                                _stmt_stack[-1].append(value_1612)
                                value_1613 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1609, value_1611, value_1612)
                                value_1614 = value_1613
                                value_1615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1614,))
                                _stmt_stack[-1].append(value_1615)
                                value_1616 = _Cell(value_1615)
                                _stmt_stack[-1].append(value_1616)
                                value_1617 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1616)
                                value_1618 = value_1617
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_1618:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1619 = _Cell("key")
                                        _stmt_stack[-1].append(value_1619)
                                        value_1620 = _Cell(False)
                                        _stmt_stack[-1].append(value_1620)
                                        value_1621 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1619, value_1620)
                                        _stmt_stack[-1].append(value_1621)
                                        local_t2p_l2568_45b3acf7d9_1621 = _roots.bind(_Cell(value_1621))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1623 = _Cell("cachedLane")
                                        _stmt_stack[-1].append(value_1623)
                                        value_1624 = _Cell(False)
                                        _stmt_stack[-1].append(value_1624)
                                        value_1625 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1623, value_1624)
                                        _stmt_stack[-1].append(value_1625)
                                        local_t2p_l2569_1d1a1e4247_1625 = _roots.bind(_Cell(value_1625))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1627 = _Cell("lane")
                                        _stmt_stack[-1].append(value_1627)
                                        value_1628 = _Cell(True)
                                        _stmt_stack[-1].append(value_1628)
                                        value_1629 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1627, value_1628)
                                        _stmt_stack[-1].append(value_1629)
                                        local_t2p_l2570_dcb02b1c23_1629 = _roots.bind(_Cell(value_1629))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1631 = _Cell("start")
                                        _stmt_stack[-1].append(value_1631)
                                        value_1632 = _Cell(True)
                                        _stmt_stack[-1].append(value_1632)
                                        value_1633 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1631, value_1632)
                                        _stmt_stack[-1].append(value_1633)
                                        local_t2p_l2571_ed79840e72_1633 = _roots.bind(_Cell(value_1633))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1635 = _Cell("shouldCacheLane")
                                        _stmt_stack[-1].append(value_1635)
                                        value_1636 = _Cell(False)
                                        _stmt_stack[-1].append(value_1636)
                                        value_1637 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1635, value_1636)
                                        _stmt_stack[-1].append(value_1637)
                                        local_t2p_l2572_c284b25096_1637 = _roots.bind(_Cell(value_1637))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1639 = _Cell("measuredSize")
                                        _stmt_stack[-1].append(value_1639)
                                        value_1640 = _Cell(False)
                                        _stmt_stack[-1].append(value_1640)
                                        value_1641 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1639, value_1640)
                                        _stmt_stack[-1].append(value_1641)
                                        local_t2p_l2573_0f832ae1f2_1641 = value_1641
                                        _roots.scopes[-1].append(local_t2p_l2573_0f832ae1f2_1641)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1643 = _Cell("size")
                                        _stmt_stack[-1].append(value_1643)
                                        value_1644 = _Cell(False)
                                        _stmt_stack[-1].append(value_1644)
                                        value_1645 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1643, value_1644)
                                        _stmt_stack[-1].append(value_1645)
                                        local_t2p_l2574_1685376ba2_1645 = _roots.bind(_Cell(value_1645))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1647 = _Cell("end")
                                        _stmt_stack[-1].append(value_1647)
                                        value_1648 = _Cell(False)
                                        _stmt_stack[-1].append(value_1648)
                                        value_1649 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1647, value_1648)
                                        _stmt_stack[-1].append(value_1649)
                                        local_t2p_l2575_ec1aeecb31_1649 = _roots.bind(_Cell(value_1649))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1651 = local_t2p_l2568_45b3acf7d9_1621.get()
                                        _stmt_stack[-1].append(value_1651)
                                        value_1652 = _Cell(value_1651)
                                        _stmt_stack[-1].append(value_1652)
                                        value_1653 = local_t2p_l2421_01107d367e_31.get()
                                        _stmt_stack[-1].append(value_1653)
                                        value_1654 = _Cell(value_1653)
                                        _stmt_stack[-1].append(value_1654)
                                        value_1655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_1655)
                                        value_1656 = _Cell(value_1655)
                                        _stmt_stack[-1].append(value_1656)
                                        def value_1657():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1658 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                    _stmt_stack[-1].append(value_1658)
                                                    value_1659 = _Cell(value_1658)
                                                    _stmt_stack[-1].append(value_1659)
                                                    value_1660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1659)
                                                    _stmt_stack[-1].append(value_1660)
                                                    value_1661 = _Cell(value_1660)
                                                    _stmt_stack[-1].append(value_1661)
                                                    value_1662 = _roots.keep(_Vector([value_1661], 1))
                                                    local_t2p_l2576_19fa634d29_1662 = _roots.bind(_Cell(value_1662))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1664 = _roots.keep(local_t2p_l2576_19fa634d29_1662)
                                                value_1665 = value_1664
                                            return value_1665
                                        value_1666 = _roots.keep(value_1657())
                                        value_1667 = _Cell(value_1666)
                                        _stmt_stack[-1].append(value_1667)
                                        value_1668 = _Cell("getItemKey")
                                        _stmt_stack[-1].append(value_1668)
                                        value_1669 = _Cell(True)
                                        _stmt_stack[-1].append(value_1669)
                                        value_1670 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1654, value_1656, value_1667, value_1668, value_1669)
                                        _stmt_stack[-1].append(value_1670)
                                        value_1671 = _Cell(value_1670)
                                        _stmt_stack[-1].append(value_1671)
                                        value_1672 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1652, value_1671)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_1673 = local_t2p_l2569_1d1a1e4247_1625.get()
                                        _stmt_stack[-1].append(value_1673)
                                        value_1674 = _Cell(value_1673)
                                        _stmt_stack[-1].append(value_1674)
                                        def value_1675():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1676 = local_t2p_l2410_073e2042a6_1.get()
                                                    _stmt_stack[-1].append(value_1676)
                                                    value_1677 = _Cell(value_1676)
                                                    _stmt_stack[-1].append(value_1677)
                                                    value_1678 = _Cell("laneAssignments")
                                                    _stmt_stack[-1].append(value_1678)
                                                    value_1679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1677, value_1678)
                                                    _stmt_stack[-1].append(value_1679)
                                                    local_t2p_l2577_5dbd7d6354_1679 = value_1679
                                                    _roots.scopes[-1].append(local_t2p_l2577_5dbd7d6354_1679)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_1681 = local_t2p_l2577_5dbd7d6354_1679
                                                    value_1682 = _Cell(value_1681)
                                                    _stmt_stack[-1].append(value_1682)
                                                    value_1683 = "get"
                                                    value_1684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1683,))
                                                    _stmt_stack[-1].append(value_1684)
                                                    value_1685 = _Cell(value_1684)
                                                    _stmt_stack[-1].append(value_1685)
                                                    value_1686 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1682, value_1685)
                                                    _stmt_stack[-1].append(value_1686)
                                                    local_t2p_l2578_5d88f8a45d_1686 = value_1686
                                                    _roots.scopes[-1].append(local_t2p_l2578_5d88f8a45d_1686)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_1688 = local_t2p_l2577_5dbd7d6354_1679
                                                    value_1689 = _Cell(value_1688)
                                                    _stmt_stack[-1].append(value_1689)
                                                    value_1690 = local_t2p_l2578_5d88f8a45d_1686
                                                    value_1691 = _Cell(value_1690)
                                                    _stmt_stack[-1].append(value_1691)
                                                    value_1692 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1689, value_1691)
                                                    _stmt_stack[-1].append(value_1692)
                                                    local_t2p_l2579_b61526281f_1692 = value_1692
                                                    _roots.scopes[-1].append(local_t2p_l2579_b61526281f_1692)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1694 = local_t2p_l2579_b61526281f_1692
                                                value_1695 = _Cell(value_1694)
                                                _stmt_stack[-1].append(value_1695)
                                                value_1696 = local_t2p_l2577_5dbd7d6354_1679
                                                value_1697 = _Cell(value_1696)
                                                _stmt_stack[-1].append(value_1697)
                                                value_1698 = local_t2p_l2578_5d88f8a45d_1686
                                                value_1699 = _Cell(value_1698)
                                                _stmt_stack[-1].append(value_1699)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1700 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                        _stmt_stack[-1].append(value_1700)
                                                        value_1701 = _Cell(value_1700)
                                                        _stmt_stack[-1].append(value_1701)
                                                        value_1702 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1701)
                                                        _stmt_stack[-1].append(value_1702)
                                                        value_1703 = _Cell(value_1702)
                                                        _stmt_stack[-1].append(value_1703)
                                                        value_1704 = _roots.keep(_Vector([value_1703], 1))
                                                        local_t2p_l2580_19b44a1460_1704 = _roots.bind(_Cell(value_1704))
                                                    value_1706 = _roots.keep(local_t2p_l2580_19b44a1460_1704)
                                                    value_1707 = value_1706
                                                value_1708 = _Cell(value_1707)
                                                _stmt_stack[-1].append(value_1708)
                                                value_1709 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1695, value_1697, value_1699, value_1708)
                                                _stmt_stack[-1].append(value_1709)
                                                value_1710 = value_1709
                                            return value_1710
                                        value_1711 = _roots.keep(value_1675())
                                        value_1712 = _Cell(value_1711)
                                        _stmt_stack[-1].append(value_1712)
                                        value_1713 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1674, value_1712)
                                    _stmt_stack.append([])
                                    try:
                                        value_1714 = local_t2p_l2570_dcb02b1c23_1629.get()
                                        _stmt_stack[-1].append(value_1714)
                                        value_1715 = _Cell(value_1714)
                                        _stmt_stack[-1].append(value_1715)
                                        value_1716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_1716)
                                        value_1717 = _Cell(value_1716)
                                        _stmt_stack[-1].append(value_1717)
                                        value_1718 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1715, value_1717)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_1719 = local_t2p_l2571_ed79840e72_1633.get()
                                        _stmt_stack[-1].append(value_1719)
                                        value_1720 = _Cell(value_1719)
                                        _stmt_stack[-1].append(value_1720)
                                        value_1721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_1721)
                                        value_1722 = _Cell(value_1721)
                                        _stmt_stack[-1].append(value_1722)
                                        value_1723 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1720, value_1722)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_1724 = local_t2p_l2572_c284b25096_1637.get()
                                        _stmt_stack[-1].append(value_1724)
                                        value_1725 = _Cell(value_1724)
                                        _stmt_stack[-1].append(value_1725)
                                        def value_1726():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1727 = local_t2p_l2424_712b84b5cb_46.get()
                                                    _stmt_stack[-1].append(value_1727)
                                                    value_1728 = _Cell(value_1727)
                                                    _stmt_stack[-1].append(value_1728)
                                                    value_1729 = "estimate"
                                                    value_1730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1729,))
                                                    _stmt_stack[-1].append(value_1730)
                                                    value_1731 = _Cell(value_1730)
                                                    _stmt_stack[-1].append(value_1731)
                                                    value_1732 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1728, value_1731)
                                                    value_1733 = value_1732
                                                    value_1734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1733,))
                                                    _stmt_stack[-1].append(value_1734)
                                                    local_t2p_l2581_f154437e68_1734 = value_1734
                                                    _roots.scopes[-1].append(local_t2p_l2581_f154437e68_1734)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1736 = local_t2p_l2581_f154437e68_1734
                                                value_1737 = _Cell(value_1736)
                                                _stmt_stack[-1].append(value_1737)
                                                value_1738 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1737)
                                                if value_1738:
                                                    value_1740 = local_t2p_l2581_f154437e68_1734
                                                    value_1739 = value_1740
                                                else:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1741 = local_t2p_l2426_d559016a14_55.get()
                                                            _stmt_stack[-1].append(value_1741)
                                                            value_1742 = _Cell(value_1741)
                                                            _stmt_stack[-1].append(value_1742)
                                                            value_1743 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1742)
                                                            _stmt_stack[-1].append(value_1743)
                                                            local_t2p_l2582_efe31122bf_1743 = value_1743
                                                            _roots.scopes[-1].append(local_t2p_l2582_efe31122bf_1743)
                                                        with _roots.heap.statement_context:
                                                            value_1745 = local_t2p_l2582_efe31122bf_1743
                                                            value_1746 = _Cell(value_1745)
                                                            _stmt_stack[-1].append(value_1746)
                                                            value_1747 = "has"
                                                            value_1748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1747,))
                                                            _stmt_stack[-1].append(value_1748)
                                                            value_1749 = _Cell(value_1748)
                                                            _stmt_stack[-1].append(value_1749)
                                                            value_1750 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1746, value_1749)
                                                            _stmt_stack[-1].append(value_1750)
                                                            local_t2p_l2583_dabd083a48_1750 = value_1750
                                                            _roots.scopes[-1].append(local_t2p_l2583_dabd083a48_1750)
                                                        with _roots.heap.statement_context:
                                                            value_1752 = local_t2p_l2582_efe31122bf_1743
                                                            value_1753 = _Cell(value_1752)
                                                            _stmt_stack[-1].append(value_1753)
                                                            value_1754 = local_t2p_l2583_dabd083a48_1750
                                                            value_1755 = _Cell(value_1754)
                                                            _stmt_stack[-1].append(value_1755)
                                                            value_1756 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1753, value_1755)
                                                            _stmt_stack[-1].append(value_1756)
                                                            local_t2p_l2584_b154e8de5a_1756 = value_1756
                                                            _roots.scopes[-1].append(local_t2p_l2584_b154e8de5a_1756)
                                                        value_1758 = local_t2p_l2584_b154e8de5a_1756
                                                        value_1759 = _Cell(value_1758)
                                                        _stmt_stack[-1].append(value_1759)
                                                        value_1760 = local_t2p_l2582_efe31122bf_1743
                                                        value_1761 = _Cell(value_1760)
                                                        _stmt_stack[-1].append(value_1761)
                                                        value_1762 = local_t2p_l2583_dabd083a48_1750
                                                        value_1763 = _Cell(value_1762)
                                                        _stmt_stack[-1].append(value_1763)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1764 = local_t2p_l2568_45b3acf7d9_1621.get()
                                                                _stmt_stack[-1].append(value_1764)
                                                                value_1765 = _Cell(value_1764)
                                                                _stmt_stack[-1].append(value_1765)
                                                                value_1766 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1765)
                                                                _stmt_stack[-1].append(value_1766)
                                                                value_1767 = _Cell(value_1766)
                                                                _stmt_stack[-1].append(value_1767)
                                                                value_1768 = _roots.keep(_Vector([value_1767], 1))
                                                                local_t2p_l2585_fc2b3daa9a_1768 = _roots.bind(_Cell(value_1768))
                                                            value_1770 = _roots.keep(local_t2p_l2585_fc2b3daa9a_1768)
                                                            value_1771 = value_1770
                                                        value_1772 = _Cell(value_1771)
                                                        _stmt_stack[-1].append(value_1772)
                                                        value_1773 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1759, value_1761, value_1763, value_1772)
                                                        _stmt_stack[-1].append(value_1773)
                                                        value_1774 = value_1773
                                                    value_1739 = value_1774
                                                value_1775 = _roots.keep(value_1739)
                                            return value_1775
                                        value_1776 = _roots.keep(value_1726())
                                        value_1777 = _Cell(value_1776)
                                        _stmt_stack[-1].append(value_1777)
                                        value_1778 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1725, value_1777)
                                    with _roots.heap.statement_context:
                                        def value_1779():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_1780 = local_t2p_l2569_1d1a1e4247_1625.get()
                                                    _stmt_stack[-1].append(value_1780)
                                                    value_1781 = _Cell(value_1780)
                                                    _stmt_stack[-1].append(value_1781)
                                                    value_1782 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1781)
                                                    _stmt_stack[-1].append(value_1782)
                                                    value_1783 = _Cell(value_1782)
                                                    _stmt_stack[-1].append(value_1783)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_1784 = 0.0
                                                            value_1785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1784,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_1786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1786)
                                                        value_1787 = value_1786
                                                    value_1788 = _Cell(value_1787)
                                                    _stmt_stack[-1].append(value_1788)
                                                    value_1789 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1783, value_1788)
                                                    value_1790 = not (value_1789)
                                                    value_1791 = value_1790
                                                    value_1792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1791,))
                                                    _stmt_stack[-1].append(value_1792)
                                                    local_t2p_l2586_cf1c9b0c7a_1792 = value_1792
                                                    _roots.scopes[-1].append(local_t2p_l2586_cf1c9b0c7a_1792)
                                                value_1794 = local_t2p_l2586_cf1c9b0c7a_1792
                                                value_1795 = _Cell(value_1794)
                                                _stmt_stack[-1].append(value_1795)
                                                value_1796 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1795)
                                                if value_1796:
                                                    value_1798 = local_t2p_l2410_073e2042a6_1.get()
                                                    _stmt_stack[-1].append(value_1798)
                                                    value_1799 = _Cell(value_1798)
                                                    _stmt_stack[-1].append(value_1799)
                                                    value_1800 = _Cell("options")
                                                    _stmt_stack[-1].append(value_1800)
                                                    value_1801 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1799, value_1800)
                                                    _stmt_stack[-1].append(value_1801)
                                                    value_1802 = _Cell(value_1801)
                                                    _stmt_stack[-1].append(value_1802)
                                                    value_1803 = _Cell("lanes")
                                                    _stmt_stack[-1].append(value_1803)
                                                    value_1804 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1802, value_1803)
                                                    _stmt_stack[-1].append(value_1804)
                                                    value_1805 = _Cell(value_1804)
                                                    _stmt_stack[-1].append(value_1805)
                                                    value_1806 = 1.0
                                                    value_1807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1806,))
                                                    _stmt_stack[-1].append(value_1807)
                                                    value_1808 = _Cell(value_1807)
                                                    _stmt_stack[-1].append(value_1808)
                                                    value_1809 = _Cell("Gt")
                                                    _stmt_stack[-1].append(value_1809)
                                                    value_1810 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1805, value_1808, value_1809)
                                                    value_1811 = value_1810
                                                    value_1812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1811,))
                                                    _stmt_stack[-1].append(value_1812)
                                                    value_1797 = value_1812
                                                else:
                                                    value_1813 = local_t2p_l2586_cf1c9b0c7a_1792
                                                    value_1797 = value_1813
                                                value_1814 = _roots.keep(value_1797)
                                            return value_1814
                                        value_1815 = _roots.keep(value_1779())
                                        value_1816 = _Cell(value_1815)
                                        _stmt_stack[-1].append(value_1816)
                                        value_1817 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1816)
                                        if value_1817:
                                            def value_1818():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1819 = _Cell("prevIndex")
                                                        _stmt_stack[-1].append(value_1819)
                                                        value_1820 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1820)
                                                        value_1821 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1819, value_1820)
                                                        _stmt_stack[-1].append(value_1821)
                                                        local_t2p_l2587_8e0a1c6a47_1821 = value_1821
                                                        _roots.scopes[-1].append(local_t2p_l2587_8e0a1c6a47_1821)
                                                    with _roots.heap.statement_context:
                                                        value_1823 = _Cell("prevInLane")
                                                        _stmt_stack[-1].append(value_1823)
                                                        value_1824 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1824)
                                                        value_1825 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1823, value_1824)
                                                        _stmt_stack[-1].append(value_1825)
                                                        local_t2p_l2588_fa62c119a8_1825 = value_1825
                                                        _roots.scopes[-1].append(local_t2p_l2588_fa62c119a8_1825)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1827 = local_t2p_l2569_1d1a1e4247_1625.get()
                                                                    _stmt_stack[-1].append(value_1827)
                                                                    value_1828 = _Cell(value_1827)
                                                                    _stmt_stack[-1].append(value_1828)
                                                                    value_1829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1828)
                                                                    _stmt_stack[-1].append(value_1829)
                                                                    local_t2p_l2589_df2f43f6e6_1829 = value_1829
                                                                    _roots.scopes[-1].append(local_t2p_l2589_df2f43f6e6_1829)
                                                                with _roots.heap.statement_context:
                                                                    value_1831 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                                    _stmt_stack[-1].append(value_1831)
                                                                    value_1832 = _Cell(value_1831)
                                                                    _stmt_stack[-1].append(value_1832)
                                                                    value_1833 = local_t2p_l2589_df2f43f6e6_1829
                                                                    value_1834 = _Cell(value_1833)
                                                                    _stmt_stack[-1].append(value_1834)
                                                                    value_1835 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1832, value_1834)
                                                                value_1836 = local_t2p_l2589_df2f43f6e6_1829
                                                                value_1837 = value_1836
                                                            value_1838 = _roots.keep(value_1837)
                                                    with _roots.heap.statement_context:
                                                        value_1839 = local_t2p_l2587_8e0a1c6a47_1821
                                                        value_1840 = _Cell(value_1839)
                                                        _stmt_stack[-1].append(value_1840)
                                                        value_1841 = local_t2p_l2429_f0a598bf9f_67.get()
                                                        _stmt_stack[-1].append(value_1841)
                                                        value_1842 = _Cell(value_1841)
                                                        _stmt_stack[-1].append(value_1842)
                                                        value_1843 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1842)
                                                        _stmt_stack[-1].append(value_1843)
                                                        value_1844 = _Cell(value_1843)
                                                        _stmt_stack[-1].append(value_1844)
                                                        value_1845 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                        _stmt_stack[-1].append(value_1845)
                                                        value_1846 = _Cell(value_1845)
                                                        _stmt_stack[-1].append(value_1846)
                                                        value_1847 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1846)
                                                        _stmt_stack[-1].append(value_1847)
                                                        value_1848 = _Cell(value_1847)
                                                        _stmt_stack[-1].append(value_1848)
                                                        value_1849 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1844, value_1848)
                                                        _stmt_stack[-1].append(value_1849)
                                                        value_1850 = _Cell(value_1849)
                                                        _stmt_stack[-1].append(value_1850)
                                                        value_1851 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1840, value_1850)
                                                    with _roots.heap.statement_context:
                                                        value_1852 = local_t2p_l2588_fa62c119a8_1825
                                                        value_1853 = _Cell(value_1852)
                                                        _stmt_stack[-1].append(value_1853)
                                                        value_1854 = local_t2p_l2587_8e0a1c6a47_1821
                                                        value_1855 = _Cell(value_1854)
                                                        _stmt_stack[-1].append(value_1855)
                                                        value_1856 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1855)
                                                        _stmt_stack[-1].append(value_1856)
                                                        value_1857 = _Cell(value_1856)
                                                        _stmt_stack[-1].append(value_1857)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1858 = 0.0
                                                                value_1859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1858,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1860)
                                                            value_1861 = value_1860
                                                        value_1862 = _Cell(value_1861)
                                                        _stmt_stack[-1].append(value_1862)
                                                        value_1863 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1857, value_1862)
                                                        value_1864 = not (value_1863)
                                                        value_1865 = value_1864
                                                        value_1866 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1865,))
                                                        _stmt_stack[-1].append(value_1866)
                                                        value_1867 = _Cell(value_1866)
                                                        _stmt_stack[-1].append(value_1867)
                                                        value_1868 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1867)
                                                        if value_1868:
                                                            value_1870 = local_t2p_l2428_80b17c7690_63.get()
                                                            _stmt_stack[-1].append(value_1870)
                                                            value_1871 = _Cell(value_1870)
                                                            _stmt_stack[-1].append(value_1871)
                                                            value_1872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1871)
                                                            _stmt_stack[-1].append(value_1872)
                                                            value_1873 = _Cell(value_1872)
                                                            _stmt_stack[-1].append(value_1873)
                                                            value_1874 = local_t2p_l2587_8e0a1c6a47_1821
                                                            value_1875 = _Cell(value_1874)
                                                            _stmt_stack[-1].append(value_1875)
                                                            value_1876 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1875)
                                                            _stmt_stack[-1].append(value_1876)
                                                            value_1877 = _Cell(value_1876)
                                                            _stmt_stack[-1].append(value_1877)
                                                            value_1878 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1873, value_1877)
                                                            _stmt_stack[-1].append(value_1878)
                                                            value_1869 = value_1878
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1879 = 0.0
                                                                    value_1880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1879,))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1881)
                                                                value_1882 = value_1881
                                                            value_1869 = value_1882
                                                        value_1883 = _Cell(value_1869)
                                                        _stmt_stack[-1].append(value_1883)
                                                        value_1884 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1853, value_1883)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1885 = local_t2p_l2588_fa62c119a8_1825
                                                                    value_1886 = _Cell(value_1885)
                                                                    _stmt_stack[-1].append(value_1886)
                                                                    value_1887 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1886)
                                                                    _stmt_stack[-1].append(value_1887)
                                                                    value_1888 = _Cell(value_1887)
                                                                    _stmt_stack[-1].append(value_1888)
                                                                    value_1889 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1888)
                                                                    if value_1889:
                                                                        value_1891 = local_t2p_l2588_fa62c119a8_1825
                                                                        value_1892 = _Cell(value_1891)
                                                                        _stmt_stack[-1].append(value_1892)
                                                                        value_1893 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1892)
                                                                        _stmt_stack[-1].append(value_1893)
                                                                        value_1894 = _Cell(value_1893)
                                                                        _stmt_stack[-1].append(value_1894)
                                                                        value_1895 = _Cell("end")
                                                                        _stmt_stack[-1].append(value_1895)
                                                                        value_1896 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1894, value_1895)
                                                                        _stmt_stack[-1].append(value_1896)
                                                                        value_1897 = _Cell(value_1896)
                                                                        _stmt_stack[-1].append(value_1897)
                                                                        value_1898 = local_t2p_l2425_df8ff3e925_51.get()
                                                                        _stmt_stack[-1].append(value_1898)
                                                                        value_1899 = _Cell(value_1898)
                                                                        _stmt_stack[-1].append(value_1899)
                                                                        value_1900 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1897, value_1899)
                                                                        _stmt_stack[-1].append(value_1900)
                                                                        value_1890 = value_1900
                                                                    else:
                                                                        value_1901 = local_t2p_l2419_b020fd77bd_21.get()
                                                                        _stmt_stack[-1].append(value_1901)
                                                                        value_1902 = _Cell(value_1901)
                                                                        _stmt_stack[-1].append(value_1902)
                                                                        value_1903 = local_t2p_l2420_5f8d40f5de_26.get()
                                                                        _stmt_stack[-1].append(value_1903)
                                                                        value_1904 = _Cell(value_1903)
                                                                        _stmt_stack[-1].append(value_1904)
                                                                        value_1905 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1902, value_1904)
                                                                        _stmt_stack[-1].append(value_1905)
                                                                        value_1890 = value_1905
                                                                    local_t2p_l2590_bb4a26d32c_1905 = value_1890
                                                                    _roots.scopes[-1].append(local_t2p_l2590_bb4a26d32c_1905)
                                                                with _roots.heap.statement_context:
                                                                    value_1907 = local_t2p_l2571_ed79840e72_1633.get()
                                                                    _stmt_stack[-1].append(value_1907)
                                                                    value_1908 = _Cell(value_1907)
                                                                    _stmt_stack[-1].append(value_1908)
                                                                    value_1909 = local_t2p_l2590_bb4a26d32c_1905
                                                                    value_1910 = _Cell(value_1909)
                                                                    _stmt_stack[-1].append(value_1910)
                                                                    value_1911 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1908, value_1910)
                                                                value_1912 = local_t2p_l2590_bb4a26d32c_1905
                                                                value_1913 = value_1912
                                                            value_1914 = _roots.keep(value_1913)
                                            value_1818()
                                        else:
                                            def value_1915():
                                                with _roots.heap.statement_context:
                                                    value_1916 = local_t2p_l2431_5391f508e6_75.get()
                                                    _stmt_stack[-1].append(value_1916)
                                                    value_1917 = _Cell(value_1916)
                                                    _stmt_stack[-1].append(value_1917)
                                                    value_1918 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1917)
                                                    _stmt_stack[-1].append(value_1918)
                                                    value_1919 = _Cell(value_1918)
                                                    _stmt_stack[-1].append(value_1919)
                                                    value_1920 = local_t2p_l2423_81d544b1c5_41.get()
                                                    _stmt_stack[-1].append(value_1920)
                                                    value_1921 = _Cell(value_1920)
                                                    _stmt_stack[-1].append(value_1921)
                                                    value_1922 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1919, value_1921)
                                                    value_1923 = value_1922
                                                    value_1924 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1923,))
                                                    _stmt_stack[-1].append(value_1924)
                                                    value_1925 = _Cell(value_1924)
                                                    _stmt_stack[-1].append(value_1925)
                                                    value_1926 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1925)
                                                    if value_1926:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1927 = _Cell("bestLane")
                                                                _stmt_stack[-1].append(value_1927)
                                                                value_1928 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1928)
                                                                value_1929 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1927, value_1928)
                                                                _stmt_stack[-1].append(value_1929)
                                                                local_t2p_l2591_aaceddaff7_1929 = _roots.bind(_Cell(value_1929))
                                                            with _roots.heap.statement_context:
                                                                value_1931 = _Cell("bestEnd")
                                                                _stmt_stack[-1].append(value_1931)
                                                                value_1932 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1932)
                                                                value_1933 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1931, value_1932)
                                                                _stmt_stack[-1].append(value_1933)
                                                                local_t2p_l2592_7f88551ed6_1933 = _roots.bind(_Cell(value_1933))
                                                            with _roots.heap.statement_context:
                                                                value_1935 = _Cell("bestIdx")
                                                                _stmt_stack[-1].append(value_1935)
                                                                value_1936 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1936)
                                                                value_1937 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1935, value_1936)
                                                                _stmt_stack[-1].append(value_1937)
                                                                local_t2p_l2593_ab8eb839e7_1937 = _roots.bind(_Cell(value_1937))
                                                            with _roots.heap.statement_context:
                                                                value_1939 = local_t2p_l2591_aaceddaff7_1929.get()
                                                                _stmt_stack[-1].append(value_1939)
                                                                value_1940 = _Cell(value_1939)
                                                                _stmt_stack[-1].append(value_1940)
                                                                value_1941 = 0.0
                                                                value_1942 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1941,))
                                                                _stmt_stack[-1].append(value_1942)
                                                                value_1943 = _Cell(value_1942)
                                                                _stmt_stack[-1].append(value_1943)
                                                                value_1944 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1940, value_1943)
                                                            with _roots.heap.statement_context:
                                                                value_1945 = local_t2p_l2592_7f88551ed6_1933.get()
                                                                _stmt_stack[-1].append(value_1945)
                                                                value_1946 = _Cell(value_1945)
                                                                _stmt_stack[-1].append(value_1946)
                                                                value_1947 = local_t2p_l2430_32489bd4f0_71.get()
                                                                _stmt_stack[-1].append(value_1947)
                                                                value_1948 = _Cell(value_1947)
                                                                _stmt_stack[-1].append(value_1948)
                                                                value_1949 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1948)
                                                                _stmt_stack[-1].append(value_1949)
                                                                value_1950 = _Cell(value_1949)
                                                                _stmt_stack[-1].append(value_1950)
                                                                value_1951 = 0.0
                                                                value_1952 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1951,))
                                                                _stmt_stack[-1].append(value_1952)
                                                                value_1953 = _Cell(value_1952)
                                                                _stmt_stack[-1].append(value_1953)
                                                                value_1954 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1950, value_1953)
                                                                _stmt_stack[-1].append(value_1954)
                                                                value_1955 = _Cell(value_1954)
                                                                _stmt_stack[-1].append(value_1955)
                                                                value_1956 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1946, value_1955)
                                                            with _roots.heap.statement_context:
                                                                value_1957 = local_t2p_l2593_ab8eb839e7_1937.get()
                                                                _stmt_stack[-1].append(value_1957)
                                                                value_1958 = _Cell(value_1957)
                                                                _stmt_stack[-1].append(value_1958)
                                                                value_1959 = local_t2p_l2429_f0a598bf9f_67.get()
                                                                _stmt_stack[-1].append(value_1959)
                                                                value_1960 = _Cell(value_1959)
                                                                _stmt_stack[-1].append(value_1960)
                                                                value_1961 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1960)
                                                                _stmt_stack[-1].append(value_1961)
                                                                value_1962 = _Cell(value_1961)
                                                                _stmt_stack[-1].append(value_1962)
                                                                value_1963 = 0.0
                                                                value_1964 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1963,))
                                                                _stmt_stack[-1].append(value_1964)
                                                                value_1965 = _Cell(value_1964)
                                                                _stmt_stack[-1].append(value_1965)
                                                                value_1966 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1962, value_1965)
                                                                _stmt_stack[-1].append(value_1966)
                                                                value_1967 = _Cell(value_1966)
                                                                _stmt_stack[-1].append(value_1967)
                                                                value_1968 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1958, value_1967)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1969 = _Cell("l")
                                                                        _stmt_stack[-1].append(value_1969)
                                                                        value_1970 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1970)
                                                                        value_1971 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1969, value_1970)
                                                                        _stmt_stack[-1].append(value_1971)
                                                                        local_t2p_l2594_ea5c1a321f_1971 = _roots.bind(_Cell(value_1971))
                                                                    with _roots.heap.statement_context:
                                                                        value_1973 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                        _stmt_stack[-1].append(value_1973)
                                                                        value_1974 = _Cell(value_1973)
                                                                        _stmt_stack[-1].append(value_1974)
                                                                        value_1975 = 1.0
                                                                        value_1976 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1975,))
                                                                        _stmt_stack[-1].append(value_1976)
                                                                        value_1977 = _Cell(value_1976)
                                                                        _stmt_stack[-1].append(value_1977)
                                                                        value_1978 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1974, value_1977)
                                                                    with _roots.heap.statement_context:
                                                                        value_1979 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                        _stmt_stack[-1].append(value_1979)
                                                                        value_1980 = _Cell(value_1979)
                                                                        _stmt_stack[-1].append(value_1980)
                                                                        value_1981 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_1980)
                                                                        _stmt_stack[-1].append(value_1981)
                                                                        local_t2p_l2594_ea5c1a321f_1971.value = value_1981
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            with _roots.heap.statement_context:
                                                                                value_1982 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                _stmt_stack[-1].append(value_1982)
                                                                                value_1983 = _Cell(value_1982)
                                                                                _stmt_stack[-1].append(value_1983)
                                                                                value_1984 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1983)
                                                                                _stmt_stack[-1].append(value_1984)
                                                                                value_1985 = _Cell(value_1984)
                                                                                _stmt_stack[-1].append(value_1985)
                                                                                value_1986 = local_t2p_l2423_81d544b1c5_41.get()
                                                                                _stmt_stack[-1].append(value_1986)
                                                                                value_1987 = _Cell(value_1986)
                                                                                _stmt_stack[-1].append(value_1987)
                                                                                value_1988 = _Cell("Lt")
                                                                                _stmt_stack[-1].append(value_1988)
                                                                                value_1989 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1985, value_1987, value_1988)
                                                                                value_1990 = value_1989
                                                                                value_1991 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1990,))
                                                                                _stmt_stack[-1].append(value_1991)
                                                                                value_1992 = _Cell(value_1991)
                                                                                _stmt_stack[-1].append(value_1992)
                                                                                value_1993 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1992)
                                                                                value_1994 = value_1993
                                                                            if not value_1994:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1995 = _Cell("e")
                                                                                        _stmt_stack[-1].append(value_1995)
                                                                                        value_1996 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_1996)
                                                                                        value_1997 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1995, value_1996)
                                                                                        _stmt_stack[-1].append(value_1997)
                                                                                        local_t2p_l2595_59b0245e7d_1997 = _roots.bind(_Cell(value_1997))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1999 = local_t2p_l2595_59b0245e7d_1997.get()
                                                                                        _stmt_stack[-1].append(value_1999)
                                                                                        value_2000 = _Cell(value_1999)
                                                                                        _stmt_stack[-1].append(value_2000)
                                                                                        value_2001 = local_t2p_l2430_32489bd4f0_71.get()
                                                                                        _stmt_stack[-1].append(value_2001)
                                                                                        value_2002 = _Cell(value_2001)
                                                                                        _stmt_stack[-1].append(value_2002)
                                                                                        value_2003 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2002)
                                                                                        _stmt_stack[-1].append(value_2003)
                                                                                        value_2004 = _Cell(value_2003)
                                                                                        _stmt_stack[-1].append(value_2004)
                                                                                        value_2005 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                        _stmt_stack[-1].append(value_2005)
                                                                                        value_2006 = _Cell(value_2005)
                                                                                        _stmt_stack[-1].append(value_2006)
                                                                                        value_2007 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2006)
                                                                                        _stmt_stack[-1].append(value_2007)
                                                                                        value_2008 = _Cell(value_2007)
                                                                                        _stmt_stack[-1].append(value_2008)
                                                                                        value_2009 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_2004, value_2008)
                                                                                        _stmt_stack[-1].append(value_2009)
                                                                                        value_2010 = _Cell(value_2009)
                                                                                        _stmt_stack[-1].append(value_2010)
                                                                                        value_2011 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2000, value_2010)
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_2012():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_2013 = local_t2p_l2595_59b0245e7d_1997.get()
                                                                                                    _stmt_stack[-1].append(value_2013)
                                                                                                    value_2014 = _Cell(value_2013)
                                                                                                    _stmt_stack[-1].append(value_2014)
                                                                                                    value_2015 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2014)
                                                                                                    _stmt_stack[-1].append(value_2015)
                                                                                                    value_2016 = _Cell(value_2015)
                                                                                                    _stmt_stack[-1].append(value_2016)
                                                                                                    value_2017 = local_t2p_l2592_7f88551ed6_1933.get()
                                                                                                    _stmt_stack[-1].append(value_2017)
                                                                                                    value_2018 = _Cell(value_2017)
                                                                                                    _stmt_stack[-1].append(value_2018)
                                                                                                    value_2019 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2018)
                                                                                                    _stmt_stack[-1].append(value_2019)
                                                                                                    value_2020 = _Cell(value_2019)
                                                                                                    _stmt_stack[-1].append(value_2020)
                                                                                                    value_2021 = _Cell("Lt")
                                                                                                    _stmt_stack[-1].append(value_2021)
                                                                                                    value_2022 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_2016, value_2020, value_2021)
                                                                                                    value_2023 = value_2022
                                                                                                    value_2024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2023,))
                                                                                                    _stmt_stack[-1].append(value_2024)
                                                                                                    local_t2p_l2596_227c040324_2024 = value_2024
                                                                                                    _roots.scopes[-1].append(local_t2p_l2596_227c040324_2024)
                                                                                                value_2026 = local_t2p_l2596_227c040324_2024
                                                                                                value_2027 = _Cell(value_2026)
                                                                                                _stmt_stack[-1].append(value_2027)
                                                                                                value_2028 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2027)
                                                                                                if value_2028:
                                                                                                    value_2030 = local_t2p_l2596_227c040324_2024
                                                                                                    value_2029 = value_2030
                                                                                                else:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_2031 = local_t2p_l2595_59b0245e7d_1997.get()
                                                                                                            _stmt_stack[-1].append(value_2031)
                                                                                                            value_2032 = _Cell(value_2031)
                                                                                                            _stmt_stack[-1].append(value_2032)
                                                                                                            value_2033 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2032)
                                                                                                            _stmt_stack[-1].append(value_2033)
                                                                                                            value_2034 = _Cell(value_2033)
                                                                                                            _stmt_stack[-1].append(value_2034)
                                                                                                            value_2035 = local_t2p_l2592_7f88551ed6_1933.get()
                                                                                                            _stmt_stack[-1].append(value_2035)
                                                                                                            value_2036 = _Cell(value_2035)
                                                                                                            _stmt_stack[-1].append(value_2036)
                                                                                                            value_2037 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2036)
                                                                                                            _stmt_stack[-1].append(value_2037)
                                                                                                            value_2038 = _Cell(value_2037)
                                                                                                            _stmt_stack[-1].append(value_2038)
                                                                                                            value_2039 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_2034, value_2038)
                                                                                                            value_2040 = value_2039
                                                                                                            value_2041 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2040,))
                                                                                                            _stmt_stack[-1].append(value_2041)
                                                                                                            local_t2p_l2597_9d3a32059e_2041 = value_2041
                                                                                                            _roots.scopes[-1].append(local_t2p_l2597_9d3a32059e_2041)
                                                                                                        value_2043 = local_t2p_l2597_9d3a32059e_2041
                                                                                                        value_2044 = _Cell(value_2043)
                                                                                                        _stmt_stack[-1].append(value_2044)
                                                                                                        value_2045 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2044)
                                                                                                        if value_2045:
                                                                                                            value_2047 = local_t2p_l2429_f0a598bf9f_67.get()
                                                                                                            _stmt_stack[-1].append(value_2047)
                                                                                                            value_2048 = _Cell(value_2047)
                                                                                                            _stmt_stack[-1].append(value_2048)
                                                                                                            value_2049 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2048)
                                                                                                            _stmt_stack[-1].append(value_2049)
                                                                                                            value_2050 = _Cell(value_2049)
                                                                                                            _stmt_stack[-1].append(value_2050)
                                                                                                            value_2051 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                                            _stmt_stack[-1].append(value_2051)
                                                                                                            value_2052 = _Cell(value_2051)
                                                                                                            _stmt_stack[-1].append(value_2052)
                                                                                                            value_2053 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2052)
                                                                                                            _stmt_stack[-1].append(value_2053)
                                                                                                            value_2054 = _Cell(value_2053)
                                                                                                            _stmt_stack[-1].append(value_2054)
                                                                                                            value_2055 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_2050, value_2054)
                                                                                                            _stmt_stack[-1].append(value_2055)
                                                                                                            value_2056 = _Cell(value_2055)
                                                                                                            _stmt_stack[-1].append(value_2056)
                                                                                                            value_2057 = local_t2p_l2593_ab8eb839e7_1937.get()
                                                                                                            _stmt_stack[-1].append(value_2057)
                                                                                                            value_2058 = _Cell(value_2057)
                                                                                                            _stmt_stack[-1].append(value_2058)
                                                                                                            value_2059 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2058)
                                                                                                            _stmt_stack[-1].append(value_2059)
                                                                                                            value_2060 = _Cell(value_2059)
                                                                                                            _stmt_stack[-1].append(value_2060)
                                                                                                            value_2061 = _Cell("Lt")
                                                                                                            _stmt_stack[-1].append(value_2061)
                                                                                                            value_2062 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_2056, value_2060, value_2061)
                                                                                                            value_2063 = value_2062
                                                                                                            value_2064 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2063,))
                                                                                                            _stmt_stack[-1].append(value_2064)
                                                                                                            value_2046 = value_2064
                                                                                                        else:
                                                                                                            value_2065 = local_t2p_l2597_9d3a32059e_2041
                                                                                                            value_2046 = value_2065
                                                                                                        value_2066 = _roots.keep(value_2046)
                                                                                                    value_2029 = value_2066
                                                                                                value_2067 = _roots.keep(value_2029)
                                                                                            return value_2067
                                                                                        value_2068 = _roots.keep(value_2012())
                                                                                        value_2069 = _Cell(value_2068)
                                                                                        _stmt_stack[-1].append(value_2069)
                                                                                        value_2070 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2069)
                                                                                        if value_2070:
                                                                                            def value_2071():
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2072 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                                                _stmt_stack[-1].append(value_2072)
                                                                                                                value_2073 = _Cell(value_2072)
                                                                                                                _stmt_stack[-1].append(value_2073)
                                                                                                                value_2074 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2073)
                                                                                                                _stmt_stack[-1].append(value_2074)
                                                                                                                local_t2p_l2598_5110a52ad7_2074 = value_2074
                                                                                                                _roots.scopes[-1].append(local_t2p_l2598_5110a52ad7_2074)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2076 = local_t2p_l2591_aaceddaff7_1929.get()
                                                                                                                _stmt_stack[-1].append(value_2076)
                                                                                                                value_2077 = _Cell(value_2076)
                                                                                                                _stmt_stack[-1].append(value_2077)
                                                                                                                value_2078 = local_t2p_l2598_5110a52ad7_2074
                                                                                                                value_2079 = _Cell(value_2078)
                                                                                                                _stmt_stack[-1].append(value_2079)
                                                                                                                value_2080 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2077, value_2079)
                                                                                                            value_2081 = local_t2p_l2598_5110a52ad7_2074
                                                                                                            value_2082 = value_2081
                                                                                                        value_2083 = _roots.keep(value_2082)
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2084 = local_t2p_l2595_59b0245e7d_1997.get()
                                                                                                                _stmt_stack[-1].append(value_2084)
                                                                                                                value_2085 = _Cell(value_2084)
                                                                                                                _stmt_stack[-1].append(value_2085)
                                                                                                                value_2086 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2085)
                                                                                                                _stmt_stack[-1].append(value_2086)
                                                                                                                local_t2p_l2599_945dfb595f_2086 = value_2086
                                                                                                                _roots.scopes[-1].append(local_t2p_l2599_945dfb595f_2086)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2088 = local_t2p_l2592_7f88551ed6_1933.get()
                                                                                                                _stmt_stack[-1].append(value_2088)
                                                                                                                value_2089 = _Cell(value_2088)
                                                                                                                _stmt_stack[-1].append(value_2089)
                                                                                                                value_2090 = local_t2p_l2599_945dfb595f_2086
                                                                                                                value_2091 = _Cell(value_2090)
                                                                                                                _stmt_stack[-1].append(value_2091)
                                                                                                                value_2092 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2089, value_2091)
                                                                                                            value_2093 = local_t2p_l2599_945dfb595f_2086
                                                                                                            value_2094 = value_2093
                                                                                                        value_2095 = _roots.keep(value_2094)
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2096 = local_t2p_l2429_f0a598bf9f_67.get()
                                                                                                                _stmt_stack[-1].append(value_2096)
                                                                                                                value_2097 = _Cell(value_2096)
                                                                                                                _stmt_stack[-1].append(value_2097)
                                                                                                                value_2098 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2097)
                                                                                                                _stmt_stack[-1].append(value_2098)
                                                                                                                value_2099 = _Cell(value_2098)
                                                                                                                _stmt_stack[-1].append(value_2099)
                                                                                                                value_2100 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                                                _stmt_stack[-1].append(value_2100)
                                                                                                                value_2101 = _Cell(value_2100)
                                                                                                                _stmt_stack[-1].append(value_2101)
                                                                                                                value_2102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2101)
                                                                                                                _stmt_stack[-1].append(value_2102)
                                                                                                                value_2103 = _Cell(value_2102)
                                                                                                                _stmt_stack[-1].append(value_2103)
                                                                                                                value_2104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_2099, value_2103)
                                                                                                                _stmt_stack[-1].append(value_2104)
                                                                                                                local_t2p_l2600_2d595c7e9d_2104 = value_2104
                                                                                                                _roots.scopes[-1].append(local_t2p_l2600_2d595c7e9d_2104)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_2106 = local_t2p_l2593_ab8eb839e7_1937.get()
                                                                                                                _stmt_stack[-1].append(value_2106)
                                                                                                                value_2107 = _Cell(value_2106)
                                                                                                                _stmt_stack[-1].append(value_2107)
                                                                                                                value_2108 = local_t2p_l2600_2d595c7e9d_2104
                                                                                                                value_2109 = _Cell(value_2108)
                                                                                                                _stmt_stack[-1].append(value_2109)
                                                                                                                value_2110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2107, value_2109)
                                                                                                            value_2111 = local_t2p_l2600_2d595c7e9d_2104
                                                                                                            value_2112 = value_2111
                                                                                                        value_2113 = _roots.keep(value_2112)
                                                                                            value_2071()
                                                                                        else:
                                                                                            pass
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_2114 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                    _stmt_stack[-1].append(value_2114)
                                                                                    value_2115 = _Cell(value_2114)
                                                                                    _stmt_stack[-1].append(value_2115)
                                                                                    value_2116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_2115)
                                                                                    _stmt_stack[-1].append(value_2116)
                                                                                    local_t2p_l2594_ea5c1a321f_1971.value = value_2116
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_2117 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                            _stmt_stack[-1].append(value_2117)
                                                                                            value_2118 = _Cell(value_2117)
                                                                                            _stmt_stack[-1].append(value_2118)
                                                                                            value_2119 = _Cell("l")
                                                                                            _stmt_stack[-1].append(value_2119)
                                                                                            value_2120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2118, value_2119)
                                                                                            _stmt_stack[-1].append(value_2120)
                                                                                            value_2121 = _Cell(value_2120)
                                                                                            _stmt_stack[-1].append(value_2121)
                                                                                            value_2122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_2121)
                                                                                            _stmt_stack[-1].append(value_2122)
                                                                                            local_t2p_l2601_3d6a60b0eb_2122 = value_2122
                                                                                            _roots.scopes[-1].append(local_t2p_l2601_3d6a60b0eb_2122)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_2124 = local_t2p_l2601_3d6a60b0eb_2122
                                                                                            value_2125 = _Cell(value_2124)
                                                                                            _stmt_stack[-1].append(value_2125)
                                                                                            value_2126 = _Cell(1.0)
                                                                                            _stmt_stack[-1].append(value_2126)
                                                                                            value_2127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_2125, value_2126)
                                                                                            _stmt_stack[-1].append(value_2127)
                                                                                            local_t2p_l2602_68ee85f8b3_2127 = value_2127
                                                                                            _roots.scopes[-1].append(local_t2p_l2602_68ee85f8b3_2127)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_2129 = local_t2p_l2594_ea5c1a321f_1971.get()
                                                                                            _stmt_stack[-1].append(value_2129)
                                                                                            value_2130 = _Cell(value_2129)
                                                                                            _stmt_stack[-1].append(value_2130)
                                                                                            value_2131 = local_t2p_l2602_68ee85f8b3_2127
                                                                                            value_2132 = _Cell(value_2131)
                                                                                            _stmt_stack[-1].append(value_2132)
                                                                                            value_2133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2130, value_2132)
                                                                                        value_2134 = local_t2p_l2601_3d6a60b0eb_2122
                                                                                        value_2135 = value_2134
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2136 = local_t2p_l2591_aaceddaff7_1929.get()
                                                                            _stmt_stack[-1].append(value_2136)
                                                                            value_2137 = _Cell(value_2136)
                                                                            _stmt_stack[-1].append(value_2137)
                                                                            value_2138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2137)
                                                                            _stmt_stack[-1].append(value_2138)
                                                                            local_t2p_l2603_084089738a_2138 = value_2138
                                                                            _roots.scopes[-1].append(local_t2p_l2603_084089738a_2138)
                                                                        with _roots.heap.statement_context:
                                                                            value_2140 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                                            _stmt_stack[-1].append(value_2140)
                                                                            value_2141 = _Cell(value_2140)
                                                                            _stmt_stack[-1].append(value_2141)
                                                                            value_2142 = local_t2p_l2603_084089738a_2138
                                                                            value_2143 = _Cell(value_2142)
                                                                            _stmt_stack[-1].append(value_2143)
                                                                            value_2144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2141, value_2143)
                                                                        value_2145 = local_t2p_l2603_084089738a_2138
                                                                        value_2146 = value_2145
                                                                    value_2147 = _roots.keep(value_2146)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2148 = local_t2p_l2592_7f88551ed6_1933.get()
                                                                            _stmt_stack[-1].append(value_2148)
                                                                            value_2149 = _Cell(value_2148)
                                                                            _stmt_stack[-1].append(value_2149)
                                                                            value_2150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2149)
                                                                            _stmt_stack[-1].append(value_2150)
                                                                            value_2151 = _Cell(value_2150)
                                                                            _stmt_stack[-1].append(value_2151)
                                                                            value_2152 = local_t2p_l2425_df8ff3e925_51.get()
                                                                            _stmt_stack[-1].append(value_2152)
                                                                            value_2153 = _Cell(value_2152)
                                                                            _stmt_stack[-1].append(value_2153)
                                                                            value_2154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_2151, value_2153)
                                                                            _stmt_stack[-1].append(value_2154)
                                                                            local_t2p_l2604_3f0dd93e69_2154 = value_2154
                                                                            _roots.scopes[-1].append(local_t2p_l2604_3f0dd93e69_2154)
                                                                        with _roots.heap.statement_context:
                                                                            value_2156 = local_t2p_l2571_ed79840e72_1633.get()
                                                                            _stmt_stack[-1].append(value_2156)
                                                                            value_2157 = _Cell(value_2156)
                                                                            _stmt_stack[-1].append(value_2157)
                                                                            value_2158 = local_t2p_l2604_3f0dd93e69_2154
                                                                            value_2159 = _Cell(value_2158)
                                                                            _stmt_stack[-1].append(value_2159)
                                                                            value_2160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2157, value_2159)
                                                                        value_2161 = local_t2p_l2604_3f0dd93e69_2154
                                                                        value_2162 = value_2161
                                                                    value_2163 = _roots.keep(value_2162)
                                                            with _roots.heap.statement_context:
                                                                value_2164 = local_t2p_l2572_c284b25096_1637.get()
                                                                _stmt_stack[-1].append(value_2164)
                                                                value_2165 = _Cell(value_2164)
                                                                _stmt_stack[-1].append(value_2165)
                                                                value_2166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2165)
                                                                _stmt_stack[-1].append(value_2166)
                                                                value_2167 = _Cell(value_2166)
                                                                _stmt_stack[-1].append(value_2167)
                                                                value_2168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2167)
                                                                if value_2168:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_2169 = local_t2p_l2410_073e2042a6_1.get()
                                                                                _stmt_stack[-1].append(value_2169)
                                                                                value_2170 = _Cell(value_2169)
                                                                                _stmt_stack[-1].append(value_2170)
                                                                                value_2171 = _Cell("laneAssignments")
                                                                                _stmt_stack[-1].append(value_2171)
                                                                                value_2172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2170, value_2171)
                                                                                _stmt_stack[-1].append(value_2172)
                                                                                local_t2p_l2605_62ffa0b13a_2172 = value_2172
                                                                                _roots.scopes[-1].append(local_t2p_l2605_62ffa0b13a_2172)
                                                                            with _roots.heap.statement_context:
                                                                                value_2174 = local_t2p_l2605_62ffa0b13a_2172
                                                                                value_2175 = _Cell(value_2174)
                                                                                _stmt_stack[-1].append(value_2175)
                                                                                value_2176 = "set"
                                                                                value_2177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2176,))
                                                                                _stmt_stack[-1].append(value_2177)
                                                                                value_2178 = _Cell(value_2177)
                                                                                _stmt_stack[-1].append(value_2178)
                                                                                value_2179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_2175, value_2178)
                                                                                _stmt_stack[-1].append(value_2179)
                                                                                local_t2p_l2606_482246a2f6_2179 = value_2179
                                                                                _roots.scopes[-1].append(local_t2p_l2606_482246a2f6_2179)
                                                                            with _roots.heap.statement_context:
                                                                                value_2181 = local_t2p_l2605_62ffa0b13a_2172
                                                                                value_2182 = _Cell(value_2181)
                                                                                _stmt_stack[-1].append(value_2182)
                                                                                value_2183 = local_t2p_l2606_482246a2f6_2179
                                                                                value_2184 = _Cell(value_2183)
                                                                                _stmt_stack[-1].append(value_2184)
                                                                                value_2185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_2182, value_2184)
                                                                                _stmt_stack[-1].append(value_2185)
                                                                                local_t2p_l2607_9cdcf8c05f_2185 = value_2185
                                                                                _roots.scopes[-1].append(local_t2p_l2607_9cdcf8c05f_2185)
                                                                            value_2187 = local_t2p_l2607_9cdcf8c05f_2185
                                                                            value_2188 = _Cell(value_2187)
                                                                            _stmt_stack[-1].append(value_2188)
                                                                            value_2189 = local_t2p_l2605_62ffa0b13a_2172
                                                                            value_2190 = _Cell(value_2189)
                                                                            _stmt_stack[-1].append(value_2190)
                                                                            value_2191 = local_t2p_l2606_482246a2f6_2179
                                                                            value_2192 = _Cell(value_2191)
                                                                            _stmt_stack[-1].append(value_2192)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_2193 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                                                    _stmt_stack[-1].append(value_2193)
                                                                                    value_2194 = _Cell(value_2193)
                                                                                    _stmt_stack[-1].append(value_2194)
                                                                                    value_2195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2194)
                                                                                    _stmt_stack[-1].append(value_2195)
                                                                                    value_2196 = _Cell(value_2195)
                                                                                    _stmt_stack[-1].append(value_2196)
                                                                                    value_2197 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                                                    _stmt_stack[-1].append(value_2197)
                                                                                    value_2198 = _Cell(value_2197)
                                                                                    _stmt_stack[-1].append(value_2198)
                                                                                    value_2199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2198)
                                                                                    _stmt_stack[-1].append(value_2199)
                                                                                    value_2200 = _Cell(value_2199)
                                                                                    _stmt_stack[-1].append(value_2200)
                                                                                    value_2201 = _roots.keep(_Vector([value_2196, value_2200], 2))
                                                                                    local_t2p_l2608_4d9e846211_2201 = _roots.bind(_Cell(value_2201))
                                                                                value_2203 = _roots.keep(local_t2p_l2608_4d9e846211_2201)
                                                                                value_2204 = value_2203
                                                                            value_2205 = _Cell(value_2204)
                                                                            _stmt_stack[-1].append(value_2205)
                                                                            value_2206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_2188, value_2190, value_2192, value_2205)
                                                                            _stmt_stack[-1].append(value_2206)
                                                                            value_2207 = value_2206
                                                                else:
                                                                    pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_2208 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                                        _stmt_stack[-1].append(value_2208)
                                                                        value_2209 = _Cell(value_2208)
                                                                        _stmt_stack[-1].append(value_2209)
                                                                        value_2210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2209)
                                                                        _stmt_stack[-1].append(value_2210)
                                                                        value_2211 = _Cell(value_2210)
                                                                        _stmt_stack[-1].append(value_2211)
                                                                        value_2212 = local_t2p_l2410_073e2042a6_1.get()
                                                                        _stmt_stack[-1].append(value_2212)
                                                                        value_2213 = _Cell(value_2212)
                                                                        _stmt_stack[-1].append(value_2213)
                                                                        value_2214 = _Cell("options")
                                                                        _stmt_stack[-1].append(value_2214)
                                                                        value_2215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2213, value_2214)
                                                                        _stmt_stack[-1].append(value_2215)
                                                                        value_2216 = _Cell(value_2215)
                                                                        _stmt_stack[-1].append(value_2216)
                                                                        value_2217 = _Cell("lanes")
                                                                        _stmt_stack[-1].append(value_2217)
                                                                        value_2218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2216, value_2217)
                                                                        _stmt_stack[-1].append(value_2218)
                                                                        value_2219 = _Cell(value_2218)
                                                                        _stmt_stack[-1].append(value_2219)
                                                                        value_2220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_2211, value_2219)
                                                                        _stmt_stack[-1].append(value_2220)
                                                                        local_t2p_l2609_de61bbf02c_2220 = value_2220
                                                                        _roots.scopes[-1].append(local_t2p_l2609_de61bbf02c_2220)
                                                                    with _roots.heap.statement_context:
                                                                        value_2222 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                                        _stmt_stack[-1].append(value_2222)
                                                                        value_2223 = _Cell(value_2222)
                                                                        _stmt_stack[-1].append(value_2223)
                                                                        value_2224 = local_t2p_l2609_de61bbf02c_2220
                                                                        value_2225 = _Cell(value_2224)
                                                                        _stmt_stack[-1].append(value_2225)
                                                                        value_2226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2223, value_2225)
                                                                    value_2227 = local_t2p_l2609_de61bbf02c_2220
                                                                    value_2228 = value_2227
                                                                value_2229 = _roots.keep(value_2228)
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_2230 = local_t2p_l2419_b020fd77bd_21.get()
                                                                        _stmt_stack[-1].append(value_2230)
                                                                        value_2231 = _Cell(value_2230)
                                                                        _stmt_stack[-1].append(value_2231)
                                                                        value_2232 = local_t2p_l2420_5f8d40f5de_26.get()
                                                                        _stmt_stack[-1].append(value_2232)
                                                                        value_2233 = _Cell(value_2232)
                                                                        _stmt_stack[-1].append(value_2233)
                                                                        value_2234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_2231, value_2233)
                                                                        _stmt_stack[-1].append(value_2234)
                                                                        local_t2p_l2610_fca7191765_2234 = value_2234
                                                                        _roots.scopes[-1].append(local_t2p_l2610_fca7191765_2234)
                                                                    with _roots.heap.statement_context:
                                                                        value_2236 = local_t2p_l2571_ed79840e72_1633.get()
                                                                        _stmt_stack[-1].append(value_2236)
                                                                        value_2237 = _Cell(value_2236)
                                                                        _stmt_stack[-1].append(value_2237)
                                                                        value_2238 = local_t2p_l2610_fca7191765_2234
                                                                        value_2239 = _Cell(value_2238)
                                                                        _stmt_stack[-1].append(value_2239)
                                                                        value_2240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2237, value_2239)
                                                                    value_2241 = local_t2p_l2610_fca7191765_2234
                                                                    value_2242 = value_2241
                                                                value_2243 = _roots.keep(value_2242)
                                                        with _roots.heap.statement_context:
                                                            value_2244 = local_t2p_l2572_c284b25096_1637.get()
                                                            _stmt_stack[-1].append(value_2244)
                                                            value_2245 = _Cell(value_2244)
                                                            _stmt_stack[-1].append(value_2245)
                                                            value_2246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2245)
                                                            _stmt_stack[-1].append(value_2246)
                                                            value_2247 = _Cell(value_2246)
                                                            _stmt_stack[-1].append(value_2247)
                                                            value_2248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2247)
                                                            if value_2248:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2249 = local_t2p_l2410_073e2042a6_1.get()
                                                                            _stmt_stack[-1].append(value_2249)
                                                                            value_2250 = _Cell(value_2249)
                                                                            _stmt_stack[-1].append(value_2250)
                                                                            value_2251 = _Cell("laneAssignments")
                                                                            _stmt_stack[-1].append(value_2251)
                                                                            value_2252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2250, value_2251)
                                                                            _stmt_stack[-1].append(value_2252)
                                                                            local_t2p_l2611_006dd8deff_2252 = value_2252
                                                                            _roots.scopes[-1].append(local_t2p_l2611_006dd8deff_2252)
                                                                        with _roots.heap.statement_context:
                                                                            value_2254 = local_t2p_l2611_006dd8deff_2252
                                                                            value_2255 = _Cell(value_2254)
                                                                            _stmt_stack[-1].append(value_2255)
                                                                            value_2256 = "set"
                                                                            value_2257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2256,))
                                                                            _stmt_stack[-1].append(value_2257)
                                                                            value_2258 = _Cell(value_2257)
                                                                            _stmt_stack[-1].append(value_2258)
                                                                            value_2259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_2255, value_2258)
                                                                            _stmt_stack[-1].append(value_2259)
                                                                            local_t2p_l2612_d68874409b_2259 = value_2259
                                                                            _roots.scopes[-1].append(local_t2p_l2612_d68874409b_2259)
                                                                        with _roots.heap.statement_context:
                                                                            value_2261 = local_t2p_l2611_006dd8deff_2252
                                                                            value_2262 = _Cell(value_2261)
                                                                            _stmt_stack[-1].append(value_2262)
                                                                            value_2263 = local_t2p_l2612_d68874409b_2259
                                                                            value_2264 = _Cell(value_2263)
                                                                            _stmt_stack[-1].append(value_2264)
                                                                            value_2265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_2262, value_2264)
                                                                            _stmt_stack[-1].append(value_2265)
                                                                            local_t2p_l2613_c60f8bb757_2265 = value_2265
                                                                            _roots.scopes[-1].append(local_t2p_l2613_c60f8bb757_2265)
                                                                        value_2267 = local_t2p_l2613_c60f8bb757_2265
                                                                        value_2268 = _Cell(value_2267)
                                                                        _stmt_stack[-1].append(value_2268)
                                                                        value_2269 = local_t2p_l2611_006dd8deff_2252
                                                                        value_2270 = _Cell(value_2269)
                                                                        _stmt_stack[-1].append(value_2270)
                                                                        value_2271 = local_t2p_l2612_d68874409b_2259
                                                                        value_2272 = _Cell(value_2271)
                                                                        _stmt_stack[-1].append(value_2272)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_2273 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                                                _stmt_stack[-1].append(value_2273)
                                                                                value_2274 = _Cell(value_2273)
                                                                                _stmt_stack[-1].append(value_2274)
                                                                                value_2275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2274)
                                                                                _stmt_stack[-1].append(value_2275)
                                                                                value_2276 = _Cell(value_2275)
                                                                                _stmt_stack[-1].append(value_2276)
                                                                                value_2277 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                                                _stmt_stack[-1].append(value_2277)
                                                                                value_2278 = _Cell(value_2277)
                                                                                _stmt_stack[-1].append(value_2278)
                                                                                value_2279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2278)
                                                                                _stmt_stack[-1].append(value_2279)
                                                                                value_2280 = _Cell(value_2279)
                                                                                _stmt_stack[-1].append(value_2280)
                                                                                value_2281 = _roots.keep(_Vector([value_2276, value_2280], 2))
                                                                                local_t2p_l2614_64b6db43fa_2281 = _roots.bind(_Cell(value_2281))
                                                                            value_2283 = _roots.keep(local_t2p_l2614_64b6db43fa_2281)
                                                                            value_2284 = value_2283
                                                                        value_2285 = _Cell(value_2284)
                                                                        _stmt_stack[-1].append(value_2285)
                                                                        value_2286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_2268, value_2270, value_2272, value_2285)
                                                                        _stmt_stack[-1].append(value_2286)
                                                                        value_2287 = value_2286
                                                            else:
                                                                pass
                                            value_1915()
                                    with _roots.heap.statement_context:
                                        value_2288 = local_t2p_l2573_0f832ae1f2_1641
                                        value_2289 = _Cell(value_2288)
                                        _stmt_stack[-1].append(value_2289)
                                        def value_2290():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_2291 = local_t2p_l2426_d559016a14_55.get()
                                                    _stmt_stack[-1].append(value_2291)
                                                    value_2292 = _Cell(value_2291)
                                                    _stmt_stack[-1].append(value_2292)
                                                    value_2293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2292)
                                                    _stmt_stack[-1].append(value_2293)
                                                    local_t2p_l2615_2f658c6c21_2293 = value_2293
                                                    _roots.scopes[-1].append(local_t2p_l2615_2f658c6c21_2293)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_2295 = local_t2p_l2615_2f658c6c21_2293
                                                    value_2296 = _Cell(value_2295)
                                                    _stmt_stack[-1].append(value_2296)
                                                    value_2297 = "get"
                                                    value_2298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2297,))
                                                    _stmt_stack[-1].append(value_2298)
                                                    value_2299 = _Cell(value_2298)
                                                    _stmt_stack[-1].append(value_2299)
                                                    value_2300 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_2296, value_2299)
                                                    _stmt_stack[-1].append(value_2300)
                                                    local_t2p_l2616_97124c5666_2300 = value_2300
                                                    _roots.scopes[-1].append(local_t2p_l2616_97124c5666_2300)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_2302 = local_t2p_l2615_2f658c6c21_2293
                                                    value_2303 = _Cell(value_2302)
                                                    _stmt_stack[-1].append(value_2303)
                                                    value_2304 = local_t2p_l2616_97124c5666_2300
                                                    value_2305 = _Cell(value_2304)
                                                    _stmt_stack[-1].append(value_2305)
                                                    value_2306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_2303, value_2305)
                                                    _stmt_stack[-1].append(value_2306)
                                                    local_t2p_l2617_1742403929_2306 = value_2306
                                                    _roots.scopes[-1].append(local_t2p_l2617_1742403929_2306)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_2308 = local_t2p_l2617_1742403929_2306
                                                value_2309 = _Cell(value_2308)
                                                _stmt_stack[-1].append(value_2309)
                                                value_2310 = local_t2p_l2615_2f658c6c21_2293
                                                value_2311 = _Cell(value_2310)
                                                _stmt_stack[-1].append(value_2311)
                                                value_2312 = local_t2p_l2616_97124c5666_2300
                                                value_2313 = _Cell(value_2312)
                                                _stmt_stack[-1].append(value_2313)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_2314 = local_t2p_l2568_45b3acf7d9_1621.get()
                                                        _stmt_stack[-1].append(value_2314)
                                                        value_2315 = _Cell(value_2314)
                                                        _stmt_stack[-1].append(value_2315)
                                                        value_2316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2315)
                                                        _stmt_stack[-1].append(value_2316)
                                                        value_2317 = _Cell(value_2316)
                                                        _stmt_stack[-1].append(value_2317)
                                                        value_2318 = _roots.keep(_Vector([value_2317], 1))
                                                        local_t2p_l2618_c3eb5c4157_2318 = _roots.bind(_Cell(value_2318))
                                                    value_2320 = _roots.keep(local_t2p_l2618_c3eb5c4157_2318)
                                                    value_2321 = value_2320
                                                value_2322 = _Cell(value_2321)
                                                _stmt_stack[-1].append(value_2322)
                                                value_2323 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_2309, value_2311, value_2313, value_2322)
                                                _stmt_stack[-1].append(value_2323)
                                                value_2324 = value_2323
                                            return value_2324
                                        value_2325 = _roots.keep(value_2290())
                                        value_2326 = _Cell(value_2325)
                                        _stmt_stack[-1].append(value_2326)
                                        value_2327 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2289, value_2326)
                                    with _roots.heap.statement_context:
                                        value_2328 = local_t2p_l2574_1685376ba2_1645.get()
                                        _stmt_stack[-1].append(value_2328)
                                        value_2329 = _Cell(value_2328)
                                        _stmt_stack[-1].append(value_2329)
                                        value_2330 = local_t2p_l2573_0f832ae1f2_1641
                                        value_2331 = _Cell(value_2330)
                                        _stmt_stack[-1].append(value_2331)
                                        value_2332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2331)
                                        _stmt_stack[-1].append(value_2332)
                                        value_2333 = _Cell(value_2332)
                                        _stmt_stack[-1].append(value_2333)
                                        value_2334 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_2333)
                                        value_2335 = value_2334
                                        value_2336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2335,))
                                        _stmt_stack[-1].append(value_2336)
                                        value_2337 = _Cell(value_2336)
                                        _stmt_stack[-1].append(value_2337)
                                        value_2338 = "number"
                                        value_2339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2338,))
                                        _stmt_stack[-1].append(value_2339)
                                        value_2340 = _Cell(value_2339)
                                        _stmt_stack[-1].append(value_2340)
                                        value_2341 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_2337, value_2340)
                                        value_2342 = value_2341
                                        value_2343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2342,))
                                        _stmt_stack[-1].append(value_2343)
                                        value_2344 = _Cell(value_2343)
                                        _stmt_stack[-1].append(value_2344)
                                        value_2345 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2344)
                                        if value_2345:
                                            value_2347 = local_t2p_l2573_0f832ae1f2_1641
                                            value_2348 = _Cell(value_2347)
                                            _stmt_stack[-1].append(value_2348)
                                            value_2349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2348)
                                            _stmt_stack[-1].append(value_2349)
                                            value_2346 = value_2349
                                        else:
                                            def value_2350():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_2351 = local_t2p_l2410_073e2042a6_1.get()
                                                        _stmt_stack[-1].append(value_2351)
                                                        value_2352 = _Cell(value_2351)
                                                        _stmt_stack[-1].append(value_2352)
                                                        value_2353 = _Cell("options")
                                                        _stmt_stack[-1].append(value_2353)
                                                        value_2354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2352, value_2353)
                                                        _stmt_stack[-1].append(value_2354)
                                                        local_t2p_l2619_66cc41cc57_2354 = value_2354
                                                        _roots.scopes[-1].append(local_t2p_l2619_66cc41cc57_2354)
                                                    with _roots.heap.statement_context:
                                                        value_2356 = local_t2p_l2619_66cc41cc57_2354
                                                        value_2357 = _Cell(value_2356)
                                                        _stmt_stack[-1].append(value_2357)
                                                        value_2358 = "estimateSize"
                                                        value_2359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2358,))
                                                        _stmt_stack[-1].append(value_2359)
                                                        value_2360 = _Cell(value_2359)
                                                        _stmt_stack[-1].append(value_2360)
                                                        value_2361 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_2357, value_2360)
                                                        _stmt_stack[-1].append(value_2361)
                                                        local_t2p_l2620_8127273fb5_2361 = value_2361
                                                        _roots.scopes[-1].append(local_t2p_l2620_8127273fb5_2361)
                                                    with _roots.heap.statement_context:
                                                        value_2363 = local_t2p_l2619_66cc41cc57_2354
                                                        value_2364 = _Cell(value_2363)
                                                        _stmt_stack[-1].append(value_2364)
                                                        value_2365 = local_t2p_l2620_8127273fb5_2361
                                                        value_2366 = _Cell(value_2365)
                                                        _stmt_stack[-1].append(value_2366)
                                                        value_2367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_2364, value_2366)
                                                        _stmt_stack[-1].append(value_2367)
                                                        local_t2p_l2621_c967de8961_2367 = value_2367
                                                        _roots.scopes[-1].append(local_t2p_l2621_c967de8961_2367)
                                                    value_2369 = local_t2p_l2621_c967de8961_2367
                                                    value_2370 = _Cell(value_2369)
                                                    _stmt_stack[-1].append(value_2370)
                                                    value_2371 = local_t2p_l2619_66cc41cc57_2354
                                                    value_2372 = _Cell(value_2371)
                                                    _stmt_stack[-1].append(value_2372)
                                                    value_2373 = local_t2p_l2620_8127273fb5_2361
                                                    value_2374 = _Cell(value_2373)
                                                    _stmt_stack[-1].append(value_2374)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_2375 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                            _stmt_stack[-1].append(value_2375)
                                                            value_2376 = _Cell(value_2375)
                                                            _stmt_stack[-1].append(value_2376)
                                                            value_2377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2376)
                                                            _stmt_stack[-1].append(value_2377)
                                                            value_2378 = _Cell(value_2377)
                                                            _stmt_stack[-1].append(value_2378)
                                                            value_2379 = _roots.keep(_Vector([value_2378], 1))
                                                            local_t2p_l2622_3b5bba7ef5_2379 = _roots.bind(_Cell(value_2379))
                                                        value_2381 = _roots.keep(local_t2p_l2622_3b5bba7ef5_2379)
                                                        value_2382 = value_2381
                                                    value_2383 = _Cell(value_2382)
                                                    _stmt_stack[-1].append(value_2383)
                                                    value_2384 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_2370, value_2372, value_2374, value_2383)
                                                    _stmt_stack[-1].append(value_2384)
                                                    value_2385 = value_2384
                                                return value_2385
                                            value_2386 = _roots.keep(value_2350())
                                            value_2346 = value_2386
                                        value_2387 = _Cell(value_2346)
                                        _stmt_stack[-1].append(value_2387)
                                        value_2388 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2329, value_2387)
                                    _stmt_stack.append([])
                                    try:
                                        value_2389 = local_t2p_l2575_ec1aeecb31_1649.get()
                                        _stmt_stack[-1].append(value_2389)
                                        value_2390 = _Cell(value_2389)
                                        _stmt_stack[-1].append(value_2390)
                                        value_2391 = local_t2p_l2571_ed79840e72_1633.get()
                                        _stmt_stack[-1].append(value_2391)
                                        value_2392 = _Cell(value_2391)
                                        _stmt_stack[-1].append(value_2392)
                                        value_2393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2392)
                                        _stmt_stack[-1].append(value_2393)
                                        value_2394 = _Cell(value_2393)
                                        _stmt_stack[-1].append(value_2394)
                                        value_2395 = local_t2p_l2574_1685376ba2_1645.get()
                                        _stmt_stack[-1].append(value_2395)
                                        value_2396 = _Cell(value_2395)
                                        _stmt_stack[-1].append(value_2396)
                                        value_2397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2396)
                                        _stmt_stack[-1].append(value_2397)
                                        value_2398 = _Cell(value_2397)
                                        _stmt_stack[-1].append(value_2398)
                                        value_2399 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_2394, value_2398)
                                        _stmt_stack[-1].append(value_2399)
                                        value_2400 = _Cell(value_2399)
                                        _stmt_stack[-1].append(value_2400)
                                        value_2401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2390, value_2400)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_2402():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_2403 = local_t2p_l2428_80b17c7690_63.get()
                                                    _stmt_stack[-1].append(value_2403)
                                                    value_2404 = _Cell(value_2403)
                                                    _stmt_stack[-1].append(value_2404)
                                                    value_2405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2404)
                                                    _stmt_stack[-1].append(value_2405)
                                                    local_t2p_l2623_4d66d539eb_2405 = value_2405
                                                    _roots.scopes[-1].append(local_t2p_l2623_4d66d539eb_2405)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_2407 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                    _stmt_stack[-1].append(value_2407)
                                                    value_2408 = _Cell(value_2407)
                                                    _stmt_stack[-1].append(value_2408)
                                                    value_2409 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2408)
                                                    _stmt_stack[-1].append(value_2409)
                                                    local_t2p_l2624_5b39513ebe_2409 = value_2409
                                                    _roots.scopes[-1].append(local_t2p_l2624_5b39513ebe_2409)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_2411 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_2411)
                                                                local_t2p_l2625_0ac5c67c67_2411 = value_2411
                                                                _roots.scopes[-1].append(local_t2p_l2625_0ac5c67c67_2411)
                                                            with _roots.heap.statement_context:
                                                                value_2413 = local_t2p_l2625_0ac5c67c67_2411
                                                                value_2414 = _Cell(value_2413)
                                                                _stmt_stack[-1].append(value_2414)
                                                                value_2415 = _Cell("index")
                                                                _stmt_stack[-1].append(value_2415)
                                                                value_2416 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                                _stmt_stack[-1].append(value_2416)
                                                                value_2417 = _Cell(value_2416)
                                                                _stmt_stack[-1].append(value_2417)
                                                                value_2418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2417)
                                                                _stmt_stack[-1].append(value_2418)
                                                                value_2419 = _Cell(value_2418)
                                                                _stmt_stack[-1].append(value_2419)
                                                                value_2420 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2414, value_2415, value_2419)
                                                            with _roots.heap.statement_context:
                                                                value_2421 = local_t2p_l2625_0ac5c67c67_2411
                                                                value_2422 = _Cell(value_2421)
                                                                _stmt_stack[-1].append(value_2422)
                                                                value_2423 = _Cell("start")
                                                                _stmt_stack[-1].append(value_2423)
                                                                value_2424 = local_t2p_l2571_ed79840e72_1633.get()
                                                                _stmt_stack[-1].append(value_2424)
                                                                value_2425 = _Cell(value_2424)
                                                                _stmt_stack[-1].append(value_2425)
                                                                value_2426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2425)
                                                                _stmt_stack[-1].append(value_2426)
                                                                value_2427 = _Cell(value_2426)
                                                                _stmt_stack[-1].append(value_2427)
                                                                value_2428 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2422, value_2423, value_2427)
                                                            with _roots.heap.statement_context:
                                                                value_2429 = local_t2p_l2625_0ac5c67c67_2411
                                                                value_2430 = _Cell(value_2429)
                                                                _stmt_stack[-1].append(value_2430)
                                                                value_2431 = _Cell("size")
                                                                _stmt_stack[-1].append(value_2431)
                                                                value_2432 = local_t2p_l2574_1685376ba2_1645.get()
                                                                _stmt_stack[-1].append(value_2432)
                                                                value_2433 = _Cell(value_2432)
                                                                _stmt_stack[-1].append(value_2433)
                                                                value_2434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2433)
                                                                _stmt_stack[-1].append(value_2434)
                                                                value_2435 = _Cell(value_2434)
                                                                _stmt_stack[-1].append(value_2435)
                                                                value_2436 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2430, value_2431, value_2435)
                                                            with _roots.heap.statement_context:
                                                                value_2437 = local_t2p_l2625_0ac5c67c67_2411
                                                                value_2438 = _Cell(value_2437)
                                                                _stmt_stack[-1].append(value_2438)
                                                                value_2439 = _Cell("end")
                                                                _stmt_stack[-1].append(value_2439)
                                                                value_2440 = local_t2p_l2575_ec1aeecb31_1649.get()
                                                                _stmt_stack[-1].append(value_2440)
                                                                value_2441 = _Cell(value_2440)
                                                                _stmt_stack[-1].append(value_2441)
                                                                value_2442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2441)
                                                                _stmt_stack[-1].append(value_2442)
                                                                value_2443 = _Cell(value_2442)
                                                                _stmt_stack[-1].append(value_2443)
                                                                value_2444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2438, value_2439, value_2443)
                                                            with _roots.heap.statement_context:
                                                                value_2445 = local_t2p_l2625_0ac5c67c67_2411
                                                                value_2446 = _Cell(value_2445)
                                                                _stmt_stack[-1].append(value_2446)
                                                                value_2447 = _Cell("key")
                                                                _stmt_stack[-1].append(value_2447)
                                                                value_2448 = local_t2p_l2568_45b3acf7d9_1621.get()
                                                                _stmt_stack[-1].append(value_2448)
                                                                value_2449 = _Cell(value_2448)
                                                                _stmt_stack[-1].append(value_2449)
                                                                value_2450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2449)
                                                                _stmt_stack[-1].append(value_2450)
                                                                value_2451 = _Cell(value_2450)
                                                                _stmt_stack[-1].append(value_2451)
                                                                value_2452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2446, value_2447, value_2451)
                                                            with _roots.heap.statement_context:
                                                                value_2453 = local_t2p_l2625_0ac5c67c67_2411
                                                                value_2454 = _Cell(value_2453)
                                                                _stmt_stack[-1].append(value_2454)
                                                                value_2455 = _Cell("lane")
                                                                _stmt_stack[-1].append(value_2455)
                                                                value_2456 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                                _stmt_stack[-1].append(value_2456)
                                                                value_2457 = _Cell(value_2456)
                                                                _stmt_stack[-1].append(value_2457)
                                                                value_2458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2457)
                                                                _stmt_stack[-1].append(value_2458)
                                                                value_2459 = _Cell(value_2458)
                                                                _stmt_stack[-1].append(value_2459)
                                                                value_2460 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2454, value_2455, value_2459)
                                                            value_2461 = local_t2p_l2625_0ac5c67c67_2411
                                                            value_2462 = value_2461
                                                        local_t2p_l2626_7b4300c799_2462 = value_2462
                                                        _roots.scopes[-1].append(local_t2p_l2626_7b4300c799_2462)
                                                    with _roots.heap.statement_context:
                                                        value_2464 = local_t2p_l2623_4d66d539eb_2405
                                                        value_2465 = _Cell(value_2464)
                                                        _stmt_stack[-1].append(value_2465)
                                                        value_2466 = local_t2p_l2624_5b39513ebe_2409
                                                        value_2467 = _Cell(value_2466)
                                                        _stmt_stack[-1].append(value_2467)
                                                        value_2468 = local_t2p_l2626_7b4300c799_2462
                                                        value_2469 = _Cell(value_2468)
                                                        _stmt_stack[-1].append(value_2469)
                                                        value_2470 = _Cell(True)
                                                        _stmt_stack[-1].append(value_2470)
                                                        value_2471 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2465, value_2467, value_2469, value_2470)
                                                    value_2472 = local_t2p_l2626_7b4300c799_2462
                                                    value_2473 = value_2472
                                                value_2474 = _roots.keep(value_2473)
                                            return value_2474
                                        value_2475 = _roots.keep(value_2402())
                                    with _roots.heap.statement_context:
                                        value_2476 = local_t2p_l2429_f0a598bf9f_67.get()
                                        _stmt_stack[-1].append(value_2476)
                                        value_2477 = _Cell(value_2476)
                                        _stmt_stack[-1].append(value_2477)
                                        value_2478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2477)
                                        _stmt_stack[-1].append(value_2478)
                                        value_2479 = _Cell(value_2478)
                                        _stmt_stack[-1].append(value_2479)
                                        value_2480 = local_t2p_l2570_dcb02b1c23_1629.get()
                                        _stmt_stack[-1].append(value_2480)
                                        value_2481 = _Cell(value_2480)
                                        _stmt_stack[-1].append(value_2481)
                                        value_2482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2481)
                                        _stmt_stack[-1].append(value_2482)
                                        value_2483 = _Cell(value_2482)
                                        _stmt_stack[-1].append(value_2483)
                                        value_2484 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_2479, value_2483)
                                        _stmt_stack[-1].append(value_2484)
                                        value_2485 = _Cell(value_2484)
                                        _stmt_stack[-1].append(value_2485)
                                        def value_2486():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_2487 = 0.0
                                                    value_2488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_2487,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_2489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_2489)
                                                value_2490 = value_2489
                                            return value_2490
                                        value_2491 = _roots.keep(value_2486())
                                        value_2492 = _Cell(value_2491)
                                        _stmt_stack[-1].append(value_2492)
                                        value_2493 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_2485, value_2492)
                                        value_2494 = value_2493
                                        value_2495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2494,))
                                        _stmt_stack[-1].append(value_2495)
                                        value_2496 = _Cell(value_2495)
                                        _stmt_stack[-1].append(value_2496)
                                        value_2497 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2496)
                                        if value_2497:
                                            def value_2498():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_2499 = local_t2p_l2431_5391f508e6_75.get()
                                                            _stmt_stack[-1].append(value_2499)
                                                            value_2500 = _Cell(value_2499)
                                                            _stmt_stack[-1].append(value_2500)
                                                            value_2501 = _Cell("filledLanes")
                                                            _stmt_stack[-1].append(value_2501)
                                                            value_2502 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2500, value_2501)
                                                            _stmt_stack[-1].append(value_2502)
                                                            value_2503 = _Cell(value_2502)
                                                            _stmt_stack[-1].append(value_2503)
                                                            value_2504 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_2503)
                                                            _stmt_stack[-1].append(value_2504)
                                                            local_t2p_l2627_8f038299e1_2504 = value_2504
                                                            _roots.scopes[-1].append(local_t2p_l2627_8f038299e1_2504)
                                                        with _roots.heap.statement_context:
                                                            value_2506 = local_t2p_l2627_8f038299e1_2504
                                                            value_2507 = _Cell(value_2506)
                                                            _stmt_stack[-1].append(value_2507)
                                                            value_2508 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_2508)
                                                            value_2509 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_2507, value_2508)
                                                            _stmt_stack[-1].append(value_2509)
                                                            local_t2p_l2628_bf5bed9e6d_2509 = value_2509
                                                            _roots.scopes[-1].append(local_t2p_l2628_bf5bed9e6d_2509)
                                                        with _roots.heap.statement_context:
                                                            value_2511 = local_t2p_l2431_5391f508e6_75.get()
                                                            _stmt_stack[-1].append(value_2511)
                                                            value_2512 = _Cell(value_2511)
                                                            _stmt_stack[-1].append(value_2512)
                                                            value_2513 = local_t2p_l2628_bf5bed9e6d_2509
                                                            value_2514 = _Cell(value_2513)
                                                            _stmt_stack[-1].append(value_2514)
                                                            value_2515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2512, value_2514)
                                                        value_2516 = local_t2p_l2627_8f038299e1_2504
                                                        value_2517 = value_2516
                                            value_2498()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_2518():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_2519 = local_t2p_l2429_f0a598bf9f_67.get()
                                                    _stmt_stack[-1].append(value_2519)
                                                    value_2520 = _Cell(value_2519)
                                                    _stmt_stack[-1].append(value_2520)
                                                    value_2521 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2520)
                                                    _stmt_stack[-1].append(value_2521)
                                                    local_t2p_l2629_622a57bfde_2521 = value_2521
                                                    _roots.scopes[-1].append(local_t2p_l2629_622a57bfde_2521)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_2523 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                    _stmt_stack[-1].append(value_2523)
                                                    value_2524 = _Cell(value_2523)
                                                    _stmt_stack[-1].append(value_2524)
                                                    value_2525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2524)
                                                    _stmt_stack[-1].append(value_2525)
                                                    local_t2p_l2630_9eb1e8ccca_2525 = value_2525
                                                    _roots.scopes[-1].append(local_t2p_l2630_9eb1e8ccca_2525)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_2527 = local_t2p_l2567_2b1d7feea3_1594.get()
                                                        _stmt_stack[-1].append(value_2527)
                                                        value_2528 = _Cell(value_2527)
                                                        _stmt_stack[-1].append(value_2528)
                                                        value_2529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2528)
                                                        _stmt_stack[-1].append(value_2529)
                                                        local_t2p_l2631_8bbb6d3601_2529 = value_2529
                                                        _roots.scopes[-1].append(local_t2p_l2631_8bbb6d3601_2529)
                                                    with _roots.heap.statement_context:
                                                        value_2531 = local_t2p_l2629_622a57bfde_2521
                                                        value_2532 = _Cell(value_2531)
                                                        _stmt_stack[-1].append(value_2532)
                                                        value_2533 = local_t2p_l2630_9eb1e8ccca_2525
                                                        value_2534 = _Cell(value_2533)
                                                        _stmt_stack[-1].append(value_2534)
                                                        value_2535 = local_t2p_l2631_8bbb6d3601_2529
                                                        value_2536 = _Cell(value_2535)
                                                        _stmt_stack[-1].append(value_2536)
                                                        value_2537 = _Cell(True)
                                                        _stmt_stack[-1].append(value_2537)
                                                        value_2538 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2532, value_2534, value_2536, value_2537)
                                                    value_2539 = local_t2p_l2631_8bbb6d3601_2529
                                                    value_2540 = value_2539
                                                value_2541 = _roots.keep(value_2540)
                                            return value_2541
                                        value_2542 = _roots.keep(value_2518())
                                    with _roots.heap.statement_context:
                                        def value_2543():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_2544 = local_t2p_l2430_32489bd4f0_71.get()
                                                    _stmt_stack[-1].append(value_2544)
                                                    value_2545 = _Cell(value_2544)
                                                    _stmt_stack[-1].append(value_2545)
                                                    value_2546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2545)
                                                    _stmt_stack[-1].append(value_2546)
                                                    local_t2p_l2632_1064e526d8_2546 = value_2546
                                                    _roots.scopes[-1].append(local_t2p_l2632_1064e526d8_2546)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_2548 = local_t2p_l2570_dcb02b1c23_1629.get()
                                                    _stmt_stack[-1].append(value_2548)
                                                    value_2549 = _Cell(value_2548)
                                                    _stmt_stack[-1].append(value_2549)
                                                    value_2550 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2549)
                                                    _stmt_stack[-1].append(value_2550)
                                                    local_t2p_l2633_f1f79225a8_2550 = value_2550
                                                    _roots.scopes[-1].append(local_t2p_l2633_f1f79225a8_2550)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_2552 = local_t2p_l2575_ec1aeecb31_1649.get()
                                                        _stmt_stack[-1].append(value_2552)
                                                        value_2553 = _Cell(value_2552)
                                                        _stmt_stack[-1].append(value_2553)
                                                        value_2554 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2553)
                                                        _stmt_stack[-1].append(value_2554)
                                                        local_t2p_l2634_62fc095f2f_2554 = value_2554
                                                        _roots.scopes[-1].append(local_t2p_l2634_62fc095f2f_2554)
                                                    with _roots.heap.statement_context:
                                                        value_2556 = local_t2p_l2632_1064e526d8_2546
                                                        value_2557 = _Cell(value_2556)
                                                        _stmt_stack[-1].append(value_2557)
                                                        value_2558 = local_t2p_l2633_f1f79225a8_2550
                                                        value_2559 = _Cell(value_2558)
                                                        _stmt_stack[-1].append(value_2559)
                                                        value_2560 = local_t2p_l2634_62fc095f2f_2554
                                                        value_2561 = _Cell(value_2560)
                                                        _stmt_stack[-1].append(value_2561)
                                                        value_2562 = _Cell(True)
                                                        _stmt_stack[-1].append(value_2562)
                                                        value_2563 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2557, value_2559, value_2561, value_2562)
                                                    value_2564 = local_t2p_l2634_62fc095f2f_2554
                                                    value_2565 = value_2564
                                                value_2566 = _roots.keep(value_2565)
                                            return value_2566
                                        value_2567 = _roots.keep(value_2543())
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_2568 = local_t2p_l2567_2b1d7feea3_1594.get()
                                    _stmt_stack[-1].append(value_2568)
                                    value_2569 = _Cell(value_2568)
                                    _stmt_stack[-1].append(value_2569)
                                    value_2570 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_2569)
                                    _stmt_stack[-1].append(value_2570)
                                    local_t2p_l2567_2b1d7feea3_1594.value = value_2570
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_2571 = local_t2p_l2567_2b1d7feea3_1594.get()
                                            _stmt_stack[-1].append(value_2571)
                                            value_2572 = _Cell(value_2571)
                                            _stmt_stack[-1].append(value_2572)
                                            value_2573 = _Cell("i")
                                            _stmt_stack[-1].append(value_2573)
                                            value_2574 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2572, value_2573)
                                            _stmt_stack[-1].append(value_2574)
                                            value_2575 = _Cell(value_2574)
                                            _stmt_stack[-1].append(value_2575)
                                            value_2576 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_2575)
                                            _stmt_stack[-1].append(value_2576)
                                            local_t2p_l2635_bd99457d47_2576 = value_2576
                                            _roots.scopes[-1].append(local_t2p_l2635_bd99457d47_2576)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_2578 = local_t2p_l2635_bd99457d47_2576
                                            value_2579 = _Cell(value_2578)
                                            _stmt_stack[-1].append(value_2579)
                                            value_2580 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_2580)
                                            value_2581 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_2579, value_2580)
                                            _stmt_stack[-1].append(value_2581)
                                            local_t2p_l2636_043cf7a3dc_2581 = value_2581
                                            _roots.scopes[-1].append(local_t2p_l2636_043cf7a3dc_2581)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_2583 = local_t2p_l2567_2b1d7feea3_1594.get()
                                            _stmt_stack[-1].append(value_2583)
                                            value_2584 = _Cell(value_2583)
                                            _stmt_stack[-1].append(value_2584)
                                            value_2585 = local_t2p_l2636_043cf7a3dc_2581
                                            value_2586 = _Cell(value_2585)
                                            _stmt_stack[-1].append(value_2586)
                                            value_2587 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2584, value_2586)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_2588 = local_t2p_l2635_bd99457d47_2576
                                        value_2589 = value_2588
                                except (_Return, _Thrown) as _stmt_error:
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2590 = local_t2p_l2410_073e2042a6_1.get()
                        local_t2p_l2637_e1b25702c3_2590 = value_2590
                        _roots.scopes[-1].append(local_t2p_l2637_e1b25702c3_2590)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2592 = "measurementsCache"
                        value_2593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2592,))
                        local_t2p_l2638_aeecc47dc1_2593 = value_2593
                        _roots.scopes[-1].append(local_t2p_l2638_aeecc47dc1_2593)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2595 = local_t2p_l2428_80b17c7690_63.get()
                            _stmt_stack[-1].append(value_2595)
                            value_2596 = _Cell(value_2595)
                            _stmt_stack[-1].append(value_2596)
                            value_2597 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2596)
                            _stmt_stack[-1].append(value_2597)
                            local_t2p_l2639_5ac30c922b_2597 = value_2597
                            _roots.scopes[-1].append(local_t2p_l2639_5ac30c922b_2597)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2599 = local_t2p_l2637_e1b25702c3_2590
                            value_2600 = _Cell(value_2599)
                            _stmt_stack[-1].append(value_2600)
                            value_2601 = local_t2p_l2638_aeecc47dc1_2593
                            value_2602 = _Cell(value_2601)
                            _stmt_stack[-1].append(value_2602)
                            value_2603 = local_t2p_l2639_5ac30c922b_2597
                            value_2604 = _Cell(value_2603)
                            _stmt_stack[-1].append(value_2604)
                            value_2605 = _Cell(True)
                            _stmt_stack[-1].append(value_2605)
                            value_2606 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2600, value_2602, value_2604, value_2605)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2607 = local_t2p_l2639_5ac30c922b_2597
                        value_2608 = value_2607
                    value_2609 = _roots.keep(value_2608)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2610 = local_t2p_l2428_80b17c7690_63.get()
                _stmt_stack[-1].append(value_2610)
                value_2611 = _Cell(value_2610)
                _stmt_stack[-1].append(value_2611)
                value_2612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2611)
                _stmt_stack[-1].append(value_2612)
                raise _Return(value_2612)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2613)
                raise _Return(value_2613)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96 = False
def fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96(state, local_t2p_l2676_d621fb9f8b_0, local_t2p_l2677_c0b0a795d2_1, local_t2p_l2678_e604e47136_2, local_t2p_l2679_6bc98fd03f_3, local_t2p_l2680_bff87c0e41_4, local_t2p_l2681_1849d71306_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96 = True
    with state._heap.frame(state, (local_t2p_l2676_d621fb9f8b_0, local_t2p_l2677_c0b0a795d2_1, local_t2p_l2678_e604e47136_2, local_t2p_l2679_6bc98fd03f_3, local_t2p_l2680_bff87c0e41_4, local_t2p_l2681_1849d71306_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2676_d621fb9f8b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2677_c0b0a795d2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2681_1849d71306_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2678_e604e47136_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2679_6bc98fd03f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_18971____bf06218ae5(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac = False
def fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac(state, local_t2p_l2719_2e5d3ec7e6_0, local_t2p_l2720_85a5ab0bdf_1, local_t2p_l2721_d5b2e90a01_2, local_t2p_l2722_c8511b3ffc_3, local_t2p_l2723_335b374f26_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac = True
    with state._heap.frame(state, (local_t2p_l2719_2e5d3ec7e6_0, local_t2p_l2720_85a5ab0bdf_1, local_t2p_l2721_d5b2e90a01_2, local_t2p_l2722_c8511b3ffc_3, local_t2p_l2723_335b374f26_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("startIndex")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2724_7a41f7a24a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2724_7a41f7a24a_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("endIndex")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2725_184d5c3999_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2725_184d5c3999_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("range")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2726_5408b73ac5_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2726_5408b73ac5_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2724_7a41f7a24a_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2725_184d5c3999_12
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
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
                value_28 = local_t2p_l2726_5408b73ac5_16
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l2720_85a5ab0bdf_1.get()
                        local_t2p_l2727_3707101972_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l2727_3707101972_30)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l2727_3707101972_30
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "calculateRange"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l2728_20eb83c28a_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l2728_20eb83c28a_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l2727_3707101972_30
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l2728_20eb83c28a_37
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l2729_4acbf1fbfd_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l2729_4acbf1fbfd_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = local_t2p_l2729_4acbf1fbfd_43
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l2727_3707101972_30
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l2728_20eb83c28a_37
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    with _roots.heap.scope_context:
                        try:
                            value_51 = _Vector([], 0)
                            local_t2p_l2730_ab07790db6_51 = _roots.bind(_Cell(value_51))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l2730_ab07790db6_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l2726_5408b73ac5_16
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                if value_64:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l2726_5408b73ac5_16
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("startIndex")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l2731_31cfe86c7f_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l2731_31cfe86c7f_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l2724_7a41f7a24a_8
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l2731_31cfe86c7f_70
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = local_t2p_l2731_31cfe86c7f_70
                                value_78 = value_77
                            value_79 = _roots.keep(value_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l2726_5408b73ac5_16
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("endIndex")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l2732_79cec42f0e_85 = value_85
                                    _roots.scopes[-1].append(local_t2p_l2732_79cec42f0e_85)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l2725_184d5c3999_12
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l2732_79cec42f0e_85
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_90)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_92 = local_t2p_l2732_79cec42f0e_85
                                value_93 = value_92
                            value_94 = _roots.keep(value_93)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_95 = local_t2p_l2720_85a5ab0bdf_1.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("maybeNotify")
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l2733_78d7a10d67_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l2733_78d7a10d67_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l2733_78d7a10d67_98
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = "updateDeps"
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_101, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l2734_635ad4ada6_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l2734_635ad4ada6_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l2733_78d7a10d67_98
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l2734_635ad4ada6_105
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_108, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l2735_c034ba3038_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l2735_c034ba3038_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = local_t2p_l2735_c034ba3038_111
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = local_t2p_l2733_78d7a10d67_98
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = local_t2p_l2734_635ad4ada6_105
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l2720_85a5ab0bdf_1.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("isScrolling")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l2724_7a41f7a24a_8
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l2725_184d5c3999_12
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _roots.keep(_Vector([value_123, value_127, value_131], 3))
                                    local_t2p_l2736_cb9a03fa13_132 = _roots.bind(_Cell(value_132))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_134 = _roots.keep(local_t2p_l2736_cb9a03fa13_132)
                                value_135 = value_134
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _roots.keep(_Vector([value_138], 1))
                            local_t2p_l2737_844783ef6a_139 = _roots.bind(_Cell(value_139))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = _roots.keep(local_t2p_l2737_844783ef6a_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_114, value_116, value_118, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_146 = local_t2p_l2720_85a5ab0bdf_1.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("options")
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("rangeExtractor")
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l2720_85a5ab0bdf_1.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell("options")
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell("overscan")
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l2720_85a5ab0bdf_1.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell("options")
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_163, value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell("count")
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_166, value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = local_t2p_l2724_7a41f7a24a_8
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l2725_184d5c3999_12
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _roots.keep(_Vector([value_153, value_161, value_169, value_173, value_177], 5))
                        local_t2p_l2738_8852c151a6_178 = _roots.bind(_Cell(value_178))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_180 = _roots.keep(local_t2p_l2738_8852c151a6_178)
                    value_181 = value_180
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_182)
                _stmt_stack[-1].append(value_183)
                _roots.operands[0].append(value_183)
                return value_183
            except (_Return, _Thrown) as _stmt_error:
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
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_184)
                return value_184
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe = False
def fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe(state, local_t2p_l3171_a9d1554442_0, local_t2p_l3172_7fe50d621f_1, local_t2p_l3173_821a3e4d8e_2, local_t2p_l3174_247a6b1ad1_3, local_t2p_l3175_ddd25f9eec_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24209____07453b04fe = True
    with state._heap.frame(state, (local_t2p_l3171_a9d1554442_0, local_t2p_l3172_7fe50d621f_1, local_t2p_l3173_821a3e4d8e_2, local_t2p_l3174_247a6b1ad1_3, local_t2p_l3175_ddd25f9eec_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Math")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l3176_6234fea182_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l3176_6234fea182_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l3176_6234fea182_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "max"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l3177_c1217855ad_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3177_c1217855ad_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3176_6234fea182_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l3177_c1217855ad_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l3178_41261fd596_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l3178_41261fd596_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l3178_41261fd596_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l3176_6234fea182_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l3177_c1217855ad_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l3172_7fe50d621f_1.get()
                                    local_t2p_l3179_b8e978b532_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l3179_b8e978b532_29)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l3179_b8e978b532_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = "getMaxScrollOffset"
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l3180_387094f3e4_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l3180_387094f3e4_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l3179_b8e978b532_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l3180_387094f3e4_36
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l3181_7b1289f2a0_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l3181_7b1289f2a0_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l3181_7b1289f2a0_42
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l3179_b8e978b532_29
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l3180_387094f3e4_36
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                with _roots.heap.scope_context:
                                    try:
                                        value_50 = _Vector([], 0)
                                        local_t2p_l3182_aa5aa39658_50 = _roots.bind(_Cell(value_50))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_52 = _roots.keep(local_t2p_l3182_aa5aa39658_50)
                                    value_53 = value_52
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = local_t2p_l3172_7fe50d621f_1.get()
                                    local_t2p_l3183_acf21de5dd_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l3183_acf21de5dd_58)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l3183_acf21de5dd_58
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = "getScrollOffset"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l3184_c8889b45c8_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l3184_c8889b45c8_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l3183_acf21de5dd_58
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l3184_c8889b45c8_65
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l3185_a63379f993_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l3185_a63379f993_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l3185_a63379f993_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l3183_acf21de5dd_58
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l3184_c8889b45c8_65
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = _Vector([], 0)
                                        local_t2p_l3186_8ceb180a2d_79 = _roots.bind(_Cell(value_79))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_81 = _roots.keep(local_t2p_l3186_8ceb180a2d_79)
                                    value_82 = value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_57, value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = 0.0
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _roots.keep(_Vector([value_88, value_91], 2))
                            local_t2p_l3187_dca8c4f939_92 = _roots.bind(_Cell(value_92))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l3187_dca8c4f939_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_99)
                return value_99
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9(state, local_t2p_l3459_74a0134125_0, local_t2p_l3460_6f95e04e75_1, local_t2p_l3461_0318d228cb_2, local_t2p_l3462_c8c926eca0_3, local_t2p_l3463_1e9ec76b6c_4, local_t2p_l3464_8349e618b6_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_26645____831efa56e9 = True
    with state._heap.frame(state, (local_t2p_l3459_74a0134125_0, local_t2p_l3460_6f95e04e75_1, local_t2p_l3461_0318d228cb_2, local_t2p_l3462_c8c926eca0_3, local_t2p_l3463_1e9ec76b6c_4, local_t2p_l3464_8349e618b6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l3464_8349e618b6_5.get()
                        local_t2p_l3465_85793c6c64_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l3465_85793c6c64_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l3465_85793c6c64_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l3466_787f682176_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l3466_787f682176_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = local_t2p_l3466_787f682176_13
                            value_16 = value_15
                        value_12 = value_16
                    else:
                        value_17 = local_t2p_l3465_85793c6c64_7
                        value_12 = value_17
                    value_18 = _roots.keep(value_12)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l3467_f6af81faf5_20 = value_20
                _roots.scopes[-1].append(local_t2p_l3467_f6af81faf5_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_22 = local_t2p_l3467_f6af81faf5_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("behavior")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3468_40c44088df_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3468_40c44088df_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l3468_40c44088df_25
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_29 = _storage._equal_e18b50ad06c684(value_27, value_28)
                    if value_29:
                        value_31 = "auto"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_30 = value_32
                    else:
                        value_33 = local_t2p_l3468_40c44088df_25
                        value_30 = value_33
                    value_34 = _roots.keep(value_30)
                local_t2p_l3469_9b2211ab75_34 = value_34
                _roots.scopes[-1].append(local_t2p_l3469_9b2211ab75_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l3460_6f95e04e75_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("options")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("count")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = 0.0
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("Gt")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_43, value_46, value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_53 = local_t2p_l3460_6f95e04e75_1.get()
                                local_t2p_l3470_fcc3c1e2c8_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l3470_fcc3c1e2c8_53)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l3470_fcc3c1e2c8_53
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = "scrollToIndex"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l3471_cc85743ba9_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l3471_cc85743ba9_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l3470_fcc3c1e2c8_53
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l3471_cc85743ba9_60
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l3472_a9e5dc2c64_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l3472_a9e5dc2c64_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l3472_a9e5dc2c64_66
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l3470_fcc3c1e2c8_53
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l3471_cc85743ba9_60
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l3460_6f95e04e75_1.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("options")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell("count")
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = 1.0
                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_82,))
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_81, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_87)
                                            local_t2p_l3473_7292f3eb38_87 = value_87
                                            _roots.scopes[-1].append(local_t2p_l3473_7292f3eb38_87)
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l3473_7292f3eb38_87
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell("align")
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = "end"
                                            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = _Cell(value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_94)
                                        with _roots.heap.statement_context:
                                            value_96 = local_t2p_l3473_7292f3eb38_87
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _Cell("behavior")
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = local_t2p_l3469_9b2211ab75_34
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_100)
                                        value_102 = local_t2p_l3473_7292f3eb38_87
                                        value_103 = value_102
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _roots.keep(_Vector([value_86, value_104], 2))
                                    local_t2p_l3474_a584154a04_105 = _roots.bind(_Cell(value_105))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_107 = _roots.keep(local_t2p_l3474_a584154a04_105)
                                value_108 = value_107
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = value_110
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_112)
                        return value_112
                    finally:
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
                with _roots.heap.scope_context:
                    try:
                        value_113 = local_t2p_l3460_6f95e04e75_1.get()
                        local_t2p_l3475_2c9769854e_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l3475_2c9769854e_113)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l3475_2c9769854e_113
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = "scrollToOffset"
                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_116, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l3476_289290005a_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l3476_289290005a_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l3475_2c9769854e_113
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l3476_289290005a_120
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_123, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l3477_56ed6d0db1_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l3477_56ed6d0db1_126)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_128 = local_t2p_l3477_56ed6d0db1_126
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = local_t2p_l3475_2c9769854e_113
                    value_131 = _Cell(value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = local_t2p_l3476_289290005a_120
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_134 = _Cell("Math")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(True)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_134, value_135)
                                    _stmt_stack[-1].append(value_136)
                                    local_t2p_l3478_580a49d891_136 = value_136
                                    _roots.scopes[-1].append(local_t2p_l3478_580a49d891_136)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_138 = local_t2p_l3478_580a49d891_136
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = "max"
                                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_139, value_142)
                                    _stmt_stack[-1].append(value_143)
                                    local_t2p_l3479_a63f242e84_143 = value_143
                                    _roots.scopes[-1].append(local_t2p_l3479_a63f242e84_143)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l3478_580a49d891_136
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = local_t2p_l3479_a63f242e84_143
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_146, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    local_t2p_l3480_6338e68385_149 = value_149
                                    _roots.scopes[-1].append(local_t2p_l3480_6338e68385_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = local_t2p_l3480_6338e68385_149
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l3478_580a49d891_136
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = local_t2p_l3479_a63f242e84_143
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_157():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_158 = local_t2p_l3460_6f95e04e75_1.get()
                                                    local_t2p_l3481_3b3fd71662_158 = value_158
                                                    _roots.scopes[-1].append(local_t2p_l3481_3b3fd71662_158)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_160 = local_t2p_l3481_3b3fd71662_158
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = "getTotalSize"
                                                    value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_161, value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    local_t2p_l3482_dd2b0a5e65_165 = value_165
                                                    _roots.scopes[-1].append(local_t2p_l3482_dd2b0a5e65_165)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_167 = local_t2p_l3481_3b3fd71662_158
                                                    value_168 = _Cell(value_167)
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = local_t2p_l3482_dd2b0a5e65_165
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_168, value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    local_t2p_l3483_3c1bd7feed_171 = value_171
                                                    _roots.scopes[-1].append(local_t2p_l3483_3c1bd7feed_171)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_173 = local_t2p_l3483_3c1bd7feed_171
                                                value_174 = _Cell(value_173)
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = local_t2p_l3481_3b3fd71662_158
                                                value_176 = _Cell(value_175)
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = local_t2p_l3482_dd2b0a5e65_165
                                                value_178 = _Cell(value_177)
                                                _stmt_stack[-1].append(value_178)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_179 = _Vector([], 0)
                                                        local_t2p_l3484_e0dc724026_179 = _roots.bind(_Cell(value_179))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_181 = _roots.keep(local_t2p_l3484_e0dc724026_179)
                                                    value_182 = value_181
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_174, value_176, value_178, value_183)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = value_184
                                            return value_185
                                        value_186 = _roots.keep(value_157())
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        def value_188():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_189 = local_t2p_l3460_6f95e04e75_1.get()
                                                    local_t2p_l3485_8a50f1b1b8_189 = value_189
                                                    _roots.scopes[-1].append(local_t2p_l3485_8a50f1b1b8_189)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_191 = local_t2p_l3485_8a50f1b1b8_189
                                                    value_192 = _Cell(value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = "getSize"
                                                    value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_192, value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    local_t2p_l3486_cfc5e0bb64_196 = value_196
                                                    _roots.scopes[-1].append(local_t2p_l3486_cfc5e0bb64_196)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_198 = local_t2p_l3485_8a50f1b1b8_189
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = local_t2p_l3486_cfc5e0bb64_196
                                                    value_201 = _Cell(value_200)
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_199, value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    local_t2p_l3487_0ae059df84_202 = value_202
                                                    _roots.scopes[-1].append(local_t2p_l3487_0ae059df84_202)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_204 = local_t2p_l3487_0ae059df84_202
                                                value_205 = _Cell(value_204)
                                                _stmt_stack[-1].append(value_205)
                                                value_206 = local_t2p_l3485_8a50f1b1b8_189
                                                value_207 = _Cell(value_206)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = local_t2p_l3486_cfc5e0bb64_196
                                                value_209 = _Cell(value_208)
                                                _stmt_stack[-1].append(value_209)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_210 = _Vector([], 0)
                                                        local_t2p_l3488_9ce0153910_210 = _roots.bind(_Cell(value_210))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_212 = _roots.keep(local_t2p_l3488_9ce0153910_210)
                                                    value_213 = value_212
                                                value_214 = _Cell(value_213)
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_205, value_207, value_209, value_214)
                                                _stmt_stack[-1].append(value_215)
                                                value_216 = value_215
                                            return value_216
                                        value_217 = _roots.keep(value_188())
                                        value_218 = _Cell(value_217)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_187, value_218)
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = 0.0
                                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_221,))
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _roots.keep(_Vector([value_220, value_223], 2))
                                        local_t2p_l3489_24a0ce6706_224 = _roots.bind(_Cell(value_224))
                                    value_226 = _roots.keep(local_t2p_l3489_24a0ce6706_224)
                                    value_227 = value_226
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_152, value_154, value_156, value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = value_229
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_232 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_232)
                                    local_t2p_l3490_7f184011bf_232 = value_232
                                    _roots.scopes[-1].append(local_t2p_l3490_7f184011bf_232)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_234 = local_t2p_l3490_7f184011bf_232
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell("behavior")
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = local_t2p_l3469_9b2211ab75_34
                                    value_238 = _Cell(value_237)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_235, value_236, value_238)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_240 = local_t2p_l3490_7f184011bf_232
                                value_241 = value_240
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = _roots.keep(_Vector([value_231, value_242], 2))
                            local_t2p_l3491_9855b17314_243 = _roots.bind(_Cell(value_243))
                        value_245 = _roots.keep(local_t2p_l3491_9855b17314_243)
                        value_246 = value_245
                    value_247 = _Cell(value_246)
                    _stmt_stack[-1].append(value_247)
                    value_248 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_129, value_131, value_133, value_247)
                    _stmt_stack[-1].append(value_248)
                    value_249 = value_248
            try:
                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_250)
                return value_250
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6 = False
def fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6(state, local_t2p_l3889_38ccbe6bec_0, local_t2p_l3890_94597f3538_1, local_t2p_l3891_914c2b2885_2, local_t2p_l3892_bc6cbd8cb9_3, local_t2p_l3893_99b7d79967_4, local_t2p_l3894_183c09a86e_5, local_t2p_l3895_e0df159cc8_6, local_t2p_l3896_ec5103c7eb_7, local_t2p_l3897_bbf548d1f6_8, local_t2p_l3898_dcfdfad600_9, local_t2p_l3899_0f9c71178a_10, local_t2p_l3900_dcea64ea88_11, local_t2p_l3901_9c516daf3a_12, local_t2p_l3902_759ce84f36_13, local_t2p_l3903_70d35cc4c7_14):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6"
    global _linked_fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6, unit_30ef3e2726d9, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_construct_60_f1d7b198e6 = True
    with state._heap.frame(state, (local_t2p_l3889_38ccbe6bec_0, local_t2p_l3890_94597f3538_1, local_t2p_l3891_914c2b2885_2, local_t2p_l3892_bc6cbd8cb9_3, local_t2p_l3893_99b7d79967_4, local_t2p_l3894_183c09a86e_5, local_t2p_l3895_e0df159cc8_6, local_t2p_l3896_ec5103c7eb_7, local_t2p_l3897_bbf548d1f6_8, local_t2p_l3898_dcfdfad600_9, local_t2p_l3899_0f9c71178a_10, local_t2p_l3900_dcea64ea88_11, local_t2p_l3901_9c516daf3a_12, local_t2p_l3902_759ce84f36_13, local_t2p_l3903_70d35cc4c7_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3889_38ccbe6bec_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3890_94597f3538_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3891_914c2b2885_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3892_bc6cbd8cb9_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3893_99b7d79967_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3894_183c09a86e_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3895_e0df159cc8_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3896_ec5103c7eb_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3897_bbf548d1f6_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3898_dcfdfad600_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3899_0f9c71178a_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3900_dcea64ea88_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3901_9c516daf3a_12.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3902_759ce84f36_13.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(0.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l3903_70d35cc4c7_14.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353(state, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_46, value_48)
                _stmt_stack[-1].append(value_49)
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0 = False
def fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0(state, local_t2p_l4029_c1ef29d10a_0, local_t2p_l4030_06ea4d9bad_1, local_t2p_l4031_c2581fdbaf_2, local_t2p_l4032_d1822dac58_3, local_t2p_l4033_de467397e7_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0 = True
    with state._heap.frame(state, (local_t2p_l4029_c1ef29d10a_0, local_t2p_l4030_06ea4d9bad_1, local_t2p_l4031_c2581fdbaf_2, local_t2p_l4032_d1822dac58_3, local_t2p_l4033_de467397e7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4029_c1ef29d10a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4033_de467397e7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4030_06ea4d9bad_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4031_c2581fdbaf_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a(state, value_7, value_9, value_11, value_13)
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
