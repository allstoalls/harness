# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440, unit_218395ffc2aa, unit_276400ce220d, unit_360b8c955253, unit_5f1acd6a945c, unit_8072cb8ae5db, unit_e95ef6fe38c5, unit_f5cfba8240aa
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_b as unit_e95ef6fe38c5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defaultFormatters")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("defaultFormatters_1315")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a(state)
                    def clone():
                        return value_5()
                    return _Function(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a, invoke, clone, state._function_code(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_export_v_755cda552a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Logger")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("Logger_2532")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b(state)
                    def clone():
                        return value_14()
                    return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("c16")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("c16_5572")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf(state)
                    def clone():
                        return value_23()
                    return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_d8ce97b2cf), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("c256")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("c256_5679")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a(state)
                    def clone():
                        return value_32()
                    return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("LoggerService")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("LoggerService_6553")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8(state)
                    def clone():
                        return value_41()
                    return _Function(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8, invoke, clone, state._function_code(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45], 5))
                local_t2p_l32_adacdc6612_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l32_adacdc6612_46
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0, unit_442f0345e603, unit_4d89f1d7a209
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_a as unit_442f0345e603
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0 = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l42_cf6373f4d7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l42_cf6373f4d7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae = False
def fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae, unit_232313f05355, unit_276400ce220d, unit_3d0c4d3b503e, unit_4f482208d373, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cf188636877f, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("args")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l208_22c452a454_7 = value_7
                _roots.scopes[-1].append(local_t2p_l208_22c452a454_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("format")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l209_724b6680cc_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("oFormatter")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l210_0f00f135c2_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("maxLength")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l211_804722c2e7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l211_804722c2e7_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l208_22c452a454_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l207_f203ca8f52_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("args")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l212_c44a312e45_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l212_c44a312e45_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l212_c44a312e45_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "slice"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l213_82c75efeee_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l213_82c75efeee_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l212_c44a312e45_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l213_82c75efeee_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l214_0cab2ba1c0_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l214_0cab2ba1c0_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l212_c44a312e45_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l213_82c75efeee_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        try:
                            value_47 = _Vector([], 0)
                            local_t2p_l215_d22d0faa12_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l215_d22d0faa12_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_42, value_44, value_46, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l208_22c452a454_7
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = 0.0
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_59, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("Error")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100027____46ed254554(state, value_64, value_68)
                value_70 = value_69
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_72)
                if value_73:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l208_22c452a454_7
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                _stmt_stack[-1].append(value_76)
                                local_t2p_l216_8c17a7d239_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_76)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_78 = 0.0
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_78,))
                                local_t2p_l217_b4ca42f6f8_79 = value_79
                                _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_79)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l208_22c452a454_7
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = 0.0
                                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_84, value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell("stack")
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_89, value_90)
                                            _stmt_stack[-1].append(value_91)
                                            local_t2p_l218_d0778f7314_91 = value_91
                                            _roots.scopes[-1].append(local_t2p_l218_d0778f7314_91)
                                        value_93 = local_t2p_l218_d0778f7314_91
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_94)
                                        if value_95:
                                            value_97 = local_t2p_l218_d0778f7314_91
                                            value_96 = value_97
                                        else:
                                            value_98 = local_t2p_l208_22c452a454_7
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell(value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = 0.0
                                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_102,))
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = _Cell(value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_101, value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell("message")
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_106, value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_96 = value_108
                                        value_109 = _roots.keep(value_96)
                                    local_t2p_l219_02df5149c4_109 = value_109
                                    _roots.scopes[-1].append(local_t2p_l219_02df5149c4_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l216_8c17a7d239_76
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l217_b4ca42f6f8_79
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l219_02df5149c4_109
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(True)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetKeyMode_348988____b184915bef(state, value_112, value_114, value_116, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_119 = local_t2p_l219_02df5149c4_109
                                value_120 = value_119
                            value_121 = _roots.keep(value_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_122 = local_t2p_l208_22c452a454_7
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                                _stmt_stack[-1].append(value_124)
                                local_t2p_l220_e44eb8cb0e_124 = value_124
                                _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l220_e44eb8cb0e_124
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = "unshift"
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_127, value_130)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l221_d6c300ab65_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l221_d6c300ab65_131)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l220_e44eb8cb0e_124
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l221_d6c300ab65_131
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_134, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l222_6f0d581dde_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = local_t2p_l222_6f0d581dde_137
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = local_t2p_l220_e44eb8cb0e_124
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l221_d6c300ab65_131
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            with _roots.heap.scope_context:
                                try:
                                    value_145 = "%s"
                                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                                    value_147 = _Cell(value_146)
                                    value_148 = _Vector([value_147], 1)
                                    local_t2p_l223_5ab93ccfa9_148 = _roots.bind(_Cell(value_148))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_150 = _roots.keep(local_t2p_l223_5ab93ccfa9_148)
                                value_151 = value_150
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_140, value_142, value_144, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = local_t2p_l208_22c452a454_7
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = 0.0
                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_159,))
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_158, value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeof_132094____06a9a36444(state, value_163)
                        value_165 = value_164
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = "string"
                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_167, value_170)
                        value_172 = not (value_171)
                        value_173 = value_172
                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_175)
                        if value_176:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_177 = local_t2p_l208_22c452a454_7
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                        _stmt_stack[-1].append(value_179)
                                        local_t2p_l224_cf6aece5de_179 = value_179
                                        _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_179)
                                    with _roots.heap.statement_context:
                                        value_181 = local_t2p_l224_cf6aece5de_179
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = "unshift"
                                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_182, value_185)
                                        _stmt_stack[-1].append(value_186)
                                        local_t2p_l225_a8efe57cb0_186 = value_186
                                        _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_186)
                                    with _roots.heap.statement_context:
                                        value_188 = local_t2p_l224_cf6aece5de_179
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = local_t2p_l225_a8efe57cb0_186
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_189, value_191)
                                        _stmt_stack[-1].append(value_192)
                                        local_t2p_l226_6c9e9c148d_192 = value_192
                                        _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_192)
                                    value_194 = local_t2p_l226_6c9e9c148d_192
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = local_t2p_l224_cf6aece5de_179
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = local_t2p_l225_a8efe57cb0_186
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_200 = "%o"
                                            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                            value_202 = _Cell(value_201)
                                            value_203 = _Vector([value_202], 1)
                                            local_t2p_l227_2d4d13c241_203 = _roots.bind(_Cell(value_203))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_205 = _roots.keep(local_t2p_l227_2d4d13c241_203)
                                        value_206 = value_205
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_195, value_197, value_199, value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = value_208
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_210 = local_t2p_l209_724b6680cc_11.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l208_22c452a454_7
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        local_t2p_l228_6a7fb1bc94_214 = value_214
                        _roots.scopes[-1].append(local_t2p_l228_6a7fb1bc94_214)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_216 = local_t2p_l228_6a7fb1bc94_214
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = "shift"
                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_217, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l229_5aaa784563_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l229_5aaa784563_221)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_223 = local_t2p_l228_6a7fb1bc94_214
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l229_5aaa784563_221
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_224, value_226)
                        _stmt_stack[-1].append(value_227)
                        local_t2p_l230_8e22a7c75d_227 = value_227
                        _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_227)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_229 = local_t2p_l230_8e22a7c75d_227
                    value_230 = _Cell(value_229)
                    _stmt_stack[-1].append(value_230)
                    value_231 = local_t2p_l228_6a7fb1bc94_214
                    value_232 = _Cell(value_231)
                    _stmt_stack[-1].append(value_232)
                    value_233 = local_t2p_l229_5aaa784563_221
                    value_234 = _Cell(value_233)
                    _stmt_stack[-1].append(value_234)
                    with _roots.heap.scope_context:
                        try:
                            value_235 = _Vector([], 0)
                            local_t2p_l231_a364d5672e_235 = _roots.bind(_Cell(value_235))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_237 = _roots.keep(local_t2p_l231_a364d5672e_235)
                        value_238 = value_237
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_230, value_232, value_234, value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = value_240
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_211, value_242)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l209_724b6680cc_11.get()
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245)
                                    _stmt_stack[-1].append(value_246)
                                    local_t2p_l232_30d45adcf1_246 = value_246
                                    _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_246)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_248 = local_t2p_l232_30d45adcf1_246
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = "replace"
                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_249, value_252)
                                    _stmt_stack[-1].append(value_253)
                                    local_t2p_l233_e0ea624ee3_253 = value_253
                                    _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_253)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_255 = local_t2p_l232_30d45adcf1_246
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = local_t2p_l233_e0ea624ee3_253
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_256, value_258)
                                    _stmt_stack[-1].append(value_259)
                                    local_t2p_l234_99f8724dff_259 = value_259
                                    _roots.scopes[-1].append(local_t2p_l234_99f8724dff_259)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_261 = local_t2p_l234_99f8724dff_259
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = local_t2p_l232_30d45adcf1_246
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = local_t2p_l233_e0ea624ee3_253
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_267 = _Cell("/%([a-zA-Z%])/g")
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = unit_4f482208d373.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46652___13fc0da4bd(state, value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = _Cell(value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell("")
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = _Cell("")
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _Cell(False)
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _Cell(True)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = local_t2p_l204_5d2babe075_0.get()
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = local_t2p_l206_5d7f623191_2.get()
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = local_t2p_l207_f203ca8f52_3.get()
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = local_t2p_l208_22c452a454_7
                                        value_282 = _Cell(value_281)
                                        _stmt_stack[-1].append(value_282)
                                        def value_283(capture0, capture1, capture2, capture3):
                                            def invoke(argument4, argument5, argument6, argument7):
                                                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                            def clone():
                                                value_284 = capture0.get()
                                                value_285 = _Cell(value_284)
                                                value_286 = capture1.get()
                                                value_287 = _storage._copy_e18b50ad06c684(value_286, True)
                                                value_288 = _Cell(value_287)
                                                value_289 = capture2.get()
                                                value_290 = _storage._copy_e18b50ad06c684(value_289, True)
                                                value_291 = _Cell(value_290)
                                                value_292 = capture3.get()
                                                value_293 = _Cell(value_292)
                                                return value_283(value_285, value_288, value_291, value_293)
                                            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d), (state, capture0, capture1, capture2, capture3,))
                                        value_294 = _roots.keep(value_283(value_276, value_278, value_280, value_282))
                                        value_295 = _Cell(value_294)
                                        _stmt_stack[-1].append(value_295)
                                        value_296 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceCallable_69230____d56374b789(state, value_270, value_271, value_272, value_273, value_274, value_295)
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _Cell(value_296)
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = _roots.keep(_Vector([value_269, value_297], 2))
                                        local_t2p_l235_26c22d455c_298 = _roots.bind(_Cell(value_298))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_300 = _roots.keep(local_t2p_l235_26c22d455c_298)
                                    value_301 = value_300
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_262, value_264, value_266, value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = value_303
                            local_t2p_l236_fe30b3e5b5_304 = value_304
                            _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_304)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_306 = local_t2p_l209_724b6680cc_11.get()
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = local_t2p_l236_fe30b3e5b5_304
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_307, value_309)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_311 = local_t2p_l236_fe30b3e5b5_304
                        value_312 = value_311
                    value_313 = _roots.keep(value_312)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_314 = local_t2p_l210_0f00f135c2_15.get()
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_316 = local_t2p_l206_5d7f623191_2.get()
                                _stmt_stack[-1].append(value_316)
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell("formatters")
                                _stmt_stack[-1].append(value_318)
                                value_319 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_317, value_318)
                                _stmt_stack[-1].append(value_319)
                                local_t2p_l237_c486ecb3d7_319 = value_319
                                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_319)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_321 = local_t2p_l237_c486ecb3d7_319
                            value_322 = value_321.tag
                            value_323 = value_322 == 0
                            value_324 = value_323
                            if not value_323:
                                value_325 = local_t2p_l237_c486ecb3d7_319
                                value_326 = value_325.tag
                                value_327 = value_326 == 1
                                value_324 = value_327
                            if value_324:
                                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_329)
                                value_328 = value_329
                            else:
                                value_330 = local_t2p_l237_c486ecb3d7_319
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = _Cell("o")
                                _stmt_stack[-1].append(value_332)
                                value_333 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_331, value_332)
                                _stmt_stack[-1].append(value_333)
                                value_328 = value_333
                            value_334 = _roots.keep(value_328)
                        local_t2p_l238_82cc8a8f4f_334 = value_334
                        _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_336 = local_t2p_l238_82cc8a8f4f_334
                    value_337 = value_336.tag
                    value_338 = value_337 == 0
                    value_339 = value_338
                    if not value_338:
                        value_340 = local_t2p_l238_82cc8a8f4f_334
                        value_341 = value_340.tag
                        value_342 = value_341 == 1
                        value_339 = value_342
                    if value_339:
                        value_344 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9.get()
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("defaultFormatters")
                        _stmt_stack[-1].append(value_346)
                        value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_345, value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell("o")
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_348, value_349)
                        _stmt_stack[-1].append(value_350)
                        value_343 = value_350
                    else:
                        value_351 = local_t2p_l238_82cc8a8f4f_334
                        value_343 = value_351
                    value_352 = _roots.keep(value_343)
                value_353 = _Cell(value_352)
                _stmt_stack[-1].append(value_353)
                value_354 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_315, value_353)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_355 = local_t2p_l208_22c452a454_7
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfStart_282024____f03613b97c(state, value_358)
                        _stmt_stack[-1].append(value_359)
                        local_t2p_l239_4a1fc9c484_359 = _roots.bind(_Cell(value_359))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_361 = local_t2p_l239_4a1fc9c484_359.get()
                        _stmt_stack[-1].append(value_361)
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(0.0)
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_285338____ceb90fc20e(state, value_362, value_363)
                        local_t2p_l240_b2de68daa3_364 = value_364
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_366 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_368 = local_t2p_l240_b2de68daa3_364
                                            value_369 = value_368 >= 0.0
                                            value_370 = value_369
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_370:
                                            break
                                        try:
                                            def value_371():
                                                nonlocal local_t2p_l240_b2de68daa3_364
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_372 = local_t2p_l239_4a1fc9c484_359.get()
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = _Cell(value_372)
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = local_t2p_l240_b2de68daa3_364
                                                        value_375 = _Cell(value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfAt_286865____35fcbb7a4d(state, value_373, value_375)
                                                        _stmt_stack[-1].append(value_376)
                                                        local_t2p_l241_ea025e53d8_376 = _roots.bind(_Cell(value_376))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_378 = local_t2p_l241_ea025e53d8_376.get()
                                                                _stmt_stack[-1].append(value_378)
                                                                value_379 = _Cell(value_378)
                                                                _stmt_stack[-1].append(value_379)
                                                                value_380 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeof_132094____06a9a36444(state, value_379)
                                                                value_381 = value_380
                                                                value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                                                _stmt_stack[-1].append(value_382)
                                                                value_383 = _Cell(value_382)
                                                                _stmt_stack[-1].append(value_383)
                                                                value_384 = "object"
                                                                value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_384,))
                                                                _stmt_stack[-1].append(value_385)
                                                                value_386 = _Cell(value_385)
                                                                _stmt_stack[-1].append(value_386)
                                                                value_387 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_383, value_386)
                                                                value_388 = value_387
                                                                value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_388,))
                                                                _stmt_stack[-1].append(value_389)
                                                                local_t2p_l242_b6edf2537f_389 = value_389
                                                                _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_389)
                                                            value_391 = local_t2p_l242_b6edf2537f_389
                                                            value_392 = _Cell(value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_392)
                                                            if value_393:
                                                                value_395 = local_t2p_l241_ea025e53d8_376.get()
                                                                _stmt_stack[-1].append(value_395)
                                                                value_394 = value_395
                                                            else:
                                                                value_396 = local_t2p_l242_b6edf2537f_389
                                                                value_394 = value_396
                                                            value_397 = _roots.keep(value_394)
                                                        value_398 = _Cell(value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_398)
                                                        if value_399:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_400 = local_t2p_l210_0f00f135c2_15.get()
                                                                            _stmt_stack[-1].append(value_400)
                                                                            value_401 = _Cell(value_400)
                                                                            _stmt_stack[-1].append(value_401)
                                                                            value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                                                                            _stmt_stack[-1].append(value_402)
                                                                            value_403 = _Cell(value_402)
                                                                            _stmt_stack[-1].append(value_403)
                                                                            value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_404)
                                                                            value_405 = _Cell(value_404)
                                                                            _stmt_stack[-1].append(value_405)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_406 = local_t2p_l241_ea025e53d8_376.get()
                                                                                    value_407 = _Cell(value_406)
                                                                                    value_408 = local_t2p_l206_5d7f623191_2.get()
                                                                                    value_409 = _Cell(value_408)
                                                                                    value_410 = local_t2p_l207_f203ca8f52_3.get()
                                                                                    value_411 = _Cell(value_410)
                                                                                    value_412 = _Vector([value_407, value_409, value_411], 3)
                                                                                    local_t2p_l243_ca8ea9adc4_412 = _roots.bind(_Cell(value_412))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_414 = _roots.keep(local_t2p_l243_ca8ea9adc4_412)
                                                                                value_415 = value_414
                                                                            value_416 = _Cell(value_415)
                                                                            _stmt_stack[-1].append(value_416)
                                                                            value_417 = _Cell("oFormatter")
                                                                            _stmt_stack[-1].append(value_417)
                                                                            value_418 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_418)
                                                                            value_419 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCallSource_90195____fc89731b6c(state, value_403, value_405, value_416, value_417, value_418)
                                                                            _stmt_stack[-1].append(value_419)
                                                                            local_t2p_l244_a1c0e986e2_419 = value_419
                                                                            _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_419)
                                                                        try:
                                                                            value_421 = local_t2p_l244_a1c0e986e2_419
                                                                            local_t2p_l241_ea025e53d8_376.value = value_421
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_422 = local_t2p_l244_a1c0e986e2_419
                                                                        value_423 = value_422
                                                                    value_424 = _roots.keep(value_423)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_425 = local_t2p_l209_724b6680cc_11.get()
                                                                    _stmt_stack[-1].append(value_425)
                                                                    value_426 = _Cell(value_425)
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = _Cell("format")
                                                                    _stmt_stack[-1].append(value_427)
                                                                    value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_426, value_427)
                                                                    _stmt_stack[-1].append(value_428)
                                                                    local_t2p_l245_2dbae27358_428 = value_428
                                                                    _roots.scopes[-1].append(local_t2p_l245_2dbae27358_428)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_430 = local_t2p_l245_2dbae27358_428
                                                                        value_431 = _Cell(value_430)
                                                                        _stmt_stack[-1].append(value_431)
                                                                        value_432 = " "
                                                                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                                                                        _stmt_stack[-1].append(value_433)
                                                                        value_434 = _Cell(value_433)
                                                                        _stmt_stack[-1].append(value_434)
                                                                        value_435 = local_t2p_l241_ea025e53d8_376.get()
                                                                        _stmt_stack[-1].append(value_435)
                                                                        value_436 = _Cell(value_435)
                                                                        _stmt_stack[-1].append(value_436)
                                                                        value_437 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_434, value_436)
                                                                        _stmt_stack[-1].append(value_437)
                                                                        value_438 = _Cell(value_437)
                                                                        _stmt_stack[-1].append(value_438)
                                                                        value_439 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_431, value_438)
                                                                        _stmt_stack[-1].append(value_439)
                                                                        local_t2p_l246_0cb76d6b74_439 = value_439
                                                                        _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_439)
                                                                    with _roots.heap.statement_context:
                                                                        value_441 = local_t2p_l209_724b6680cc_11.get()
                                                                        _stmt_stack[-1].append(value_441)
                                                                        value_442 = _Cell(value_441)
                                                                        _stmt_stack[-1].append(value_442)
                                                                        value_443 = local_t2p_l246_0cb76d6b74_439
                                                                        value_444 = _Cell(value_443)
                                                                        _stmt_stack[-1].append(value_444)
                                                                        value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_442, value_444)
                                                                    value_446 = local_t2p_l246_0cb76d6b74_439
                                                                    value_447 = value_446
                                                                value_448 = _roots.keep(value_447)
                                                            value_449 = _roots.keep(value_448)
                                            value_371()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_450():
                                                nonlocal local_t2p_l240_b2de68daa3_364
                                                _stmt_stack.append([])
                                                try:
                                                    value_451 = local_t2p_l239_4a1fc9c484_359.get()
                                                    _stmt_stack[-1].append(value_451)
                                                    value_452 = _Cell(value_451)
                                                    _stmt_stack[-1].append(value_452)
                                                    value_453 = local_t2p_l240_b2de68daa3_364
                                                    value_454 = value_453 + 1.0
                                                    value_455 = _Cell(value_454)
                                                    _stmt_stack[-1].append(value_455)
                                                    value_456 = unit_232313f05355.fn_t2p_rt_core_ts_jsForOfNext_285338____ceb90fc20e(state, value_452, value_455)
                                                    local_t2p_l240_b2de68daa3_364 = value_456
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_450()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_367:
                                if value_367.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l247_8ba40fafca_456 = _roots.bind(_Cell(value_367.value))
                                        with _roots.heap.statement_context:
                                            value_458 = None
                                            try:
                                                try:
                                                    def value_460():
                                                        nonlocal local_t2p_l240_b2de68daa3_364
                                                        with _roots.heap.statement_context:
                                                            value_461 = local_t2p_l239_4a1fc9c484_359.get()
                                                            _stmt_stack[-1].append(value_461)
                                                            value_462 = _Cell(value_461)
                                                            _stmt_stack[-1].append(value_462)
                                                            value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_284486____9296c6d2f8(state, value_462)
                                                    value_460()
                                                except _Thrown as value_459:
                                                    if value_459.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l248_babe08786a_463 = _roots.bind(_Cell(value_459.value))
                                                    else:
                                                        raise
                                            except BaseException as value_459:
                                                value_458 = value_459
                                            if not isinstance(value_458, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_458):
                                                        pass
                                                except BaseException as value_459:
                                                    value_458 = value_459
                                            if value_458 is not None:
                                                raise value_458
                                        _stmt_stack.append([])
                                        try:
                                            value_465 = local_t2p_l247_8ba40fafca_456.get()
                                            _stmt_stack[-1].append(value_465)
                                            raise _Thrown("_exception_e18b50ad06c684", value_465, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_367:
                            value_366 = value_367
                        if not isinstance(value_366, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_366):
                                    _stmt_stack.append([])
                                    try:
                                        value_466 = local_t2p_l239_4a1fc9c484_359.get()
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = _Cell(value_466)
                                        _stmt_stack[-1].append(value_467)
                                        value_468 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_284486____9296c6d2f8(state, value_467)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_367:
                                value_366 = value_367
                        if value_366 is not None:
                            raise value_366
            _stmt_stack.append([])
            try:
                value_469 = local_t2p_l206_5d7f623191_2.get()
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructurable_390125___ea80b81516(state, value_470)
                _stmt_stack[-1].append(value_471)
                local_t2p_l249_fdaedc4341_471 = value_471
                _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_471)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_473 = local_t2p_l211_804722c2e7_19
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_475 = local_t2p_l249_fdaedc4341_471
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = _Cell("maxLength")
                        _stmt_stack[-1].append(value_477)
                        value_478 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_476, value_477)
                        _stmt_stack[-1].append(value_478)
                        local_t2p_l250_56655f14ae_478 = value_478
                        _roots.scopes[-1].append(local_t2p_l250_56655f14ae_478)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_480 = local_t2p_l250_56655f14ae_478
                    value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_481)
                    value_482 = _storage._equal_e18b50ad06c684(value_480, value_481)
                    if value_482:
                        value_484 = 10240.0
                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_484,))
                        _stmt_stack[-1].append(value_485)
                        value_483 = value_485
                    else:
                        value_486 = local_t2p_l250_56655f14ae_478
                        value_483 = value_486
                    value_487 = _roots.keep(value_483)
                value_488 = _Cell(value_487)
                _stmt_stack[-1].append(value_488)
                value_489 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_474, value_488)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_490 = local_t2p_l209_724b6680cc_11.get()
                                        _stmt_stack[-1].append(value_490)
                                        value_491 = _Cell(value_490)
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_491)
                                        _stmt_stack[-1].append(value_492)
                                        local_t2p_l251_ee109d0e5e_492 = value_492
                                        _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_492)
                                    with _roots.heap.statement_context:
                                        value_494 = local_t2p_l251_ee109d0e5e_492
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = "split"
                                        value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_496,))
                                        _stmt_stack[-1].append(value_497)
                                        value_498 = _Cell(value_497)
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_495, value_498)
                                        _stmt_stack[-1].append(value_499)
                                        local_t2p_l252_8ef0626be3_499 = value_499
                                        _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_499)
                                    with _roots.heap.statement_context:
                                        value_501 = local_t2p_l251_ee109d0e5e_492
                                        value_502 = _Cell(value_501)
                                        _stmt_stack[-1].append(value_502)
                                        value_503 = local_t2p_l252_8ef0626be3_499
                                        value_504 = _Cell(value_503)
                                        _stmt_stack[-1].append(value_504)
                                        value_505 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_502, value_504)
                                        _stmt_stack[-1].append(value_505)
                                        local_t2p_l253_976a7ba71d_505 = value_505
                                        _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_505)
                                    value_507 = local_t2p_l253_976a7ba71d_505
                                    value_508 = _Cell(value_507)
                                    _stmt_stack[-1].append(value_508)
                                    value_509 = local_t2p_l251_ee109d0e5e_492
                                    value_510 = _Cell(value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = local_t2p_l252_8ef0626be3_499
                                    value_512 = _Cell(value_511)
                                    _stmt_stack[-1].append(value_512)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_513 = _Cell("/\\r?\\n/g")
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = unit_4f482208d373.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46652___13fc0da4bd(state, value_513)
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = _Cell(value_514)
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = _roots.keep(_Vector([value_515], 1))
                                            local_t2p_l254_9eb1c5a67d_516 = _roots.bind(_Cell(value_516))
                                        value_518 = _roots.keep(local_t2p_l254_9eb1c5a67d_516)
                                        value_519 = value_518
                                    value_520 = _Cell(value_519)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_508, value_510, value_512, value_520)
                                    _stmt_stack[-1].append(value_521)
                                    value_522 = value_521
                                local_t2p_l255_f3b5395029_522 = value_522
                                _roots.scopes[-1].append(local_t2p_l255_f3b5395029_522)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_524 = local_t2p_l255_f3b5395029_522
                                value_525 = _Cell(value_524)
                                _stmt_stack[-1].append(value_525)
                                value_526 = "map"
                                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_526,))
                                _stmt_stack[-1].append(value_527)
                                value_528 = _Cell(value_527)
                                _stmt_stack[-1].append(value_528)
                                value_529 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_525, value_528)
                                _stmt_stack[-1].append(value_529)
                                local_t2p_l256_f6bd75e590_529 = value_529
                                _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_529)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_531 = local_t2p_l255_f3b5395029_522
                                value_532 = _Cell(value_531)
                                _stmt_stack[-1].append(value_532)
                                value_533 = local_t2p_l256_f6bd75e590_529
                                value_534 = _Cell(value_533)
                                _stmt_stack[-1].append(value_534)
                                value_535 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_532, value_534)
                                _stmt_stack[-1].append(value_535)
                                local_t2p_l257_5f50f1db47_535 = value_535
                                _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_535)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_537 = local_t2p_l257_5f50f1db47_535
                            value_538 = _Cell(value_537)
                            _stmt_stack[-1].append(value_538)
                            value_539 = local_t2p_l255_f3b5395029_522
                            value_540 = _Cell(value_539)
                            _stmt_stack[-1].append(value_540)
                            value_541 = local_t2p_l256_f6bd75e590_529
                            value_542 = _Cell(value_541)
                            _stmt_stack[-1].append(value_542)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_543 = _Cell("")
                                    _stmt_stack[-1].append(value_543)
                                    value_544 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = _Cell("")
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = _Cell(False)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _Cell(True)
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = local_t2p_l204_5d2babe075_0.get()
                                    _stmt_stack[-1].append(value_548)
                                    value_549 = _Cell(value_548)
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = local_t2p_l211_804722c2e7_19
                                    value_551 = _Cell(value_550)
                                    _stmt_stack[-1].append(value_551)
                                    def value_552(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_553 = capture0.get()
                                            value_554 = _Cell(value_553)
                                            value_555 = capture1.get()
                                            value_556 = _Cell(value_555)
                                            return value_552(value_554, value_556)
                                        return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813), (state, capture0, capture1,))
                                    value_557 = _roots.keep(value_552(value_549, value_551))
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceCallable_69230____d56374b789(state, value_543, value_544, value_545, value_546, value_547, value_558)
                                    _stmt_stack[-1].append(value_559)
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _roots.keep(_Vector([value_560], 1))
                                    local_t2p_l258_e93f55970c_561 = _roots.bind(_Cell(value_561))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_563 = _roots.keep(local_t2p_l258_e93f55970c_561)
                                value_564 = value_563
                            value_565 = _Cell(value_564)
                            _stmt_stack[-1].append(value_565)
                            value_566 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_538, value_540, value_542, value_565)
                            _stmt_stack[-1].append(value_566)
                            value_567 = value_566
                        local_t2p_l259_a965fa378c_567 = value_567
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_567)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_569 = local_t2p_l259_a965fa378c_567
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        value_571 = "join"
                        value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_571,))
                        _stmt_stack[-1].append(value_572)
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_570, value_573)
                        _stmt_stack[-1].append(value_574)
                        local_t2p_l260_14554628c3_574 = value_574
                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_574)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_576 = local_t2p_l259_a965fa378c_567
                        value_577 = _Cell(value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = local_t2p_l260_14554628c3_574
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_577, value_579)
                        _stmt_stack[-1].append(value_580)
                        local_t2p_l261_2cf8e99793_580 = value_580
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_580)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_582 = local_t2p_l261_2cf8e99793_580
                    value_583 = _Cell(value_582)
                    _stmt_stack[-1].append(value_583)
                    value_584 = local_t2p_l259_a965fa378c_567
                    value_585 = _Cell(value_584)
                    _stmt_stack[-1].append(value_585)
                    value_586 = local_t2p_l260_14554628c3_574
                    value_587 = _Cell(value_586)
                    _stmt_stack[-1].append(value_587)
                    with _roots.heap.scope_context:
                        try:
                            value_588 = "\n"
                            value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_588,))
                            value_590 = _Cell(value_589)
                            value_591 = _Vector([value_590], 1)
                            local_t2p_l262_1a84a42345_591 = _roots.bind(_Cell(value_591))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_593 = _roots.keep(local_t2p_l262_1a84a42345_591)
                        value_594 = value_593
                    value_595 = _Cell(value_594)
                    _stmt_stack[-1].append(value_595)
                    value_596 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_583, value_585, value_587, value_595)
                    _stmt_stack[-1].append(value_596)
                    value_597 = value_596
                raise _Return(value_597)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_598)
                raise _Return(value_598)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a = False
def fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a, unit_4d89f1d7a209, unit_ebcdcb486816
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a = True
    with state._heap.frame(state, (local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l348_5ae7dcd2e8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l349_5e2d6d5316_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l350_8dda48208b_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l350_8dda48208b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc = False
def fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, local_t2p_l479_05409d6a8c_3, local_t2p_l480_3616a0eccc_4, local_t2p_l481_b96326ab50_5):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc, unit_ac73ed8aef22, unit_c54183645c97
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc = True
    with state._heap.frame(state, (local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, local_t2p_l479_05409d6a8c_3, local_t2p_l480_3616a0eccc_4, local_t2p_l481_b96326ab50_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l476_ffeb3cef7b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l477_c38470c0d3_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l481_b96326ab50_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l478_ae37251f97_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l479_05409d6a8c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l480_3616a0eccc_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l481_b96326ab50_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsArgsFrom_101551____aadf07580a(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_fn_8506__c5dbe15be4(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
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
