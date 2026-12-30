# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1 = False
def fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1, unit_2e5ff991553d, unit_5f1acd6a945c, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("EventsService")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("EventsService_6451")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256(state)
                    def clone():
                        return value_5()
                    return _Function(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256, invoke, clone, state._function_code(unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l14_1e0578a88a_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l14_1e0578a88a_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99 = False
def fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2, local_t2p_l94_457d2acd90_3, local_t2p_l95_83189293b8_4, local_t2p_l96_15cb31a92e_5, local_t2p_l97_710aa6b62f_6, local_t2p_l98_fb80d8a83a_7):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99, unit_b23a9ebe5ff3, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_905_072b0e8b99 = True
    with state._heap.frame(state, (local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2, local_t2p_l94_457d2acd90_3, local_t2p_l95_83189293b8_4, local_t2p_l96_15cb31a92e_5, local_t2p_l97_710aa6b62f_6, local_t2p_l98_fb80d8a83a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l91_73f9084c56_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l92_887e886a3b_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l93_bae8f70828_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l94_457d2acd90_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l98_fb80d8a83a_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l95_83189293b8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l96_15cb31a92e_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l98_fb80d8a83a_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815 = False
def fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, local_t2p_l111_90fcc95819_5, local_t2p_l112_d2555c70f0_6):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815, unit_c5fed1039dd5, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815 = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, local_t2p_l111_90fcc95819_5, local_t2p_l112_d2555c70f0_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l107_4e12ac27c8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l108_d9cd7b3475_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l112_d2555c70f0_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l109_9cb708f1bd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l110_ea352cdc7a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l112_d2555c70f0_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_fn_9044__413d8702fb(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46 = False
def fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_8_2f984efb46 = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("thisArg")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l117_eddef7ff3e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("hooks")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l118_0f6ac37989_11 = value_11
                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_13 = local_t2p_l114_c1b047f1d0_1.get()
                        local_t2p_l119_ee62bc8e3f_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l119_ee62bc8e3f_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "_resolve"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l120_83e9545801_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l119_ee62bc8e3f_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l120_83e9545801_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l121_e79894b9e9_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l121_e79894b9e9_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l119_ee62bc8e3f_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l120_83e9545801_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l115_7d3eede67d_2.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l116_1b5eaeac14_3.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l122_6062ad4e09_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l122_6062ad4e09_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l123_b768544202_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l117_eddef7ff3e_7
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l124_90f030d837_49 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_51 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l123_b768544202_46.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l124_90f030d837_49.value = value_56
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_52:
                                if value_52.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l125_dfc203f750_56 = _roots.bind(_Cell(value_52.value))
                                        with _roots.heap.statement_context:
                                            value_58 = None
                                            try:
                                                try:
                                                    def value_60():
                                                        with _roots.heap.statement_context:
                                                            value_61 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_63 = local_t2p_l123_b768544202_46.get()
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = _Cell(value_63)
                                                                        _stmt_stack[-1].append(value_64)
                                                                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_64)
                                                                except _Thrown as value_62:
                                                                    if value_62.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l126_a538c967b7_65 = _roots.bind(_Cell(value_62.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_62:
                                                                value_61 = value_62
                                                            if not isinstance(value_61, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_61):
                                                                        pass
                                                                except BaseException as value_62:
                                                                    value_61 = value_62
                                                            if value_61 is not None:
                                                                raise value_61
                                                    value_60()
                                                except _Thrown as value_59:
                                                    if value_59.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l127_ca7e0756c7_66 = _roots.bind(_Cell(value_59.value))
                                                    else:
                                                        raise
                                            except BaseException as value_59:
                                                value_58 = value_59
                                            if not isinstance(value_58, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_58):
                                                        pass
                                                except BaseException as value_59:
                                                    value_58 = value_59
                                            if value_58 is not None:
                                                raise value_58
                                        _stmt_stack.append([])
                                        try:
                                            value_68 = local_t2p_l125_dfc203f750_56.get()
                                            _stmt_stack[-1].append(value_68)
                                            raise _Thrown("_exception_e18b50ad06c684", value_68, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_52:
                            value_51 = value_52
                        if not isinstance(value_51, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_51):
                                    pass
                            except BaseException as value_52:
                                value_51 = value_52
                        if value_51 is not None:
                            raise value_51
                    value_69 = local_t2p_l124_90f030d837_49.get()
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_71)
            with _roots.heap.statement_context:
                value_73 = local_t2p_l118_0f6ac37989_11
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l128_3a025aedb1_74 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_76 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l123_b768544202_46.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l128_3a025aedb1_74.value = value_81
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l129_56603719a4_81 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_83 = None
                                            try:
                                                try:
                                                    def value_85():
                                                        with _roots.heap.statement_context:
                                                            value_86 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_88 = local_t2p_l123_b768544202_46.get()
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = _Cell(value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_89)
                                                                except _Thrown as value_87:
                                                                    if value_87.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l130_57da4bd172_90 = _roots.bind(_Cell(value_87.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_87:
                                                                value_86 = value_87
                                                            if not isinstance(value_86, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_86):
                                                                        pass
                                                                except BaseException as value_87:
                                                                    value_86 = value_87
                                                            if value_86 is not None:
                                                                raise value_86
                                                    value_85()
                                                except _Thrown as value_84:
                                                    if value_84.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l131_8161343142_91 = _roots.bind(_Cell(value_84.value))
                                                    else:
                                                        raise
                                            except BaseException as value_84:
                                                value_83 = value_84
                                            if not isinstance(value_83, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_83):
                                                        pass
                                                except BaseException as value_84:
                                                    value_83 = value_84
                                            if value_83 is not None:
                                                raise value_83
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l129_56603719a4_81.get()
                                            _stmt_stack[-1].append(value_93)
                                            raise _Thrown("_exception_e18b50ad06c684", value_93, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    pass
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
                    value_94 = local_t2p_l128_3a025aedb1_74.get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = value_94
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_96)
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l123_b768544202_46.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(2.0)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_102 = local_t2p_l118_0f6ac37989_11
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l132_5f21fb8a24_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_104)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l132_5f21fb8a24_104
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = "map"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_107, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l133_93c8fd8dd5_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_113 = local_t2p_l132_5f21fb8a24_104
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l133_93c8fd8dd5_111
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_114, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l134_a802cd0be7_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_117)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_119 = local_t2p_l134_a802cd0be7_117
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = local_t2p_l132_5f21fb8a24_104
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l133_93c8fd8dd5_111
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_125 = _Cell("")
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(1.0)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell("")
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(False)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(True)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l113_2af19f2002_0.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l115_7d3eede67d_2.get()
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l117_eddef7ff3e_7
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            def value_136(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_137 = capture0.get()
                                    value_138 = _Cell(value_137)
                                    value_139 = capture1.get()
                                    value_140 = _storage._copy_e18b50ad06c684(value_139, True)
                                    value_141 = _Cell(value_140)
                                    value_142 = capture2.get()
                                    value_143 = _Cell(value_142)
                                    return value_136(value_138, value_141, value_143)
                                return _Function(fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_904_42dd576815), (state, capture0, capture1, capture2,))
                            value_144 = _roots.keep(value_136(value_131, value_133, value_135))
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_125, value_126, value_127, value_128, value_129, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _roots.keep(_Vector([value_147], 1))
                            local_t2p_l135_096085a258_148 = _roots.bind(_Cell(value_148))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_150 = _roots.keep(local_t2p_l135_096085a258_148)
                        value_151 = value_150
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_120, value_122, value_124, value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = value_153
                raise _Return(value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_155)
                raise _Return(value_155)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73, unit_0dd3dce74113, unit_3d0c4d3b503e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73 = True
    with state._heap.frame(state, (local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l244_a1c0e986e2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l244_a1c0e986e2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:9513:9535:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_9, value_10)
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
                value_14 = local_t2p_l244_a1c0e986e2_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l243_ca8ea9adc4_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_async_94_cf856ef0e5), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_669542a64b = True
    with state._heap.frame(state, (local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l252_8ef0626be3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l252_8ef0626be3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:9513:9535:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l252_8ef0626be3_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, local_t2p_l740_230f100a43_3, local_t2p_l741_e8080ec6eb_4, local_t2p_l742_10aee942ea_5, local_t2p_l743_aba8945b7f_6, local_t2p_l744_2ee26dfba0_7):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f04bce8feb40, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_6694__7da9c95429 = True
    with state._heap.frame(state, (local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, local_t2p_l740_230f100a43_3, local_t2p_l741_e8080ec6eb_4, local_t2p_l742_10aee942ea_5, local_t2p_l743_aba8945b7f_6, local_t2p_l744_2ee26dfba0_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l742_10aee942ea_5.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "internal/update"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l745_f8b0d923a9_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l745_f8b0d923a9_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l745_f8b0d923a9_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l744_2ee26dfba0_7.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("global")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                        value_28 = not (value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_21 = value_30
                    else:
                        value_31 = local_t2p_l745_f8b0d923a9_16
                        value_21 = value_31
                    value_32 = _roots.keep(value_21)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = _Cell("hooks")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l746_59fb67cb5d_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l746_59fb67cb5d_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = _Cell("method")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(False)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l747_6887dac200_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l747_6887dac200_41)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_43 = local_t2p_l746_59fb67cb5d_37
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l741_e8080ec6eb_4.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("fiber")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("_hooks")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    local_t2p_l748_c69dc87999_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_53 = "internal/update"
                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                    local_t2p_l749_43b5bcfde9_54 = _roots.bind(_Cell(value_54))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_56 = local_t2p_l748_c69dc87999_51.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l749_43b5bcfde9_54.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_57, value_59)
                                        _stmt_stack[-1].append(value_60)
                                        local_t2p_l750_a99328a5cb_60 = value_60
                                        _roots.scopes[-1].append(local_t2p_l750_a99328a5cb_60)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_62 = local_t2p_l750_a99328a5cb_60
                                    value_63 = value_62.tag
                                    value_64 = value_63 == 0
                                    value_65 = value_64
                                    if not value_64:
                                        value_66 = local_t2p_l750_a99328a5cb_60
                                        value_67 = value_66.tag
                                        value_68 = value_67 == 1
                                        value_65 = value_68
                                    if value_65:
                                        def value_70():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_71 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell("DisposableList")
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell("DisposableList")
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_72, value_73, value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_77 = _Vector([], 0)
                                                            local_t2p_l751_0ff01b33b6_77 = _roots.bind(_Cell(value_77))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_79 = _roots.keep(local_t2p_l751_0ff01b33b6_77)
                                                        value_80 = value_79
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_76, value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    local_t2p_l752_f592c34038_82 = value_82
                                                    _roots.scopes[-1].append(local_t2p_l752_f592c34038_82)
                                                _stmt_stack.append([])
                                                try:
                                                    value_84 = local_t2p_l748_c69dc87999_51.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l749_43b5bcfde9_54.get()
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = local_t2p_l752_f592c34038_82
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _Cell(True)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_85, value_87, value_89, value_90)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_92 = local_t2p_l752_f592c34038_82
                                                value_93 = value_92
                                            return value_93
                                        value_94 = _roots.keep(value_70())
                                        value_69 = value_94
                                    else:
                                        value_95 = local_t2p_l750_a99328a5cb_60
                                        value_69 = value_95
                                    value_96 = _roots.keep(value_69)
                                value_97 = _roots.keep(value_96)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_98)
                        _stmt_stack.append([])
                        try:
                            value_100 = local_t2p_l747_6887dac200_41
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l744_2ee26dfba0_7.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell("prepend")
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                            if value_107:
                                value_109 = "unshift"
                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                _stmt_stack[-1].append(value_110)
                                value_108 = value_110
                            else:
                                value_111 = "push"
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                _stmt_stack[-1].append(value_112)
                                value_108 = value_112
                            value_113 = _Cell(value_108)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_115 = local_t2p_l741_e8080ec6eb_4.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell("fiber")
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    local_t2p_l753_373fe7cb50_118 = value_118
                                    _roots.scopes[-1].append(local_t2p_l753_373fe7cb50_118)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_120 = local_t2p_l753_373fe7cb50_118
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = "effect"
                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_121, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    local_t2p_l754_13cbea76dc_125 = value_125
                                    _roots.scopes[-1].append(local_t2p_l754_13cbea76dc_125)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l753_373fe7cb50_118
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = local_t2p_l754_13cbea76dc_125
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_128, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    local_t2p_l755_ee96717f92_131 = value_131
                                    _roots.scopes[-1].append(local_t2p_l755_ee96717f92_131)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_133 = local_t2p_l755_ee96717f92_131
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l753_373fe7cb50_118
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l754_13cbea76dc_125
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_139 = _Cell("")
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _Cell("")
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _Cell(False)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell(True)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = local_t2p_l737_ae3796d40f_0.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l743_aba8945b7f_6.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l746_59fb67cb5d_37
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l747_6887dac200_41
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        def value_152(capture0, capture1, capture2, capture3):
                                            def invoke(argument4, argument5, argument6, argument7):
                                                return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                            def clone():
                                                value_153 = capture0.get()
                                                value_154 = _Cell(value_153)
                                                value_155 = capture1.get()
                                                value_156 = _storage._copy_e18b50ad06c684(value_155, True)
                                                value_157 = _Cell(value_156)
                                                value_158 = capture2.get()
                                                value_159 = _Cell(value_158)
                                                value_160 = capture3.get()
                                                value_161 = _Cell(value_160)
                                                return value_152(value_154, value_157, value_159, value_161)
                                            return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_call_699_1a7e7e30de), (state, capture0, capture1, capture2, capture3,))
                                        value_162 = _roots.keep(value_152(value_145, value_147, value_149, value_151))
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_139, value_140, value_141, value_142, value_143, value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = "ctx.on(\"internal/update\")"
                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _roots.keep(_Vector([value_165, value_168], 2))
                                        local_t2p_l756_af3588b420_169 = _roots.bind(_Cell(value_169))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_171 = _roots.keep(local_t2p_l756_af3588b420_169)
                                    value_172 = value_171
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_134, value_136, value_138, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = value_174
                            _roots.operands[0].append(value_175)
                            return value_175
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_176)
                return value_176
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
