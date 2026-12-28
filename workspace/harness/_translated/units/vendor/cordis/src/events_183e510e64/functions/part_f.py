# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_aggregate_56_0c4a3cec04 = False
def fn_vendor_cordis_src_events_ts_aggregate_56_0c4a3cec04(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4):
    "Generated function: fn_vendor_cordis_src_events_ts_aggregate_56_0c4a3cec04"
    global _linked_fn_vendor_cordis_src_events_ts_aggregate_56_0c4a3cec04, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_aggregate_56_0c4a3cec04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_aggregate_56_0c4a3cec04 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("label")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l11_3de17e38ad_8 = value_8
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l10_bfb1783f2d_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("length")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_21)
                        raise _Return(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l11_3de17e38ad_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9_48b1474cb7_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsTypeof_131994____1f9ad5444f(state, value_25)
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = "symbol"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_29, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_36)
                if value_37:
                    value_39 = _Cell("String")
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(True)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = local_t2p_l9_48b1474cb7_3.get()
                            value_46 = _Cell(value_45)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l12_ce5cecb714_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l12_ce5cecb714_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell("String")
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(True)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_42, value_44, value_51, value_52, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_38 = value_54
                else:
                    value_55 = "\""
                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_55,))
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l9_48b1474cb7_3.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = "\""
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_62,))
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_61, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_57, value_66)
                    _stmt_stack[-1].append(value_67)
                    value_38 = value_67
                value_68 = _Cell(value_38)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = _Cell("AggregateError")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l10_bfb1783f2d_4.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "one or more listeners of event "
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l11_3de17e38ad_8
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = " failed"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_84, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_78, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _roots.keep(_Vector([value_75, value_91], 2))
                        local_t2p_l13_7c5e0b83ce_92 = _roots.bind(_Cell(value_92))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = _roots.keep(local_t2p_l13_7c5e0b83ce_92)
                    value_95 = value_94
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_73, value_96)
                _stmt_stack[-1].append(value_97)
                raise _Thrown("_exception_1aae260824799b", value_97, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_98)
                raise _Return(value_98)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8 = False
def fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8, unit_2ae09099f07c, unit_2e5ff991553d, unit_3ab0ee1a2b48, unit_4d89f1d7a209, unit_835ed3e487d3, unit_930ccb153bdb, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ae8ac099c20e, unit_b0415463b923, unit_d52fb743b474, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_events_ts_EventsServic_830621878d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("EventsService")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l14_1e0578a88a_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l15_c11a0aeb31_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("EventsService")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l14_1e0578a88a_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_construc_b8db363a4a), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l15_c11a0aeb31_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceClassNew_84960____b82cfcc0af(state, value_9, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l16_0ee134e0ea_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l16_0ee134e0ea_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("prototype")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l17_abcbcd630c_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l17_abcbcd630c_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("_resolve")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("_resolve")
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(2.0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l14_1e0578a88a_5
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        def value_33(capture0):
                            def invoke(argument1, argument2):
                                return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_call_823_1dcf8aefb0(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_34 = capture0.get()
                                value_35 = _Cell(value_34)
                                return value_33(value_35)
                            return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_call_823_1dcf8aefb0, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_call_823_1dcf8aefb0), (state, capture0,))
                        value_36 = _roots.keep(value_33(value_32))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_29, value_30, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_27, value_28, value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l17_abcbcd630c_24
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("dispatch")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("dispatch")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(2.0)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l14_1e0578a88a_5
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        def value_48(capture0):
                            def invoke(argument1, argument2):
                                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_49 = capture0.get()
                                value_50 = _Cell(value_49)
                                return value_48(value_50)
                            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af), (state, capture0,))
                        value_51 = _roots.keep(value_48(value_47))
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_44, value_45, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_42, value_43, value_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l17_abcbcd630c_24
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("parallel")
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("parallel")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(0.0)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l14_1e0578a88a_5
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        def value_63(capture0):
                            def invoke(argument1, argument2):
                                return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_me_39aa2a9222(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_64 = capture0.get()
                                value_65 = _Cell(value_64)
                                return value_63(value_65)
                            return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_me_39aa2a9222, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_me_39aa2a9222), (state, capture0,))
                        value_66 = _roots.keep(value_63(value_62))
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_72028____c2dec2220f(state, value_59, value_60, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_57, value_58, value_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l17_abcbcd630c_24
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("emit")
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("emit")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(0.0)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l14_1e0578a88a_5
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        def value_78(capture0):
                            def invoke(argument1, argument2):
                                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_107_51dd6a45b5(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_79 = capture0.get()
                                value_80 = _Cell(value_79)
                                return value_78(value_80)
                            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_107_51dd6a45b5, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_call_107_51dd6a45b5), (state, capture0,))
                        value_81 = _roots.keep(value_78(value_77))
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_74, value_75, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_72, value_73, value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l17_abcbcd630c_24
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("serial")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("serial")
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(0.0)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l14_1e0578a88a_5
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        def value_93(capture0):
                            def invoke(argument1, argument2):
                                return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_me_d2099055d1(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_94 = capture0.get()
                                value_95 = _Cell(value_94)
                                return value_93(value_95)
                            return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_me_d2099055d1, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_me_d2099055d1), (state, capture0,))
                        value_96 = _roots.keep(value_93(value_92))
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_72028____c2dec2220f(state, value_89, value_90, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_87, value_88, value_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l17_abcbcd630c_24
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("bail")
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("bail")
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(0.0)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l14_1e0578a88a_5
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        def value_108(capture0):
                            def invoke(argument1, argument2):
                                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_109 = capture0.get()
                                value_110 = _Cell(value_109)
                                return value_108(value_110)
                            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e), (state, capture0,))
                        value_111 = _roots.keep(value_108(value_107))
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_104, value_105, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_102, value_103, value_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l17_abcbcd630c_24
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell("waterfall")
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("waterfall")
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(0.0)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l14_1e0578a88a_5
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        def value_123(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_124 = capture0.get()
                                value_125 = _Cell(value_124)
                                return value_123(value_125)
                            return _Function(fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db), (state, capture0,))
                        value_126 = _roots.keep(value_123(value_122))
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_119, value_120, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_117, value_118, value_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l17_abcbcd630c_24
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("register")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("register")
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(4.0)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l14_1e0578a88a_5
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        def value_138(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_139 = capture0.get()
                                value_140 = _Cell(value_139)
                                return value_138(value_140)
                            return _Function(fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef, invoke, clone, state._function_code(fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef), (state, capture0,))
                        value_141 = _roots.keep(value_138(value_137))
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_134, value_135, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_132, value_133, value_144)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l17_abcbcd630c_24
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("unregister")
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("unregister")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(2.0)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l14_1e0578a88a_5
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        def value_153(capture0):
                            def invoke(argument1, argument2):
                                return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_call_135_6e3db62208(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_154 = capture0.get()
                                value_155 = _Cell(value_154)
                                return value_153(value_155)
                            return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_call_135_6e3db62208, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_call_135_6e3db62208), (state, capture0,))
                        value_156 = _roots.keep(value_153(value_152))
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_149, value_150, value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_147, value_148, value_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l17_abcbcd630c_24
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("on")
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell("on")
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(3.0)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l14_1e0578a88a_5
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        def value_168(capture0):
                            def invoke(argument1, argument2):
                                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_143_540076c86e(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_169 = capture0.get()
                                value_170 = _Cell(value_169)
                                return value_168(value_170)
                            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_143_540076c86e, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_call_143_540076c86e), (state, capture0,))
                        value_171 = _roots.keep(value_168(value_167))
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_164, value_165, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_162, value_163, value_174)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l17_abcbcd630c_24
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("once")
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("once")
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(3.0)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l14_1e0578a88a_5
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        def value_183(capture0):
                            def invoke(argument1, argument2):
                                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_184 = capture0.get()
                                value_185 = _Cell(value_184)
                                return value_183(value_185)
                            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea), (state, capture0,))
                        value_186 = _roots.keep(value_183(value_182))
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68147____b239b49e9c(state, value_179, value_180, value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDefineMethod_36291____8b808f34ab(state, value_177, value_178, value_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l14_1e0578a88a_5
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l16_0ee134e0ea_19
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_194)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_196 = local_t2p_l16_0ee134e0ea_19
                    value_197 = value_196
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_198)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228 = False
def fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228(state, local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228, unit_97e3fc1394c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_98_5036c85228 = True
    with state._heap.frame(state, (local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l186_9ff616a9ae_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("results_9981")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l186_9ff616a9ae_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l186_9ff616a9ae_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l185_cf50a3ed13_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_98_ee5b6f1ee5(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_98_ee5b6f1ee5, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_98_ee5b6f1ee5), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d = False
def fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d, unit_a28d0c353178, unit_ac2a4879f67a, unit_ae8ac099c20e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_093c88da5d = True
    with state._heap.frame(state, (local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l212_c44a312e45_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l212_c44a312e45_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("hook_10033")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("removed")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l212_c44a312e45_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l209_724b6680cc_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l210_0f00f135c2_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l211_804722c2e7_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_10_f2d16a9e92(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        return value_29(value_31, value_33, value_35)
                    return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_10_f2d16a9e92, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_10_f2d16a9e92), (state, capture0, capture1, capture2,))
                value_36 = _roots.keep(value_29(value_24, value_26, value_28))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_37)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f2f12a1dbe = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_f2f12a1dbe(state, local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_f2f12a1dbe"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f2f12a1dbe, unit_835ed3e487d3, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f2f12a1dbe:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_f2f12a1dbe = True
    with state._heap.frame(state, (local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l376_fb16f85676_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l376_fb16f85676_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("hook_11531")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("removed")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_9, value_10)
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
                value_14 = local_t2p_l376_fb16f85676_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l375_d66d67585e_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_07fd04a27f(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_07fd04a27f, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_07fd04a27f), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d(state, local_t2p_l397_42544d1d8d_0, local_t2p_l398_6356d2a8f4_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d, unit_a28d0c353178, unit_ac2a4879f67a, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d = True
    with state._heap.frame(state, (local_t2p_l397_42544d1d8d_0, local_t2p_l398_6356d2a8f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l398_6356d2a8f4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l398_6356d2a8f4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:11467:11483:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDestructureGet_390229___c5596502b1(state, value_9, value_10)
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
                value_14 = local_t2p_l398_6356d2a8f4_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l397_42544d1d8d_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_993cf90f55), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d(state, local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d, unit_2ae09099f07c, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d = True
    with state._heap.frame(state, (local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l412_d6f2a82f83_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("thisArg_11468")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("thisArg")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l412_d6f2a82f83_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("hooks_11477")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("hooks")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l412_d6f2a82f83_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l411_d1da75cbbd_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_11_684610edc9(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_11_684610edc9, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_11_684610edc9), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_23)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db = False
def fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db(state, local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db, unit_51fda80c043a, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_126_293b0184db = True
    with state._heap.frame(state, (local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l531_fc838e851f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l532_691e756ac2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l533_ecda6dd5e5_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_101451____06f913be8a(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_method_1_21ae90d3dd(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef = False
def fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef(state, local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef, unit_835ed3e487d3, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_e4a9b460ef = True
    with state._heap.frame(state, (local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l595_702cd2a90c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l596_a29b823e1a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l597_1c17ea01e4_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l597_1c17ea01e4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l597_1c17ea01e4_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(2.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l597_1c17ea01e4_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(3.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_method_1_4cb26eefb5(state, value_5, value_7, value_12, value_17, value_22, value_27)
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
