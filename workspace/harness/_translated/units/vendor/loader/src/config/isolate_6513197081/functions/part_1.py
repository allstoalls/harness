# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b5361fcee = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0b5361fcee(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0b5361fcee"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b5361fcee, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b5361fcee:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0b5361fcee = True
    with state._heap.frame(state, (local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Object")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l104_7e36effbcb_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l104_7e36effbcb_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "keys"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l105_94afa48e74_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l104_7e36effbcb_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l105_94afa48e74_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l106_ce297db04e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l106_ce297db04e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l106_ce297db04e_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l104_7e36effbcb_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l105_94afa48e74_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l103_c6600a5705_1.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("store")
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _roots.keep(_Vector([value_30], 1))
                            local_t2p_l107_4e12ac27c8_31 = _roots.bind(_Cell(value_31))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l107_4e12ac27c8_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("length")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__743d52facc = False
def fn_vendor_loader_src_config_isolate_ts_t2p__743d52facc(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__743d52facc"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__743d52facc, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__743d52facc:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__743d52facc = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l112_d2555c70f0_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("store")
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l114_c1b047f1d0_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l114_c1b047f1d0_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "create"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l115_7d3eede67d_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l114_c1b047f1d0_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l115_7d3eede67d_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l116_1b5eaeac14_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l116_1b5eaeac14_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l114_c1b047f1d0_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l115_7d3eede67d_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l117_eddef7ff3e_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l117_eddef7ff3e_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_5, value_6, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b41267fd36 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b41267fd36(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b41267fd36"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b41267fd36, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b41267fd36:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b41267fd36 = True
    with state._heap.frame(state, (local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l197_205f8a75d2_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("ctx")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l198_da5bf2b888_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("Context")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("Context")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_11, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("intercept")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l199_7c77063e68_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l199_7c77063e68_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = _Cell("Object")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(True)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    local_t2p_l200_41909c15b8_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l200_41909c15b8_21)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l200_41909c15b8_21
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = "create"
                                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                                    _stmt_stack[-1].append(value_28)
                                    local_t2p_l201_6cec617665_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l201_6cec617665_28)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l200_41909c15b8_21
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l201_6cec617665_28
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l202_29620d5fd4_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = local_t2p_l202_29620d5fd4_34
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l200_41909c15b8_21
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l201_6cec617665_28
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_42 = local_t2p_l197_205f8a75d2_3.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell("ctx")
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell("Context")
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell("Context")
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_48, value_49, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell("intercept")
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_46, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _roots.keep(_Vector([value_57], 1))
                                        local_t2p_l203_4e0e49947a_58 = _roots.bind(_Cell(value_58))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_60 = _roots.keep(local_t2p_l203_4e0e49947a_58)
                                    value_61 = value_60
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = value_63
                            local_t2p_l204_5d2babe075_64 = value_64
                            _roots.scopes[-1].append(local_t2p_l204_5d2babe075_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_66 = local_t2p_l198_da5bf2b888_8
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l199_7c77063e68_17
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l204_5d2babe075_64
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(True)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_67, value_69, value_71, value_72)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = local_t2p_l204_5d2babe075_64
                        value_75 = value_74
                    value_76 = _roots.keep(value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_77 = local_t2p_l197_205f8a75d2_3.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("ctx")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l205_1523613f66_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l205_1523613f66_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("Context")
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("Context")
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_83, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("isolate")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l206_5d7f623191_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l206_5d7f623191_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = _Cell("Object")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l207_f203ca8f52_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l207_f203ca8f52_93
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "create"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l208_22c452a454_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l208_22c452a454_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l207_f203ca8f52_93
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l208_22c452a454_100
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_103, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l209_724b6680cc_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l209_724b6680cc_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = local_t2p_l209_724b6680cc_106
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l207_f203ca8f52_93
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l208_22c452a454_100
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_114 = local_t2p_l197_205f8a75d2_3.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell(value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell("ctx")
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell("Context")
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell("Context")
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_120, value_121, value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell("isolate")
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_118, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _roots.keep(_Vector([value_129], 1))
                                        local_t2p_l210_0f00f135c2_130 = _roots.bind(_Cell(value_130))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_132 = _roots.keep(local_t2p_l210_0f00f135c2_130)
                                    value_133 = value_132
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_109, value_111, value_113, value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = value_135
                            local_t2p_l211_804722c2e7_136 = value_136
                            _roots.scopes[-1].append(local_t2p_l211_804722c2e7_136)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_138 = local_t2p_l205_1523613f66_80
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l206_5d7f623191_89
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l211_804722c2e7_136
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(True)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_139, value_141, value_143, value_144)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_146 = local_t2p_l211_804722c2e7_136
                        value_147 = value_146
                    value_148 = _roots.keep(value_147)
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_149)
                return value_149
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea19ecd826 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ea19ecd826(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ea19ecd826"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea19ecd826, unit_071aeabe392c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea19ecd826:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_c as unit_071aeabe392c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea19ecd826 = True
    with state._heap.frame(state, (local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l247_8ba40fafca_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l244_a1c0e986e2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l245_2dbae27358_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l246_0cb76d6b74_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00, invoke, clone, state._function_code(unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3, unit_8bbb157562b1, unit_93487fe26816, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_5 as unit_93487fe26816
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3 = True
    with state._heap.frame(state, (local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l364_986e6144f4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l364_986e6144f4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("entry_2600")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("ctx")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("reflect")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("store")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l364_986e6144f4_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("symbol1_4166")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l364_986e6144f4_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l361_5f6d7b4964_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l362_879b73cb89_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l363_609a962c3d_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__8e83003eed(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture1.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture2.get()
                        value_44 = _Cell(value_43)
                        return value_37(value_40, value_42, value_44)
                    return _Function(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__8e83003eed, invoke, clone, state._function_code(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__8e83003eed), (state, capture0, capture1, capture2,))
                value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9787083d0f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9787083d0f(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2, local_t2p_l408_0278637f05_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9787083d0f"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9787083d0f, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9787083d0f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9787083d0f = True
    with state._heap.frame(state, (local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2, local_t2p_l408_0278637f05_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l408_0278637f05_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l408_0278637f05_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:4165:4197:arrayPattern")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_6, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l408_0278637f05_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593(state, local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2, local_t2p_l635_82f0ee5a18_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593, unit_85a185a4b744, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_a as unit_85a185a4b744
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593 = True
    with state._heap.frame(state, (local_t2p_l632_8be0073996_0, local_t2p_l633_e0a42c7c9f_1, local_t2p_l634_a026369f9e_2, local_t2p_l635_82f0ee5a18_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l635_82f0ee5a18_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:3025:3721:forIn")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l635_82f0ee5a18_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForInStart_311467____f42141f7ad(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_6, value_7, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l635_82f0ee5a18_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l632_8be0073996_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l633_e0a42c7c9f_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l634_a026369f9e_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__d463061146(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        return value_23(value_26, value_28, value_30)
                    return _Function(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__d463061146, invoke, clone, state._function_code(unit_85a185a4b744.fn_vendor_loader_src_config_isolate_ts_t2p__d463061146), (state, capture0, capture1, capture2,))
                value_31 = _roots.keep(value_23(value_18, value_20, value_22))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a936d1183 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9a936d1183(state, local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1, local_t2p_l638_6444e06f1d_2, local_t2p_l639_d53044111a_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9a936d1183"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a936d1183, unit_3d0c4d3b503e, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a936d1183:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9a936d1183 = True
    with state._heap.frame(state, (local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1, local_t2p_l638_6444e06f1d_2, local_t2p_l639_d53044111a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l639_d53044111a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l640_85f8367caa_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l640_85f8367caa_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l640_85f8367caa_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l639_d53044111a_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("newMap_2668")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_10, value_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l640_85f8367caa_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l637_47b830c661_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_18, value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l640_85f8367caa_7
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l639_d53044111a_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l636_6650c94c34_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l637_47b830c661_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l638_6444e06f1d_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        return value_36(value_39, value_41, value_43)
                    return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__aac9d1f593), (state, capture0, capture1, capture2,))
                value_44 = _roots.keep(value_36(value_31, value_33, value_35))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__4994bde44c = False
def fn_vendor_loader_src_config_isolate_ts_t2p__4994bde44c(state, local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2, local_t2p_l688_493fa9e565_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__4994bde44c"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4994bde44c, unit_93487fe26816, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4994bde44c:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_5 as unit_93487fe26816
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4994bde44c = True
    with state._heap.frame(state, (local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2, local_t2p_l688_493fa9e565_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l688_493fa9e565_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l688_493fa9e565_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l685_bed57af6b0_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l686_92366ffb5a_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l687_bc56bf406b_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__f8051f6320(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                                value_19 = _Cell(value_18)
                                value_20 = capture1.get()
                                value_21 = _Cell(value_20)
                                value_22 = capture2.get()
                                value_23 = _Cell(value_22)
                                return value_16(value_19, value_21, value_23)
                            return _Function(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__f8051f6320, invoke, clone, state._function_code(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__f8051f6320), (state, capture0, capture1, capture2,))
                        value_24 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l688_493fa9e565_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l685_bed57af6b0_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l686_92366ffb5a_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l687_bc56bf406b_2.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        def value_35(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__adddca6aba(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_36 = capture0.get()
                                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture2.get()
                                value_42 = _Cell(value_41)
                                return value_35(value_38, value_40, value_42)
                            return _Function(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__adddca6aba, invoke, clone, state._function_code(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__adddca6aba), (state, capture0, capture1, capture2,))
                        value_43 = _roots.keep(value_35(value_30, value_32, value_34))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_44)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348(state, local_t2p_l693_291882e2f9_0, local_t2p_l694_4663863b8a_1, local_t2p_l695_c036deef79_2, local_t2p_l696_cdc11a75b6_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348, unit_3d0c4d3b503e, unit_93487fe26816, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_5 as unit_93487fe26816
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__47f1536348 = True
    with state._heap.frame(state, (local_t2p_l693_291882e2f9_0, local_t2p_l694_4663863b8a_1, local_t2p_l695_c036deef79_2, local_t2p_l696_cdc11a75b6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l696_cdc11a75b6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l697_7c5a81d2ed_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l697_7c5a81d2ed_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l697_7c5a81d2ed_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "keys"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l698_842daee19c_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l698_842daee19c_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l697_7c5a81d2ed_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l698_842daee19c_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l699_7be156771c_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l699_7be156771c_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l699_7be156771c_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l697_7c5a81d2ed_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l698_842daee19c_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l696_cdc11a75b6_3.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("entry_2600")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("options")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("isolate")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l700_7aaa304b72_39 = value_39
                                    _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = local_t2p_l700_7aaa304b72_39
                                value_42 = value_41.tag
                                value_43 = value_42 == 0
                                value_44 = value_43
                                if not value_43:
                                    value_45 = local_t2p_l700_7aaa304b72_39
                                    value_46 = value_45.tag
                                    value_47 = value_46 == 1
                                    value_44 = value_47
                                if value_44:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l701_5f794eb7c4_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l701_5f794eb7c4_49)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_51 = local_t2p_l701_5f794eb7c4_49
                                        value_52 = value_51
                                    value_48 = value_52
                                else:
                                    value_53 = local_t2p_l700_7aaa304b72_39
                                    value_48 = value_53
                                value_54 = _roots.keep(value_48)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_55], 1))
                            local_t2p_l702_aeca9e656a_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l702_aeca9e656a_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l696_cdc11a75b6_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l693_291882e2f9_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l694_4663863b8a_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l695_c036deef79_2.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__0cade2029f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture2.get()
                        value_80 = _Cell(value_79)
                        return value_73(value_76, value_78, value_80)
                    return _Function(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__0cade2029f, invoke, clone, state._function_code(unit_93487fe26816.fn_vendor_loader_src_config_isolate_ts_t2p__0cade2029f), (state, capture0, capture1, capture2,))
                value_81 = _roots.keep(value_73(value_68, value_70, value_72))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_66, value_82)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d21c2cbc67 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d21c2cbc67(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4, local_t2p_l751_0ff01b33b6_5, local_t2p_l752_f592c34038_6, local_t2p_l753_373fe7cb50_7):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d21c2cbc67"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d21c2cbc67, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d21c2cbc67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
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
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d21c2cbc67 = True
    with state._heap.frame(state, (local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4, local_t2p_l751_0ff01b33b6_5, local_t2p_l752_f592c34038_6, local_t2p_l753_373fe7cb50_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = _Cell("Object")
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(True)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l754_13cbea76dc_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l754_13cbea76dc_11)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l754_13cbea76dc_11
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = "entries"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l755_ee96717f92_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l755_ee96717f92_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l754_13cbea76dc_11
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l755_ee96717f92_18
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l756_af3588b420_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l756_af3588b420_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l756_af3588b420_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l754_13cbea76dc_11
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l755_ee96717f92_18
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_32 = local_t2p_l752_f592c34038_6.get()
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = _Cell("isolate")
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                            _stmt_stack[-1].append(value_35)
                                            local_t2p_l757_7ae637eae5_35 = value_35
                                            _roots.scopes[-1].append(local_t2p_l757_7ae637eae5_35)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_37 = local_t2p_l757_7ae637eae5_35
                                        value_38 = value_37.tag
                                        value_39 = value_38 == 0
                                        value_40 = value_39
                                        if not value_39:
                                            value_41 = local_t2p_l757_7ae637eae5_35
                                            value_42 = value_41.tag
                                            value_43 = value_42 == 1
                                            value_40 = value_43
                                        if value_40:
                                            def value_45():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_46)
                                                        local_t2p_l758_dbb6fcd482_46 = value_46
                                                        _roots.scopes[-1].append(local_t2p_l758_dbb6fcd482_46)
                                                    value_48 = local_t2p_l758_dbb6fcd482_46
                                                    value_49 = value_48
                                                return value_49
                                            value_50 = _roots.keep(value_45())
                                            value_44 = value_50
                                        else:
                                            value_51 = local_t2p_l757_7ae637eae5_35
                                            value_44 = value_51
                                        value_52 = _roots.keep(value_44)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _roots.keep(_Vector([value_53], 1))
                                    local_t2p_l759_cb36c8a1f3_54 = _roots.bind(_Cell(value_54))
                                value_56 = _roots.keep(local_t2p_l759_cb36c8a1f3_54)
                                value_57 = value_56
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = value_59
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l760_affd952862_62 = _roots.bind(_Cell(value_62))
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l760_affd952862_62.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(0.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_65, value_66)
                        local_t2p_l761_f1fa3d661f_67 = value_67
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_71 = local_t2p_l761_f1fa3d661f_67
                                            value_72 = value_71 >= 0.0
                                            value_73 = value_72
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_73:
                                            break
                                        try:
                                            def value_74():
                                                nonlocal local_t2p_l761_f1fa3d661f_67
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l760_affd952862_62.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = local_t2p_l761_f1fa3d661f_67
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_76, value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        local_t2p_l762_958dc011ef_81 = _roots.bind(_Cell(value_81))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l763_8a8c0ae1d2_82 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_84 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_86 = local_t2p_l762_958dc011ef_81.get()
                                                                            _stmt_stack[-1].append(value_86)
                                                                            value_87 = _Cell(value_86)
                                                                            _stmt_stack[-1].append(value_87)
                                                                            value_88 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_88)
                                                                            value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_87, value_88)
                                                                            _stmt_stack[-1].append(value_89)
                                                                            value_90 = _Cell(value_89)
                                                                            _stmt_stack[-1].append(value_90)
                                                                            value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_90)
                                                                            local_t2p_l763_8a8c0ae1d2_82.value = value_91
                                                                    except _Thrown as value_85:
                                                                        if value_85.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l764_cc48d4c60a_91 = _roots.bind(_Cell(value_85.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_93 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_95():
                                                                                                nonlocal local_t2p_l761_f1fa3d661f_67
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_96 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_98 = local_t2p_l762_958dc011ef_81.get()
                                                                                                                _stmt_stack[-1].append(value_98)
                                                                                                                value_99 = _Cell(value_98)
                                                                                                                _stmt_stack[-1].append(value_99)
                                                                                                                value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_99)
                                                                                                        except _Thrown as value_97:
                                                                                                            if value_97.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l765_375e29e749_100 = _roots.bind(_Cell(value_97.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_97:
                                                                                                        value_96 = value_97
                                                                                                    if not isinstance(value_96, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_96):
                                                                                                                pass
                                                                                                        except BaseException as value_97:
                                                                                                            value_96 = value_97
                                                                                                    if value_96 is not None:
                                                                                                        raise value_96
                                                                                            value_95()
                                                                                        except _Thrown as value_94:
                                                                                            if value_94.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l766_b9767ceb6a_101 = _roots.bind(_Cell(value_94.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_94:
                                                                                        value_93 = value_94
                                                                                    if not isinstance(value_93, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_93):
                                                                                                pass
                                                                                        except BaseException as value_94:
                                                                                            value_93 = value_94
                                                                                    if value_93 is not None:
                                                                                        raise value_93
                                                                                with _roots.heap.statement_context:
                                                                                    value_103 = local_t2p_l764_cc48d4c60a_91.get()
                                                                                    _stmt_stack[-1].append(value_103)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_103, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_85:
                                                                    value_84 = value_85
                                                                if not isinstance(value_84, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_84):
                                                                            pass
                                                                    except BaseException as value_85:
                                                                        value_84 = value_85
                                                                if value_84 is not None:
                                                                    raise value_84
                                                            value_104 = local_t2p_l763_8a8c0ae1d2_82.get()
                                                            value_105 = _roots.keep(value_104)
                                                        local_t2p_l767_4e0b331f2b_105 = value_105
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l768_78a200b398_106 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_108 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_110 = local_t2p_l762_958dc011ef_81.get()
                                                                            _stmt_stack[-1].append(value_110)
                                                                            value_111 = _Cell(value_110)
                                                                            _stmt_stack[-1].append(value_111)
                                                                            value_112 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_112)
                                                                            value_113 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_111, value_112)
                                                                            _stmt_stack[-1].append(value_113)
                                                                            local_t2p_l768_78a200b398_106.value = value_113
                                                                    except _Thrown as value_109:
                                                                        if value_109.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l769_9461ad846f_113 = _roots.bind(_Cell(value_109.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_115 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_117():
                                                                                                nonlocal local_t2p_l761_f1fa3d661f_67, local_t2p_l767_4e0b331f2b_105
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_118 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_120 = local_t2p_l762_958dc011ef_81.get()
                                                                                                                _stmt_stack[-1].append(value_120)
                                                                                                                value_121 = _Cell(value_120)
                                                                                                                _stmt_stack[-1].append(value_121)
                                                                                                                value_122 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_121)
                                                                                                        except _Thrown as value_119:
                                                                                                            if value_119.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l770_844ab64cac_122 = _roots.bind(_Cell(value_119.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_119:
                                                                                                        value_118 = value_119
                                                                                                    if not isinstance(value_118, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_118):
                                                                                                                pass
                                                                                                        except BaseException as value_119:
                                                                                                            value_118 = value_119
                                                                                                    if value_118 is not None:
                                                                                                        raise value_118
                                                                                            value_117()
                                                                                        except _Thrown as value_116:
                                                                                            if value_116.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l771_ef86241590_123 = _roots.bind(_Cell(value_116.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_116:
                                                                                        value_115 = value_116
                                                                                    if not isinstance(value_115, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_115):
                                                                                                pass
                                                                                        except BaseException as value_116:
                                                                                            value_115 = value_116
                                                                                    if value_115 is not None:
                                                                                        raise value_115
                                                                                with _roots.heap.statement_context:
                                                                                    value_125 = local_t2p_l769_9461ad846f_113.get()
                                                                                    _stmt_stack[-1].append(value_125)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_125, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_109:
                                                                    value_108 = value_109
                                                                if not isinstance(value_108, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_108):
                                                                            pass
                                                                    except BaseException as value_109:
                                                                        value_108 = value_109
                                                                if value_108 is not None:
                                                                    raise value_108
                                                            value_126 = local_t2p_l768_78a200b398_106.get()
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = value_126
                                                        local_t2p_l772_01e028b4d2_127 = value_127
                                                        _roots.scopes[-1].append(local_t2p_l772_01e028b4d2_127)
                                                    with _roots.heap.statement_context:
                                                        value_129 = local_t2p_l762_958dc011ef_81.get()
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_130, value_131)
                                                    with _roots.heap.statement_context:
                                                        value_133 = _Cell("realm")
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _Cell(False)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_133, value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        local_t2p_l773_25a2d54c13_135 = value_135
                                                        _roots.scopes[-1].append(local_t2p_l773_25a2d54c13_135)
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l772_01e028b4d2_127
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = True
                                                        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_139,))
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_138, value_141)
                                                        value_143 = value_142
                                                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_145)
                                                        if value_146:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_147 = local_t2p_l753_373fe7cb50_7.get()
                                                                local_t2p_l774_f1bfee5ad1_147 = value_147
                                                                _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_147)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_149 = local_t2p_l774_f1bfee5ad1_147
                                                            value_150 = _Cell(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                                                            if value_151:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_153 = local_t2p_l751_0ff01b33b6_5.get()
                                                                        _stmt_stack[-1].append(value_153)
                                                                        value_154 = _Cell(value_153)
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = _Cell("options")
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_154, value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        value_157 = _Cell(value_156)
                                                                        _stmt_stack[-1].append(value_157)
                                                                        value_158 = _Cell("isolate")
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_157, value_158)
                                                                        _stmt_stack[-1].append(value_159)
                                                                        local_t2p_l775_706758f197_159 = value_159
                                                                        _roots.scopes[-1].append(local_t2p_l775_706758f197_159)
                                                                    value_161 = local_t2p_l775_706758f197_159
                                                                    value_162 = value_161.tag
                                                                    value_163 = value_162 == 0
                                                                    value_164 = value_163
                                                                    if not value_163:
                                                                        value_165 = local_t2p_l775_706758f197_159
                                                                        value_166 = value_165.tag
                                                                        value_167 = value_166 == 1
                                                                        value_164 = value_167
                                                                    if value_164:
                                                                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_168 = value_169
                                                                    else:
                                                                        value_170 = local_t2p_l775_706758f197_159
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = local_t2p_l767_4e0b331f2b_105
                                                                        value_173 = value_172
                                                                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                                                                        _stmt_stack[-1].append(value_174)
                                                                        value_175 = _Cell(value_174)
                                                                        _stmt_stack[-1].append(value_175)
                                                                        value_176 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_171, value_175)
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_168 = value_176
                                                                    value_177 = _roots.keep(value_168)
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = local_t2p_l772_01e028b4d2_127
                                                                value_180 = _Cell(value_179)
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_178, value_180)
                                                                value_182 = value_181
                                                                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
                                                                _stmt_stack[-1].append(value_183)
                                                                value_152 = value_183
                                                            else:
                                                                value_184 = local_t2p_l774_f1bfee5ad1_147
                                                                value_152 = value_184
                                                            value_185 = _roots.keep(value_152)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_186)
                                                        if value_187:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_188 = local_t2p_l773_25a2d54c13_135
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = local_t2p_l747_6887dac200_1.get()
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _Cell(value_190)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = _Cell(value_192)
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = local_t2p_l772_01e028b4d2_127
                                                        value_195 = _Cell(value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_193, value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = _Cell(value_196)
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_189, value_197)
                                                    with _roots.heap.statement_context:
                                                        value_199 = local_t2p_l773_25a2d54c13_135
                                                        value_200 = _Cell(value_199)
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell(value_201)
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_202)
                                                        value_204 = not (value_203)
                                                        value_205 = value_204
                                                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_205,))
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_207)
                                                        if value_208:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_209 = local_t2p_l746_59fb67cb5d_0.get()
                                                                        _stmt_stack[-1].append(value_209)
                                                                        value_210 = _Cell(value_209)
                                                                        _stmt_stack[-1].append(value_210)
                                                                        value_211 = _Cell("loader")
                                                                        _stmt_stack[-1].append(value_211)
                                                                        value_212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_210, value_211)
                                                                        _stmt_stack[-1].append(value_212)
                                                                        local_t2p_l776_8a3d472d54_212 = value_212
                                                                        _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_212)
                                                                    with _roots.heap.statement_context:
                                                                        value_214 = local_t2p_l776_8a3d472d54_212
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = "entries"
                                                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                                                        _stmt_stack[-1].append(value_217)
                                                                        value_218 = _Cell(value_217)
                                                                        _stmt_stack[-1].append(value_218)
                                                                        value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_215, value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        local_t2p_l777_73013fae5a_219 = value_219
                                                                        _roots.scopes[-1].append(local_t2p_l777_73013fae5a_219)
                                                                    with _roots.heap.statement_context:
                                                                        value_221 = local_t2p_l776_8a3d472d54_212
                                                                        value_222 = _Cell(value_221)
                                                                        _stmt_stack[-1].append(value_222)
                                                                        value_223 = local_t2p_l777_73013fae5a_219
                                                                        value_224 = _Cell(value_223)
                                                                        _stmt_stack[-1].append(value_224)
                                                                        value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_222, value_224)
                                                                        _stmt_stack[-1].append(value_225)
                                                                        local_t2p_l778_53aa33fb10_225 = value_225
                                                                        _roots.scopes[-1].append(local_t2p_l778_53aa33fb10_225)
                                                                    value_227 = local_t2p_l778_53aa33fb10_225
                                                                    value_228 = _Cell(value_227)
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = local_t2p_l776_8a3d472d54_212
                                                                    value_230 = _Cell(value_229)
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = local_t2p_l777_73013fae5a_219
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_233 = _Vector([], 0)
                                                                            local_t2p_l779_c8c1da2317_233 = _roots.bind(_Cell(value_233))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_235 = _roots.keep(local_t2p_l779_c8c1da2317_233)
                                                                        value_236 = value_235
                                                                    value_237 = _Cell(value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    value_238 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_228, value_230, value_232, value_237)
                                                                    _stmt_stack[-1].append(value_238)
                                                                    value_239 = value_238
                                                                value_240 = _Cell(value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_240)
                                                                _stmt_stack[-1].append(value_241)
                                                                local_t2p_l780_fbfd6948bc_241 = _roots.bind(_Cell(value_241))
                                                            with _roots.heap.statement_context:
                                                                value_243 = local_t2p_l780_fbfd6948bc_241.get()
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell(value_243)
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_244, value_245)
                                                                local_t2p_l781_c47e86511d_246 = value_246
                                                            with _roots.heap.statement_context:
                                                                value_248 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_250 = local_t2p_l781_c47e86511d_246
                                                                                    value_251 = value_250 >= 0.0
                                                                                    value_252 = value_251
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_252:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_253 = local_t2p_l780_fbfd6948bc_241.get()
                                                                                            _stmt_stack[-1].append(value_253)
                                                                                            value_254 = _Cell(value_253)
                                                                                            _stmt_stack[-1].append(value_254)
                                                                                            value_255 = local_t2p_l781_c47e86511d_246
                                                                                            value_256 = _Cell(value_255)
                                                                                            _stmt_stack[-1].append(value_256)
                                                                                            value_257 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_254, value_256)
                                                                                            _stmt_stack[-1].append(value_257)
                                                                                            local_t2p_l782_9fb05ece17_257 = _roots.bind(_Cell(value_257))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_259():
                                                                                                nonlocal local_t2p_l761_f1fa3d661f_67, local_t2p_l767_4e0b331f2b_105, local_t2p_l781_c47e86511d_246
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_260 = local_t2p_l782_9fb05ece17_257.get()
                                                                                                        _stmt_stack[-1].append(value_260)
                                                                                                        value_261 = _Cell(value_260)
                                                                                                        _stmt_stack[-1].append(value_261)
                                                                                                        value_262 = _Cell("options")
                                                                                                        _stmt_stack[-1].append(value_262)
                                                                                                        value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                                                                                        _stmt_stack[-1].append(value_263)
                                                                                                        value_264 = _Cell(value_263)
                                                                                                        _stmt_stack[-1].append(value_264)
                                                                                                        value_265 = _Cell("isolate")
                                                                                                        _stmt_stack[-1].append(value_265)
                                                                                                        value_266 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_264, value_265)
                                                                                                        _stmt_stack[-1].append(value_266)
                                                                                                        local_t2p_l783_2669cbf378_266 = value_266
                                                                                                        _roots.scopes[-1].append(local_t2p_l783_2669cbf378_266)
                                                                                                    value_268 = local_t2p_l783_2669cbf378_266
                                                                                                    value_269 = value_268.tag
                                                                                                    value_270 = value_269 == 0
                                                                                                    value_271 = value_270
                                                                                                    if not value_270:
                                                                                                        value_272 = local_t2p_l783_2669cbf378_266
                                                                                                        value_273 = value_272.tag
                                                                                                        value_274 = value_273 == 1
                                                                                                        value_271 = value_274
                                                                                                    if value_271:
                                                                                                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_276)
                                                                                                        value_275 = value_276
                                                                                                    else:
                                                                                                        value_277 = local_t2p_l783_2669cbf378_266
                                                                                                        value_278 = _Cell(value_277)
                                                                                                        _stmt_stack[-1].append(value_278)
                                                                                                        value_279 = local_t2p_l767_4e0b331f2b_105
                                                                                                        value_280 = value_279
                                                                                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                                                                                        _stmt_stack[-1].append(value_281)
                                                                                                        value_282 = _Cell(value_281)
                                                                                                        _stmt_stack[-1].append(value_282)
                                                                                                        value_283 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_278, value_282)
                                                                                                        _stmt_stack[-1].append(value_283)
                                                                                                        value_275 = value_283
                                                                                                    value_284 = _roots.keep(value_275)
                                                                                                return value_284
                                                                                            value_285 = _roots.keep(value_259())
                                                                                            value_286 = _Cell(value_285)
                                                                                            _stmt_stack[-1].append(value_286)
                                                                                            value_287 = local_t2p_l773_25a2d54c13_135
                                                                                            value_288 = _Cell(value_287)
                                                                                            _stmt_stack[-1].append(value_288)
                                                                                            value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                                                                                            _stmt_stack[-1].append(value_289)
                                                                                            value_290 = _Cell(value_289)
                                                                                            _stmt_stack[-1].append(value_290)
                                                                                            value_291 = _Cell("label")
                                                                                            _stmt_stack[-1].append(value_291)
                                                                                            value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_290, value_291)
                                                                                            _stmt_stack[-1].append(value_292)
                                                                                            value_293 = _Cell(value_292)
                                                                                            _stmt_stack[-1].append(value_293)
                                                                                            value_294 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_286, value_293)
                                                                                            value_295 = value_294
                                                                                            value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
                                                                                            _stmt_stack[-1].append(value_296)
                                                                                            value_297 = _Cell(value_296)
                                                                                            _stmt_stack[-1].append(value_297)
                                                                                            value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_297)
                                                                                            if value_298:
                                                                                                def value_299():
                                                                                                    nonlocal local_t2p_l761_f1fa3d661f_67, local_t2p_l767_4e0b331f2b_105, local_t2p_l781_c47e86511d_246
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_300)
                                                                                                        raise _Return(value_300)
                                                                                                value_299()
                                                                                            else:
                                                                                                pass
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_301 = local_t2p_l780_fbfd6948bc_241.get()
                                                                                        _stmt_stack[-1].append(value_301)
                                                                                        value_302 = _Cell(value_301)
                                                                                        _stmt_stack[-1].append(value_302)
                                                                                        value_303 = local_t2p_l781_c47e86511d_246
                                                                                        value_304 = value_303 + 1.0
                                                                                        value_305 = _Cell(value_304)
                                                                                        _stmt_stack[-1].append(value_305)
                                                                                        value_306 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_302, value_305)
                                                                                        local_t2p_l781_c47e86511d_246 = value_306
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_249:
                                                                        if value_249.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l784_c1f4f6aa18_306 = _roots.bind(_Cell(value_249.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_308 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_310():
                                                                                                nonlocal local_t2p_l761_f1fa3d661f_67, local_t2p_l767_4e0b331f2b_105, local_t2p_l781_c47e86511d_246
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_311 = local_t2p_l780_fbfd6948bc_241.get()
                                                                                                    _stmt_stack[-1].append(value_311)
                                                                                                    value_312 = _Cell(value_311)
                                                                                                    _stmt_stack[-1].append(value_312)
                                                                                                    value_313 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_312)
                                                                                            value_310()
                                                                                        except _Thrown as value_309:
                                                                                            if value_309.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l785_e1d90031cb_313 = _roots.bind(_Cell(value_309.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_309:
                                                                                        value_308 = value_309
                                                                                    if not isinstance(value_308, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_308):
                                                                                                pass
                                                                                        except BaseException as value_309:
                                                                                            value_308 = value_309
                                                                                    if value_308 is not None:
                                                                                        raise value_308
                                                                                with _roots.heap.statement_context:
                                                                                    value_315 = local_t2p_l784_c1f4f6aa18_306.get()
                                                                                    _stmt_stack[-1].append(value_315)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_315, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_249:
                                                                    value_248 = value_249
                                                                if not isinstance(value_248, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_248):
                                                                            with _roots.heap.statement_context:
                                                                                value_316 = local_t2p_l780_fbfd6948bc_241.get()
                                                                                _stmt_stack[-1].append(value_316)
                                                                                value_317 = _Cell(value_316)
                                                                                _stmt_stack[-1].append(value_317)
                                                                                value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_317)
                                                                    except BaseException as value_249:
                                                                        value_248 = value_249
                                                                if value_248 is not None:
                                                                    raise value_248
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_319 = local_t2p_l773_25a2d54c13_135
                                                                value_320 = _Cell(value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                local_t2p_l786_6ad99cade3_321 = value_321
                                                                _roots.scopes[-1].append(local_t2p_l786_6ad99cade3_321)
                                                            with _roots.heap.statement_context:
                                                                value_323 = local_t2p_l786_6ad99cade3_321
                                                                value_324 = _Cell(value_323)
                                                                _stmt_stack[-1].append(value_324)
                                                                value_325 = "delete"
                                                                value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                                                                _stmt_stack[-1].append(value_326)
                                                                value_327 = _Cell(value_326)
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_324, value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                local_t2p_l787_046bc2e8f1_328 = value_328
                                                                _roots.scopes[-1].append(local_t2p_l787_046bc2e8f1_328)
                                                            with _roots.heap.statement_context:
                                                                value_330 = local_t2p_l786_6ad99cade3_321
                                                                value_331 = _Cell(value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = local_t2p_l787_046bc2e8f1_328
                                                                value_333 = _Cell(value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_331, value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                local_t2p_l788_cc7389185a_334 = value_334
                                                                _roots.scopes[-1].append(local_t2p_l788_cc7389185a_334)
                                                            value_336 = local_t2p_l788_cc7389185a_334
                                                            value_337 = _Cell(value_336)
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = local_t2p_l786_6ad99cade3_321
                                                            value_339 = _Cell(value_338)
                                                            _stmt_stack[-1].append(value_339)
                                                            value_340 = local_t2p_l787_046bc2e8f1_328
                                                            value_341 = _Cell(value_340)
                                                            _stmt_stack[-1].append(value_341)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_342 = local_t2p_l767_4e0b331f2b_105
                                                                    value_343 = value_342
                                                                    value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                                                                    value_345 = _Cell(value_344)
                                                                    value_346 = _Vector([value_345], 1)
                                                                    local_t2p_l789_b9b5eeef75_346 = _roots.bind(_Cell(value_346))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_348 = _roots.keep(local_t2p_l789_b9b5eeef75_346)
                                                                value_349 = value_348
                                                            value_350 = _Cell(value_349)
                                                            _stmt_stack[-1].append(value_350)
                                                            value_351 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_337, value_339, value_341, value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = value_351
                                                    with _roots.heap.statement_context:
                                                        value_353 = local_t2p_l773_25a2d54c13_135
                                                        value_354 = _Cell(value_353)
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_354)
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = _Cell(value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = _Cell("size")
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_356, value_357)
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = _Cell(value_358)
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_359)
                                                        value_361 = not (value_360)
                                                        value_362 = value_361
                                                        value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_362,))
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_364)
                                                        if value_365:
                                                            with _roots.heap.statement_context:
                                                                value_366 = local_t2p_l747_6887dac200_1.get()
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = _Cell(value_366)
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = _Cell(value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                value_370 = local_t2p_l773_25a2d54c13_135
                                                                value_371 = _Cell(value_370)
                                                                _stmt_stack[-1].append(value_371)
                                                                value_372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_371)
                                                                _stmt_stack[-1].append(value_372)
                                                                value_373 = _Cell(value_372)
                                                                _stmt_stack[-1].append(value_373)
                                                                value_374 = _Cell("label")
                                                                _stmt_stack[-1].append(value_374)
                                                                value_375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_373, value_374)
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = _Cell(value_375)
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = _Cell(True)
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDeleteKeyMode_350814____3123093f2e(state, value_369, value_376, value_377)
                                                                value_379 = value_378
                                                                value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_379,))
                                                                _stmt_stack[-1].append(value_380)
                                                        else:
                                                            pass
                                            value_74()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_381():
                                                nonlocal local_t2p_l761_f1fa3d661f_67
                                                _stmt_stack.append([])
                                                try:
                                                    value_382 = local_t2p_l760_affd952862_62.get()
                                                    _stmt_stack[-1].append(value_382)
                                                    value_383 = _Cell(value_382)
                                                    _stmt_stack[-1].append(value_383)
                                                    value_384 = local_t2p_l761_f1fa3d661f_67
                                                    value_385 = value_384 + 1.0
                                                    value_386 = _Cell(value_385)
                                                    _stmt_stack[-1].append(value_386)
                                                    value_387 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_383, value_386)
                                                    local_t2p_l761_f1fa3d661f_67 = value_387
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_381()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_70:
                                if value_70.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l790_c854a6275b_387 = _roots.bind(_Cell(value_70.value))
                                        with _roots.heap.statement_context:
                                            value_389 = None
                                            try:
                                                try:
                                                    def value_391():
                                                        nonlocal local_t2p_l761_f1fa3d661f_67
                                                        with _roots.heap.statement_context:
                                                            value_392 = local_t2p_l760_affd952862_62.get()
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = _Cell(value_392)
                                                            _stmt_stack[-1].append(value_393)
                                                            value_394 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_393)
                                                    value_391()
                                                except _Thrown as value_390:
                                                    if value_390.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l791_77a3dcc44d_394 = _roots.bind(_Cell(value_390.value))
                                                    else:
                                                        raise
                                            except BaseException as value_390:
                                                value_389 = value_390
                                            if not isinstance(value_389, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_389):
                                                        pass
                                                except BaseException as value_390:
                                                    value_389 = value_390
                                            if value_389 is not None:
                                                raise value_389
                                        _stmt_stack.append([])
                                        try:
                                            value_396 = local_t2p_l790_c854a6275b_387.get()
                                            _stmt_stack[-1].append(value_396)
                                            raise _Thrown("_exception_e18b50ad06c684", value_396, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_70:
                            value_69 = value_70
                        if not isinstance(value_69, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_69):
                                    _stmt_stack.append([])
                                    try:
                                        value_397 = local_t2p_l760_affd952862_62.get()
                                        _stmt_stack[-1].append(value_397)
                                        value_398 = _Cell(value_397)
                                        _stmt_stack[-1].append(value_398)
                                        value_399 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_398)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_70:
                                value_69 = value_70
                        if value_69 is not None:
                            raise value_69
            _stmt_stack.append([])
            try:
                value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_400)
                raise _Return(value_400)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__46e5de9f57 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__46e5de9f57(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__46e5de9f57"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__46e5de9f57, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__46e5de9f57:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__46e5de9f57 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_isolate_ts_Glob_e88c889800.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a = False
def fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a"
    global _linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a, unit_1fbbf905b949, unit_22d61b347086, unit_5f1acd6a945c, unit_6cd9b1975144, unit_acda9812ac6f, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts__ini_0b7be7c98a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a(state)
                    def clone():
                        return value_3()
                    return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__7b11e8553a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c(state)
                    def clone():
                        return value_6()
                    return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f(state)
                    def clone():
                        return value_12()
                    return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74(state)
                    def clone():
                        return value_15()
                    return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__1630fdbc74), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/loader/src/config/isolate.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_Loca_6e71457c3b = False
def fn_vendor_loader_src_config_isolate_ts_Loca_6e71457c3b(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_Loca_6e71457c3b"
    global _linked_fn_vendor_loader_src_config_isolate_ts_Loca_6e71457c3b, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_Loca_6e71457c3b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_Loca_6e71457c3b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("LocalRealm")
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b52e472e38 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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
