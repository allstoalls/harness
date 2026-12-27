# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7 = False
def fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7"
    global _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7, unit_0f7ae018257e, unit_508c2b477129
    if not _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        _linked_fn_resource_0_mjs_t2p_module_body____b1a4a7c5b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_508c2b477129.fn_resource_0_mjs_t2p_top_1____edaf39b20c(state)
                local_t2p_l6_67104717c4_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_top_13325____a0d1a62bcb(state)
                local_t2p_l7_cf2c831fd4_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_3547____bd5a79cd10 = False
def fn_resource_0_mjs_t2p_method_3547____bd5a79cd10(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, local_t2p_l362_879b73cb89_3, local_t2p_l363_609a962c3d_4):
    "Generated function: fn_resource_0_mjs_t2p_method_3547____bd5a79cd10"
    global _linked_fn_resource_0_mjs_t2p_method_3547____bd5a79cd10, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_3547____bd5a79cd10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_3547____bd5a79cd10 = True
    with state._heap.frame(state, (local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, local_t2p_l362_879b73cb89_3, local_t2p_l363_609a962c3d_4,)) as _roots:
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
                                value_6 = local_t2p_l362_879b73cb89_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("factories")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l364_986e6144f4_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l364_986e6144f4_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l364_986e6144f4_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l365_dc11485d25_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l365_dc11485d25_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l364_986e6144f4_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l365_dc11485d25_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l366_a68c10f84e_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l366_a68c10f84e_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l366_a68c10f84e_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l364_986e6144f4_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l365_dc11485d25_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l363_609a962c3d_4.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("name")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _roots.keep(_Vector([value_34], 1))
                                    local_t2p_l367_14d9630820_35 = _roots.bind(_Cell(value_35))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = _roots.keep(local_t2p_l367_14d9630820_35)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40
                        local_t2p_l368_362cc58a57_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l368_362cc58a57_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l368_362cc58a57_41
                    value_44 = value_43.tag
                    value_45 = value_44 == 0
                    value_46 = value_45
                    if not value_45:
                        value_47 = local_t2p_l368_362cc58a57_41
                        value_48 = value_47.tag
                        value_49 = value_48 == 1
                        value_46 = value_49
                    if value_46:
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_51)
                        value_50 = value_51
                    else:
                        value_52 = local_t2p_l368_362cc58a57_41
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("definition")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_50 = value_55
                    value_56 = _roots.keep(value_50)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l363_609a962c3d_4.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_57, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_61,))
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_8582____842e13dcfb = False
def fn_resource_0_mjs_t2p_fn_8582____842e13dcfb(state, local_t2p_l916_39a91f0ae6_0, local_t2p_l917_2f1829726b_1, local_t2p_l918_0317907e44_2, local_t2p_l919_656cf0cafa_3, local_t2p_l920_69fd72e8f7_4, local_t2p_l921_7b8cf40a5a_5, local_t2p_l922_ec6882db8b_6, local_t2p_l923_8eaca52f49_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_8582____842e13dcfb"
    global _linked_fn_resource_0_mjs_t2p_fn_8582____842e13dcfb, unit_232313f05355, unit_2a4ff9200202, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_8582____842e13dcfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_8582____842e13dcfb = True
    with state._heap.frame(state, (local_t2p_l916_39a91f0ae6_0, local_t2p_l917_2f1829726b_1, local_t2p_l918_0317907e44_2, local_t2p_l919_656cf0cafa_3, local_t2p_l920_69fd72e8f7_4, local_t2p_l921_7b8cf40a5a_5, local_t2p_l922_ec6882db8b_6, local_t2p_l923_8eaca52f49_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("record")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l924_90476d8159_11 = value_11
                _roots.scopes[-1].append(local_t2p_l924_90476d8159_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("branch")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l925_62f5dd8f2e_15 = value_15
                _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("active")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l926_b296909323_19 = value_19
                _roots.scopes[-1].append(local_t2p_l926_b296909323_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("children")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l927_7bd715d3ff_23 = value_23
                _roots.scopes[-1].append(local_t2p_l927_7bd715d3ff_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l924_90476d8159_11
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l917_2f1829726b_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("records")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l928_9ea648a8e3_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l928_9ea648a8e3_30
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "get"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_33, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l929_04d031ed53_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l929_04d031ed53_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l928_9ea648a8e3_30
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l929_04d031ed53_37
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_40, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l930_8fc8a77fd2_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l930_8fc8a77fd2_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = local_t2p_l930_8fc8a77fd2_43
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l928_9ea648a8e3_30
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l929_04d031ed53_37
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    with _roots.heap.scope_context:
                        try:
                            value_51 = local_t2p_l922_ec6882db8b_6.get()
                            value_52 = _Cell(value_51)
                            value_53 = _Vector([value_52], 1)
                            local_t2p_l931_ee078de018_53 = _roots.bind(_Cell(value_53))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l931_ee078de018_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_46, value_48, value_50, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_62 = local_t2p_l924_90476d8159_11
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                                _stmt_stack[-1].append(value_64)
                                local_t2p_l932_91bedf4b7a_64 = value_64
                                _roots.scopes[-1].append(local_t2p_l932_91bedf4b7a_64)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = local_t2p_l932_91bedf4b7a_64
                            value_67 = value_66.tag
                            value_68 = value_67 == 0
                            value_69 = value_68
                            if not value_68:
                                value_70 = local_t2p_l932_91bedf4b7a_64
                                value_71 = value_70.tag
                                value_72 = value_71 == 1
                                value_69 = value_72
                            if value_69:
                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_74)
                                value_73 = value_74
                            else:
                                value_75 = local_t2p_l932_91bedf4b7a_64
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell("spec")
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_76, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_73 = value_78
                            value_79 = _roots.keep(value_73)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = 0.0
                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_81,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_83)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_80, value_85)
                        value_87 = value_86
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l933_33669da8e1_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l933_33669da8e1_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l933_33669da8e1_88
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_91)
                    if value_92:
                        value_94 = local_t2p_l933_33669da8e1_88
                        value_93 = value_94
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_95 = local_t2p_l923_8eaca52f49_7.get()
                                local_t2p_l934_aad8be63d6_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l934_aad8be63d6_95)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l934_aad8be63d6_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = "has"
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_99,))
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_98, value_101)
                                _stmt_stack[-1].append(value_102)
                                local_t2p_l935_a115a2bb49_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l935_a115a2bb49_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l934_aad8be63d6_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l935_a115a2bb49_102
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_105, value_107)
                                _stmt_stack[-1].append(value_108)
                                local_t2p_l936_06c9f58fca_108 = value_108
                                _roots.scopes[-1].append(local_t2p_l936_06c9f58fca_108)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = local_t2p_l936_06c9f58fca_108
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l934_aad8be63d6_95
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l935_a115a2bb49_102
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            with _roots.heap.scope_context:
                                try:
                                    value_116 = local_t2p_l922_ec6882db8b_6.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = _Vector([value_117], 1)
                                    local_t2p_l937_05a72c8605_118 = _roots.bind(_Cell(value_118))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_120 = _roots.keep(local_t2p_l937_05a72c8605_118)
                                value_121 = value_120
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_111, value_113, value_115, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = value_123
                        value_93 = value_124
                    value_125 = _roots.keep(value_93)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_126)
                if value_127:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_128 = 0.0
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_128,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_130)
                            value_131 = value_130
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
                value_132 = local_t2p_l925_62f5dd8f2e_15
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("Set")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(True)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_134, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                with _roots.heap.scope_context:
                    try:
                        value_138 = local_t2p_l923_8eaca52f49_7.get()
                        value_139 = _Cell(value_138)
                        value_140 = _Vector([value_139], 1)
                        local_t2p_l938_4acf75f896_140 = _roots.bind(_Cell(value_140))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l938_4acf75f896_140)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_137, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_148 = local_t2p_l925_62f5dd8f2e_15
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                        _stmt_stack[-1].append(value_150)
                        local_t2p_l939_cbe7f05893_150 = value_150
                        _roots.scopes[-1].append(local_t2p_l939_cbe7f05893_150)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l939_cbe7f05893_150
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = "add"
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_153, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l940_d44095e315_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l940_d44095e315_157)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_159 = local_t2p_l939_cbe7f05893_150
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l940_d44095e315_157
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_160, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l941_c4eb588b19_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l941_c4eb588b19_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = local_t2p_l941_c4eb588b19_163
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = local_t2p_l939_cbe7f05893_150
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = local_t2p_l940_d44095e315_157
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    with _roots.heap.scope_context:
                        try:
                            value_171 = local_t2p_l922_ec6882db8b_6.get()
                            value_172 = _Cell(value_171)
                            value_173 = _Vector([value_172], 1)
                            local_t2p_l942_ac09700e8a_173 = _roots.bind(_Cell(value_173))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_175 = _roots.keep(local_t2p_l942_ac09700e8a_173)
                        value_176 = value_175
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_166, value_168, value_170, value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = value_178
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_180 = local_t2p_l926_b296909323_19
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("Set")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_186 = local_t2p_l917_2f1829726b_1.get()
                                local_t2p_l943_4bfd2f2df0_186 = value_186
                                _roots.scopes[-1].append(local_t2p_l943_4bfd2f2df0_186)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l943_4bfd2f2df0_186
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = "entriesOfSlot"
                                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_190,))
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_189, value_192)
                                _stmt_stack[-1].append(value_193)
                                local_t2p_l944_216d3a158f_193 = value_193
                                _roots.scopes[-1].append(local_t2p_l944_216d3a158f_193)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l943_4bfd2f2df0_186
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = local_t2p_l944_216d3a158f_193
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_196, value_198)
                                _stmt_stack[-1].append(value_199)
                                local_t2p_l945_8ae1cd3c16_199 = value_199
                                _roots.scopes[-1].append(local_t2p_l945_8ae1cd3c16_199)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_201 = local_t2p_l945_8ae1cd3c16_199
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = local_t2p_l943_4bfd2f2df0_186
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l944_216d3a158f_193
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            with _roots.heap.scope_context:
                                try:
                                    value_207 = local_t2p_l922_ec6882db8b_6.get()
                                    value_208 = _Cell(value_207)
                                    value_209 = _Vector([value_208], 1)
                                    local_t2p_l946_98d75d0a2a_209 = _roots.bind(_Cell(value_209))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_211 = _roots.keep(local_t2p_l946_98d75d0a2a_209)
                                value_212 = value_211
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_202, value_204, value_206, value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = value_214
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _roots.keep(_Vector([value_216], 1))
                        local_t2p_l947_dfaeb78d22_217 = _roots.bind(_Cell(value_217))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_219 = _roots.keep(local_t2p_l947_dfaeb78d22_217)
                    value_220 = value_219
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_185, value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_223)
            except (_Return, _Thrown) as _stmt_error:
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
                value_225 = local_t2p_l927_7bd715d3ff_23
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_227 = _Vector([], 0)
                                        local_t2p_l948_6a49b6293e_227 = _roots.bind(_Cell(value_227))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_229 = _roots.keep(local_t2p_l948_6a49b6293e_227)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        def value_231():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_232 = local_t2p_l917_2f1829726b_1.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = _Cell(value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell("records")
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_233, value_234)
                                                    _stmt_stack[-1].append(value_235)
                                                    local_t2p_l949_8b2ab5495f_235 = value_235
                                                    _roots.scopes[-1].append(local_t2p_l949_8b2ab5495f_235)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_237 = local_t2p_l949_8b2ab5495f_235
                                                    value_238 = _Cell(value_237)
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = "entries"
                                                    value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_239,))
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = _Cell(value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_238, value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    local_t2p_l950_7de07bd2bf_242 = value_242
                                                    _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_242)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_244 = local_t2p_l949_8b2ab5495f_235
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = local_t2p_l950_7de07bd2bf_242
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_245, value_247)
                                                    _stmt_stack[-1].append(value_248)
                                                    local_t2p_l951_11288e5c97_248 = value_248
                                                    _roots.scopes[-1].append(local_t2p_l951_11288e5c97_248)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_250 = local_t2p_l951_11288e5c97_248
                                                value_251 = _Cell(value_250)
                                                _stmt_stack[-1].append(value_251)
                                                value_252 = local_t2p_l949_8b2ab5495f_235
                                                value_253 = _Cell(value_252)
                                                _stmt_stack[-1].append(value_253)
                                                value_254 = local_t2p_l950_7de07bd2bf_242
                                                value_255 = _Cell(value_254)
                                                _stmt_stack[-1].append(value_255)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_256 = _Vector([], 0)
                                                        local_t2p_l952_472874aa9d_256 = _roots.bind(_Cell(value_256))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_258 = _roots.keep(local_t2p_l952_472874aa9d_256)
                                                    value_259 = value_258
                                                value_260 = _Cell(value_259)
                                                _stmt_stack[-1].append(value_260)
                                                value_261 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_251, value_253, value_255, value_260)
                                                _stmt_stack[-1].append(value_261)
                                                value_262 = value_261
                                            return value_262
                                        value_263 = _roots.keep(value_231())
                                        value_264 = _Cell(value_263)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_230, value_264)
                                    value_266 = _roots.keep(local_t2p_l948_6a49b6293e_227)
                                    value_267 = value_266
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_268)
                                _stmt_stack[-1].append(value_269)
                                local_t2p_l953_200146000a_269 = value_269
                                _roots.scopes[-1].append(local_t2p_l953_200146000a_269)
                            _stmt_stack.append([])
                            try:
                                value_271 = local_t2p_l953_200146000a_269
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = "filter"
                                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_273,))
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_272, value_275)
                                _stmt_stack[-1].append(value_276)
                                local_t2p_l954_f29885f9c6_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l954_f29885f9c6_276)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_278 = local_t2p_l953_200146000a_269
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = local_t2p_l954_f29885f9c6_276
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_279, value_281)
                                _stmt_stack[-1].append(value_282)
                                local_t2p_l955_ed4038ec66_282 = value_282
                                _roots.scopes[-1].append(local_t2p_l955_ed4038ec66_282)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_284 = local_t2p_l955_ed4038ec66_282
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l953_200146000a_269
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = local_t2p_l954_f29885f9c6_276
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_290 = _Cell("")
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _Cell("([,candidate])=>candidate.spec!==void 0&&candidate.parent===name")
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = _Cell(False)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _Cell(True)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = local_t2p_l916_39a91f0ae6_0.get()
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell(value_295)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = local_t2p_l922_ec6882db8b_6.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    def value_299(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_8828____539fb7f615(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_300 = capture0.get()
                                            value_301 = _Cell(value_300)
                                            value_302 = capture1.get()
                                            value_303 = _storage._copy_1aae260824799b(value_302, True)
                                            value_304 = _Cell(value_303)
                                            return value_299(value_301, value_304)
                                        return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_8828____539fb7f615, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_8828____539fb7f615), (state, capture0, capture1,))
                                    value_305 = _roots.keep(value_299(value_296, value_298))
                                    value_306 = _Cell(value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_290, value_291, value_292, value_293, value_294, value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _roots.keep(_Vector([value_308], 1))
                                    local_t2p_l956_b36f784e82_309 = _roots.bind(_Cell(value_309))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_311 = _roots.keep(local_t2p_l956_b36f784e82_309)
                                value_312 = value_311
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_285, value_287, value_289, value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = value_314
                        local_t2p_l957_c869e195b8_315 = value_315
                        _roots.scopes[-1].append(local_t2p_l957_c869e195b8_315)
                    _stmt_stack.append([])
                    try:
                        value_317 = local_t2p_l957_c869e195b8_315
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = "flatMap"
                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_319,))
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_318, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l958_98f1915cd5_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l958_98f1915cd5_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l957_c869e195b8_315
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l958_98f1915cd5_322
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_325, value_327)
                        _stmt_stack[-1].append(value_328)
                        local_t2p_l959_2bb5b029e5_328 = value_328
                        _roots.scopes[-1].append(local_t2p_l959_2bb5b029e5_328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_330 = local_t2p_l959_2bb5b029e5_328
                    value_331 = _Cell(value_330)
                    _stmt_stack[-1].append(value_331)
                    value_332 = local_t2p_l957_c869e195b8_315
                    value_333 = _Cell(value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = local_t2p_l958_98f1915cd5_322
                    value_335 = _Cell(value_334)
                    _stmt_stack[-1].append(value_335)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_336 = _Cell("")
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(1.0)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell("([child])=>{const node=buildSlot(child,branch);return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(False)
                            _stmt_stack[-1].append(value_339)
                            value_340 = _Cell(True)
                            _stmt_stack[-1].append(value_340)
                            value_341 = local_t2p_l916_39a91f0ae6_0.get()
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = local_t2p_l918_0317907e44_2.get()
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = local_t2p_l925_62f5dd8f2e_15
                            value_346 = _Cell(value_345)
                            _stmt_stack[-1].append(value_346)
                            def value_347(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_8902____94b022ae82(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_348 = capture0.get()
                                    value_349 = _Cell(value_348)
                                    value_350 = capture1.get()
                                    value_351 = _Cell(value_350)
                                    value_352 = capture2.get()
                                    value_353 = _Cell(value_352)
                                    return value_347(value_349, value_351, value_353)
                                return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_8902____94b022ae82, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_8902____94b022ae82), (state, capture0, capture1, capture2,))
                            value_354 = _roots.keep(value_347(value_342, value_344, value_346))
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_336, value_337, value_338, value_339, value_340, value_355)
                            _stmt_stack[-1].append(value_356)
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = _roots.keep(_Vector([value_357], 1))
                            local_t2p_l960_822107ecc4_358 = _roots.bind(_Cell(value_358))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_360 = _roots.keep(local_t2p_l960_822107ecc4_358)
                        value_361 = value_360
                    value_362 = _Cell(value_361)
                    _stmt_stack[-1].append(value_362)
                    value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_331, value_333, value_335, value_362)
                    _stmt_stack[-1].append(value_363)
                    value_364 = value_363
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_365)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_367 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_367)
                        local_t2p_l961_2d46d8b4ae_367 = value_367
                        _roots.scopes[-1].append(local_t2p_l961_2d46d8b4ae_367)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_369 = local_t2p_l961_2d46d8b4ae_367
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell("type")
                        _stmt_stack[-1].append(value_371)
                        value_372 = "slot"
                        value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_372,))
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_370, value_371, value_374)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_376 = local_t2p_l961_2d46d8b4ae_367
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell("name")
                        _stmt_stack[-1].append(value_378)
                        value_379 = local_t2p_l922_ec6882db8b_6.get()
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_377, value_378, value_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_382 = local_t2p_l961_2d46d8b4ae_367
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell("kind")
                        _stmt_stack[-1].append(value_384)
                        value_385 = local_t2p_l924_90476d8159_11
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell("spec")
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_388, value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = _Cell("kind")
                        _stmt_stack[-1].append(value_392)
                        value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_391, value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_383, value_384, value_394)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_396 = local_t2p_l961_2d46d8b4ae_367
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell("scope")
                        _stmt_stack[-1].append(value_398)
                        value_399 = local_t2p_l924_90476d8159_11
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell("spec")
                        _stmt_stack[-1].append(value_403)
                        value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_402, value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell("scope")
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_405, value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_397, value_398, value_408)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_410 = local_t2p_l961_2d46d8b4ae_367
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = local_t2p_l924_90476d8159_11
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_413)
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell("declaredBy")
                        _stmt_stack[-1].append(value_416)
                        value_417 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_415, value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        with _roots.heap.scope_context:
                            try:
                                value_419 = 0.0
                                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_419,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_421)
                            value_422 = value_421
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_418, value_423)
                        value_425 = value_424
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_425,))
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_427)
                        if value_428:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_430 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_430)
                                    local_t2p_l962_0bd80b9ec5_430 = value_430
                                    _roots.scopes[-1].append(local_t2p_l962_0bd80b9ec5_430)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_432 = local_t2p_l962_0bd80b9ec5_430
                                value_433 = value_432
                            value_429 = value_433
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_434 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_434)
                                    local_t2p_l963_56f6105e34_434 = value_434
                                    _roots.scopes[-1].append(local_t2p_l963_56f6105e34_434)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_436 = local_t2p_l963_56f6105e34_434
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    value_438 = _Cell("declaredBy")
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = local_t2p_l924_90476d8159_11
                                    value_440 = _Cell(value_439)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440)
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell("declaredBy")
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_442, value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = _Cell(value_444)
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_437, value_438, value_445)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_447 = local_t2p_l963_56f6105e34_434
                                value_448 = value_447
                            value_429 = value_448
                        value_449 = _Cell(value_429)
                        _stmt_stack[-1].append(value_449)
                        value_450 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_411, value_449)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_451 = local_t2p_l961_2d46d8b4ae_367
                        value_452 = _Cell(value_451)
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell("occupants")
                        _stmt_stack[-1].append(value_453)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_454 = local_t2p_l924_90476d8159_11
                                value_455 = _Cell(value_454)
                                _stmt_stack[-1].append(value_455)
                                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                _stmt_stack[-1].append(value_456)
                                value_457 = _Cell(value_456)
                                _stmt_stack[-1].append(value_457)
                                value_458 = _Cell("entries")
                                _stmt_stack[-1].append(value_458)
                                value_459 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_457, value_458)
                                _stmt_stack[-1].append(value_459)
                                local_t2p_l964_7a71a6f838_459 = value_459
                                _roots.scopes[-1].append(local_t2p_l964_7a71a6f838_459)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_461 = local_t2p_l964_7a71a6f838_459
                                value_462 = _Cell(value_461)
                                _stmt_stack[-1].append(value_462)
                                value_463 = "map"
                                value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_463,))
                                _stmt_stack[-1].append(value_464)
                                value_465 = _Cell(value_464)
                                _stmt_stack[-1].append(value_465)
                                value_466 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_462, value_465)
                                _stmt_stack[-1].append(value_466)
                                local_t2p_l965_1be1a4cd78_466 = value_466
                                _roots.scopes[-1].append(local_t2p_l965_1be1a4cd78_466)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_468 = local_t2p_l964_7a71a6f838_459
                                value_469 = _Cell(value_468)
                                _stmt_stack[-1].append(value_469)
                                value_470 = local_t2p_l965_1be1a4cd78_466
                                value_471 = _Cell(value_470)
                                _stmt_stack[-1].append(value_471)
                                value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_469, value_471)
                                _stmt_stack[-1].append(value_472)
                                local_t2p_l966_8e3c83d514_472 = value_472
                                _roots.scopes[-1].append(local_t2p_l966_8e3c83d514_472)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_474 = local_t2p_l966_8e3c83d514_472
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = local_t2p_l964_7a71a6f838_459
                            value_477 = _Cell(value_476)
                            _stmt_stack[-1].append(value_477)
                            value_478 = local_t2p_l965_1be1a4cd78_466
                            value_479 = _Cell(value_478)
                            _stmt_stack[-1].append(value_479)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_480 = _Cell("")
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = _Cell("entry=>({...entry.registrant===void 0?{}:{registrant:entry.registrant},...entry.options.key===void 0?{}:{key:entry.options.key},...entry.options.id===void 0?{}:{id:entry.options.id},...entry.options.order===void 0?{}:{order:entry.options.order},priority:entry.options.priority??0,active:active.has(entry)})")
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = _Cell(False)
                                    _stmt_stack[-1].append(value_483)
                                    value_484 = _Cell(True)
                                    _stmt_stack[-1].append(value_484)
                                    value_485 = local_t2p_l916_39a91f0ae6_0.get()
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = _Cell(value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = local_t2p_l926_b296909323_19
                                    value_488 = _Cell(value_487)
                                    _stmt_stack[-1].append(value_488)
                                    def value_489(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_9145____96066b028e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_490 = capture0.get()
                                            value_491 = _Cell(value_490)
                                            value_492 = capture1.get()
                                            value_493 = _Cell(value_492)
                                            return value_489(value_491, value_493)
                                        return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_9145____96066b028e, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_9145____96066b028e), (state, capture0, capture1,))
                                    value_494 = _roots.keep(value_489(value_486, value_488))
                                    value_495 = _Cell(value_494)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_480, value_481, value_482, value_483, value_484, value_495)
                                    _stmt_stack[-1].append(value_496)
                                    value_497 = _Cell(value_496)
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = _roots.keep(_Vector([value_497], 1))
                                    local_t2p_l967_d5ebaad8cd_498 = _roots.bind(_Cell(value_498))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_500 = _roots.keep(local_t2p_l967_d5ebaad8cd_498)
                                value_501 = value_500
                            value_502 = _Cell(value_501)
                            _stmt_stack[-1].append(value_502)
                            value_503 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_475, value_477, value_479, value_502)
                            _stmt_stack[-1].append(value_503)
                            value_504 = value_503
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        value_506 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_452, value_453, value_505)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_507 = local_t2p_l961_2d46d8b4ae_367
                        value_508 = _Cell(value_507)
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell("children")
                        _stmt_stack[-1].append(value_509)
                        value_510 = local_t2p_l927_7bd715d3ff_23
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        value_512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_508, value_509, value_513)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_515 = local_t2p_l961_2d46d8b4ae_367
                    value_516 = value_515
                _roots.operands[0].append(value_516)
                return value_516
            except (_Return, _Thrown) as _stmt_error:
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
                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_517)
                return value_517
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_10597____efeacb1427 = False
def fn_resource_0_mjs_t2p_call_10597____efeacb1427(state, local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2, local_t2p_l1194_eb8a6869ea_3, local_t2p_l1195_3eea0226e0_4, local_t2p_l1196_a0afc2fcaa_5, local_t2p_l1197_7d28133d04_6):
    "Generated function: fn_resource_0_mjs_t2p_call_10597____efeacb1427"
    global _linked_fn_resource_0_mjs_t2p_call_10597____efeacb1427, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_10597____efeacb1427:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_10597____efeacb1427 = True
    with state._heap.frame(state, (local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2, local_t2p_l1194_eb8a6869ea_3, local_t2p_l1195_3eea0226e0_4, local_t2p_l1196_a0afc2fcaa_5, local_t2p_l1197_7d28133d04_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1191_f17017950f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1192_c7aab0fa79_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1193_dbd913d0dd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1197_7d28133d04_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1194_eb8a6869ea_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1195_3eea0226e0_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_10597____a0a1b30020(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_12896____e0dc0710b9 = False
def fn_resource_0_mjs_t2p_method_12896____e0dc0710b9(state, local_t2p_l1618_0b7ee226e5_0, local_t2p_l1619_815cffc3c1_1, local_t2p_l1620_77574b5ffb_2, local_t2p_l1621_5eca5aa561_3):
    "Generated function: fn_resource_0_mjs_t2p_method_12896____e0dc0710b9"
    global _linked_fn_resource_0_mjs_t2p_method_12896____e0dc0710b9, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_12896____e0dc0710b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_12896____e0dc0710b9 = True
    with state._heap.frame(state, (local_t2p_l1618_0b7ee226e5_0, local_t2p_l1619_815cffc3c1_1, local_t2p_l1620_77574b5ffb_2, local_t2p_l1621_5eca5aa561_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("dirty")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1622_fa4d1e5576_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1622_fa4d1e5576_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = local_t2p_l1621_5eca5aa561_3.get()
                        local_t2p_l1623_8aa01d5e3c_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1623_8aa01d5e3c_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = "flushScheduled"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        local_t2p_l1624_6b6b94acf3_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1624_6b6b94acf3_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_14 = False
                            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                            local_t2p_l1625_475a7b3033_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1625_475a7b3033_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l1623_8aa01d5e3c_9
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1624_6b6b94acf3_12
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l1625_475a7b3033_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_18, value_20, value_22, value_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l1625_475a7b3033_15
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1622_fa4d1e5576_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l1626_4b7331ba58_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = _roots.keep(local_t2p_l1626_4b7331ba58_30)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l1621_5eca5aa561_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("dirty")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_33, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l1626_4b7331ba58_30)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = local_t2p_l1621_5eca5aa561_3.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("dirty")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l1627_840b758a66_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l1627_840b758a66_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l1627_840b758a66_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "clear"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l1628_92e2eb1007_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l1628_92e2eb1007_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l1627_840b758a66_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l1628_92e2eb1007_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l1629_225115dc4e_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l1629_225115dc4e_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l1629_225115dc4e_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1627_840b758a66_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1628_92e2eb1007_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        try:
                            value_70 = _Vector([], 0)
                            local_t2p_l1630_53c0918757_70 = _roots.bind(_Cell(value_70))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l1630_53c0918757_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_65, value_67, value_69, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
            except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = local_t2p_l1622_fa4d1e5576_7
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l1631_2c12d76c13_81 = _roots.bind(_Cell(value_81))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l1631_2c12d76c13_81.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(0.0)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_84, value_85)
                        local_t2p_l1632_02766829db_86 = value_86
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_90 = local_t2p_l1632_02766829db_86
                                            value_91 = value_90 >= 0.0
                                            value_92 = value_91
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_92:
                                            break
                                        try:
                                            def value_93():
                                                nonlocal local_t2p_l1632_02766829db_86
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l1631_2c12d76c13_81.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l1632_02766829db_86
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_95, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        local_t2p_l1633_6d1d37446e_98 = value_98
                                                        _roots.scopes[-1].append(local_t2p_l1633_6d1d37446e_98)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_100 = _Vector([], 0)
                                                                        local_t2p_l1634_7cf79ce4ca_100 = _roots.bind(_Cell(value_100))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_102 = _roots.keep(local_t2p_l1634_7cf79ce4ca_100)
                                                                        value_103 = _Cell(value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = local_t2p_l1633_6d1d37446e_98
                                                                        value_105 = _Cell(value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = _Cell("listeners")
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                                                                        _stmt_stack[-1].append(value_107)
                                                                        value_108 = _Cell(value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_103, value_108)
                                                                    value_110 = _roots.keep(local_t2p_l1634_7cf79ce4ca_100)
                                                                    value_111 = value_110
                                                                value_112 = _Cell(value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = _Cell(value_113)
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                local_t2p_l1635_2082b84d04_115 = _roots.bind(_Cell(value_115))
                                                            with _roots.heap.statement_context:
                                                                value_117 = local_t2p_l1635_2082b84d04_115.get()
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = _Cell(value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_118, value_119)
                                                                local_t2p_l1636_4c9d6a5726_120 = value_120
                                                            with _roots.heap.statement_context:
                                                                value_122 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_124 = local_t2p_l1636_4c9d6a5726_120
                                                                                    value_125 = value_124 >= 0.0
                                                                                    value_126 = value_125
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_126:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_127 = local_t2p_l1635_2082b84d04_115.get()
                                                                                            _stmt_stack[-1].append(value_127)
                                                                                            value_128 = _Cell(value_127)
                                                                                            _stmt_stack[-1].append(value_128)
                                                                                            value_129 = local_t2p_l1636_4c9d6a5726_120
                                                                                            value_130 = _Cell(value_129)
                                                                                            _stmt_stack[-1].append(value_130)
                                                                                            value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_128, value_130)
                                                                                            _stmt_stack[-1].append(value_131)
                                                                                            local_t2p_l1637_e0c92e45a2_131 = value_131
                                                                                            _roots.scopes[-1].append(local_t2p_l1637_e0c92e45a2_131)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_133 = local_t2p_l1637_e0c92e45a2_131
                                                                                            value_134 = _Cell(value_133)
                                                                                            _stmt_stack[-1].append(value_134)
                                                                                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                                            _stmt_stack[-1].append(value_135)
                                                                                            value_136 = _Cell(value_135)
                                                                                            _stmt_stack[-1].append(value_136)
                                                                                            def value_137():
                                                                                                nonlocal local_t2p_l1632_02766829db_86, local_t2p_l1636_4c9d6a5726_120
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_138 = _Vector([], 0)
                                                                                                        local_t2p_l1638_d4f7f28a68_138 = _roots.bind(_Cell(value_138))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_140 = _roots.keep(local_t2p_l1638_d4f7f28a68_138)
                                                                                                    value_141 = value_140
                                                                                                return value_141
                                                                                            value_142 = _roots.keep(value_137())
                                                                                            value_143 = _Cell(value_142)
                                                                                            _stmt_stack[-1].append(value_143)
                                                                                            value_144 = _Cell("fn")
                                                                                            _stmt_stack[-1].append(value_144)
                                                                                            value_145 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_145)
                                                                                            value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_134, value_136, value_143, value_144, value_145)
                                                                                            _stmt_stack[-1].append(value_146)
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_147 = local_t2p_l1635_2082b84d04_115.get()
                                                                                        _stmt_stack[-1].append(value_147)
                                                                                        value_148 = _Cell(value_147)
                                                                                        _stmt_stack[-1].append(value_148)
                                                                                        value_149 = local_t2p_l1636_4c9d6a5726_120
                                                                                        value_150 = value_149 + 1.0
                                                                                        value_151 = _Cell(value_150)
                                                                                        _stmt_stack[-1].append(value_151)
                                                                                        value_152 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_148, value_151)
                                                                                        local_t2p_l1636_4c9d6a5726_120 = value_152
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_123:
                                                                        if value_123.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l1639_87f990c5d2_152 = _roots.bind(_Cell(value_123.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_154 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_156():
                                                                                                nonlocal local_t2p_l1632_02766829db_86, local_t2p_l1636_4c9d6a5726_120
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_157 = local_t2p_l1635_2082b84d04_115.get()
                                                                                                    _stmt_stack[-1].append(value_157)
                                                                                                    value_158 = _Cell(value_157)
                                                                                                    _stmt_stack[-1].append(value_158)
                                                                                                    value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_158)
                                                                                            value_156()
                                                                                        except _Thrown as value_155:
                                                                                            if value_155.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l1640_8725a5edfe_159 = _roots.bind(_Cell(value_155.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_155:
                                                                                        value_154 = value_155
                                                                                    if not isinstance(value_154, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_154):
                                                                                                pass
                                                                                        except BaseException as value_155:
                                                                                            value_154 = value_155
                                                                                    if value_154 is not None:
                                                                                        raise value_154
                                                                                with _roots.heap.statement_context:
                                                                                    value_161 = local_t2p_l1639_87f990c5d2_152.get()
                                                                                    _stmt_stack[-1].append(value_161)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_161, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_123:
                                                                    value_122 = value_123
                                                                if not isinstance(value_122, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_122):
                                                                            with _roots.heap.statement_context:
                                                                                value_162 = local_t2p_l1635_2082b84d04_115.get()
                                                                                _stmt_stack[-1].append(value_162)
                                                                                value_163 = _Cell(value_162)
                                                                                _stmt_stack[-1].append(value_163)
                                                                                value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_163)
                                                                    except BaseException as value_123:
                                                                        value_122 = value_123
                                                                if value_122 is not None:
                                                                    raise value_122
                                            value_93()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_165():
                                                nonlocal local_t2p_l1632_02766829db_86
                                                _stmt_stack.append([])
                                                try:
                                                    value_166 = local_t2p_l1631_2c12d76c13_81.get()
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = local_t2p_l1632_02766829db_86
                                                    value_169 = value_168 + 1.0
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_167, value_170)
                                                    local_t2p_l1632_02766829db_86 = value_171
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_165()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_89:
                                if value_89.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1641_809b853bb8_171 = _roots.bind(_Cell(value_89.value))
                                        with _roots.heap.statement_context:
                                            value_173 = None
                                            try:
                                                try:
                                                    def value_175():
                                                        nonlocal local_t2p_l1632_02766829db_86
                                                        with _roots.heap.statement_context:
                                                            value_176 = local_t2p_l1631_2c12d76c13_81.get()
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_177)
                                                    value_175()
                                                except _Thrown as value_174:
                                                    if value_174.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1642_fac0e2f49c_178 = _roots.bind(_Cell(value_174.value))
                                                    else:
                                                        raise
                                            except BaseException as value_174:
                                                value_173 = value_174
                                            if not isinstance(value_173, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_173):
                                                        pass
                                                except BaseException as value_174:
                                                    value_173 = value_174
                                            if value_173 is not None:
                                                raise value_173
                                        _stmt_stack.append([])
                                        try:
                                            value_180 = local_t2p_l1641_809b853bb8_171.get()
                                            _stmt_stack[-1].append(value_180)
                                            raise _Thrown("_exception_1aae260824799b", value_180, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_89:
                            value_88 = value_89
                        if not isinstance(value_88, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_88):
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l1631_2c12d76c13_81.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_182)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_89:
                                value_88 = value_89
                        if value_88 is not None:
                            raise value_88
            _stmt_stack.append([])
            try:
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_184)
                raise _Return(value_184)
            except (_Return, _Thrown) as _stmt_error:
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
