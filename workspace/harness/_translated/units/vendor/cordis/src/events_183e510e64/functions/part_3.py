# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5 = False
def fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5"
    global _linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_aggregate_30_4d4d040ee5 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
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
                local_t2p_l6_67104717c4_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l5_b0cb50bf84_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("length")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_22 = local_t2p_l6_67104717c4_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_25)
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = "symbol"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_29, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                if value_37:
                    value_39 = _Cell("String")
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(True)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = local_t2p_l4_683efe3e44_3.get()
                            value_46 = _Cell(value_45)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l7_cf2c831fd4_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l7_cf2c831fd4_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell("String")
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(True)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_42, value_44, value_51, value_52, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_38 = value_54
                else:
                    value_55 = "\""
                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l4_683efe3e44_3.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = "\""
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_61, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_57, value_66)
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
                        value_74 = local_t2p_l5_b0cb50bf84_4.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "one or more listeners of event "
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l6_67104717c4_8
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = " failed"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_84, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _roots.keep(_Vector([value_75, value_91], 2))
                        local_t2p_l8_73d7c64049_92 = _roots.bind(_Cell(value_92))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = _roots.keep(local_t2p_l8_73d7c64049_92)
                    value_95 = value_94
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_73, value_96)
                _stmt_stack[-1].append(value_97)
                raise _Thrown("_exception_e18b50ad06c684", value_97, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a = False
def fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a, unit_2e5ff991553d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_e_2fb38a445a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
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
                value_4 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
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
                value_7 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742, unit_a28d0c353178, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1185f68742 = True
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l163_2b47db7f96_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("errors_9737")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l163_2b47db7f96_1.get()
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
                value_11 = local_t2p_l163_2b47db7f96_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l162_8080691cd2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760 = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, local_t2p_l215_d22d0faa12_3) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760, unit_97e3fc1394c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_f78e81b760 = True
    with state._heap.frame(state, (local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, local_t2p_l215_d22d0faa12_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l215_d22d0faa12_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("hook_9632")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l215_d22d0faa12_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l215_d22d0faa12_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l212_c44a312e45_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l213_82c75efeee_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l214_0cab2ba1c0_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_96_e73792875a), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6 = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_97e3fc1394c8, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f25d3cf476a5, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6 = True
    with state._heap.frame(state, (local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("thisArg")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l291_5809a249c8_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = _Cell("hooks")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l292_88a9b18506_10 = value_10
                _roots.scopes[-1].append(local_t2p_l292_88a9b18506_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("name")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l293_f687b2b006_14 = value_14
                _roots.scopes[-1].append(local_t2p_l293_f687b2b006_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("errors")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l294_45012bf809_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l289_4cb4af9464_1.get()
                        local_t2p_l295_2000fa4f39_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l295_2000fa4f39_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "_resolve"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l296_e9b6d1fa5b_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l295_2000fa4f39_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l296_e9b6d1fa5b_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l297_2848b409cc_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l297_2848b409cc_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l297_2848b409cc_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l295_2000fa4f39_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l296_e9b6d1fa5b_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = "emit"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            value_43 = _Cell(value_42)
                            value_44 = local_t2p_l290_3751000242_2.get()
                            value_45 = _Cell(value_44)
                            value_46 = _Vector([value_43, value_45], 2)
                            local_t2p_l298_485020c907_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l298_485020c907_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l299_75376850f1_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l291_5809a249c8_6.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l300_5837fcac6d_57 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_59 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l299_75376850f1_54.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_62, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    local_t2p_l300_5837fcac6d_57.value = value_64
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_60:
                                if value_60.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l301_ffbfeb1fe0_64 = _roots.bind(_Cell(value_60.value))
                                        with _roots.heap.statement_context:
                                            value_66 = None
                                            try:
                                                try:
                                                    def value_68():
                                                        with _roots.heap.statement_context:
                                                            value_69 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_71 = local_t2p_l299_75376850f1_54.get()
                                                                        _stmt_stack[-1].append(value_71)
                                                                        value_72 = _Cell(value_71)
                                                                        _stmt_stack[-1].append(value_72)
                                                                        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_72)
                                                                except _Thrown as value_70:
                                                                    if value_70.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l302_10e8864d93_73 = _roots.bind(_Cell(value_70.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_70:
                                                                value_69 = value_70
                                                            if not isinstance(value_69, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_69):
                                                                        pass
                                                                except BaseException as value_70:
                                                                    value_69 = value_70
                                                            if value_69 is not None:
                                                                raise value_69
                                                    value_68()
                                                except _Thrown as value_67:
                                                    if value_67.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l303_3e82642130_74 = _roots.bind(_Cell(value_67.value))
                                                    else:
                                                        raise
                                            except BaseException as value_67:
                                                value_66 = value_67
                                            if not isinstance(value_66, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_66):
                                                        pass
                                                except BaseException as value_67:
                                                    value_66 = value_67
                                            if value_66 is not None:
                                                raise value_66
                                        _stmt_stack.append([])
                                        try:
                                            value_76 = local_t2p_l301_ffbfeb1fe0_64.get()
                                            _stmt_stack[-1].append(value_76)
                                            raise _Thrown("_exception_e18b50ad06c684", value_76, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_60:
                            value_59 = value_60
                        if not isinstance(value_59, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_59):
                                    pass
                            except BaseException as value_60:
                                value_59 = value_60
                        if value_59 is not None:
                            raise value_59
                    value_77 = local_t2p_l300_5837fcac6d_57.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_79)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l292_88a9b18506_10
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l304_f7bf752b09_82 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_84 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l299_75376850f1_54.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_87, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l304_f7bf752b09_82.value = value_89
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_85:
                                if value_85.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l305_b60955803d_89 = _roots.bind(_Cell(value_85.value))
                                        with _roots.heap.statement_context:
                                            value_91 = None
                                            try:
                                                try:
                                                    def value_93():
                                                        with _roots.heap.statement_context:
                                                            value_94 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_96 = local_t2p_l299_75376850f1_54.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = _Cell(value_96)
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_97)
                                                                except _Thrown as value_95:
                                                                    if value_95.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l306_e215249c92_98 = _roots.bind(_Cell(value_95.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_95:
                                                                value_94 = value_95
                                                            if not isinstance(value_94, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_94):
                                                                        pass
                                                                except BaseException as value_95:
                                                                    value_94 = value_95
                                                            if value_94 is not None:
                                                                raise value_94
                                                    value_93()
                                                except _Thrown as value_92:
                                                    if value_92.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l307_165bfd6498_99 = _roots.bind(_Cell(value_92.value))
                                                    else:
                                                        raise
                                            except BaseException as value_92:
                                                value_91 = value_92
                                            if not isinstance(value_91, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_91):
                                                        pass
                                                except BaseException as value_92:
                                                    value_91 = value_92
                                            if value_91 is not None:
                                                raise value_91
                                        _stmt_stack.append([])
                                        try:
                                            value_101 = local_t2p_l305_b60955803d_89.get()
                                            _stmt_stack[-1].append(value_101)
                                            raise _Thrown("_exception_e18b50ad06c684", value_101, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                    value_102 = local_t2p_l304_f7bf752b09_82.get()
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_104)
            with _roots.heap.statement_context:
                value_106 = local_t2p_l293_f687b2b006_14
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l308_3e54626ab3_107 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_109 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l299_75376850f1_54.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_112, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    local_t2p_l308_3e54626ab3_107.value = value_114
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_110:
                                if value_110.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l309_1a90556cb8_114 = _roots.bind(_Cell(value_110.value))
                                        with _roots.heap.statement_context:
                                            value_116 = None
                                            try:
                                                try:
                                                    def value_118():
                                                        with _roots.heap.statement_context:
                                                            value_119 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_121 = local_t2p_l299_75376850f1_54.get()
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = _Cell(value_121)
                                                                        _stmt_stack[-1].append(value_122)
                                                                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_122)
                                                                except _Thrown as value_120:
                                                                    if value_120.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l310_3975a271aa_123 = _roots.bind(_Cell(value_120.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_120:
                                                                value_119 = value_120
                                                            if not isinstance(value_119, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_119):
                                                                        pass
                                                                except BaseException as value_120:
                                                                    value_119 = value_120
                                                            if value_119 is not None:
                                                                raise value_119
                                                    value_118()
                                                except _Thrown as value_117:
                                                    if value_117.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l311_53ad2dc0e0_124 = _roots.bind(_Cell(value_117.value))
                                                    else:
                                                        raise
                                            except BaseException as value_117:
                                                value_116 = value_117
                                            if not isinstance(value_116, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_116):
                                                        pass
                                                except BaseException as value_117:
                                                    value_116 = value_117
                                            if value_116 is not None:
                                                raise value_116
                                        _stmt_stack.append([])
                                        try:
                                            value_126 = local_t2p_l309_1a90556cb8_114.get()
                                            _stmt_stack[-1].append(value_126)
                                            raise _Thrown("_exception_e18b50ad06c684", value_126, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_110:
                            value_109 = value_110
                        if not isinstance(value_109, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_109):
                                    pass
                            except BaseException as value_110:
                                value_109 = value_110
                        if value_109 is not None:
                            raise value_109
                    value_127 = local_t2p_l308_3e54626ab3_107.get()
                    _stmt_stack[-1].append(value_127)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_129)
            _stmt_stack.append([])
            try:
                value_131 = local_t2p_l299_75376850f1_54.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(3.0)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_132, value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l294_45012bf809_18.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                with _roots.heap.scope_context:
                    try:
                        value_137 = _Vector([], 0)
                        local_t2p_l312_ab6f8b126c_137 = _roots.bind(_Cell(value_137))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = _roots.keep(local_t2p_l312_ab6f8b126c_137)
                    value_140 = value_139
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_143)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_145 = local_t2p_l292_88a9b18506_10
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l313_f74b5ddcdd_149 = _roots.bind(_Cell(value_149))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l313_f74b5ddcdd_149.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(0.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_152, value_153)
                        local_t2p_l314_1c638b37ab_154 = value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_158 = local_t2p_l314_1c638b37ab_154
                                            value_159 = value_158 >= 0.0
                                            value_160 = value_159
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_160:
                                            break
                                        try:
                                            def value_161():
                                                nonlocal local_t2p_l314_1c638b37ab_154
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l313_f74b5ddcdd_149.get()
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = local_t2p_l314_1c638b37ab_154
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_163, value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        local_t2p_l315_124c45f2b1_166 = value_166
                                                        _roots.scopes[-1].append(local_t2p_l315_124c45f2b1_166)
                                                    with _roots.heap.statement_context:
                                                        value_168 = local_t2p_l315_124c45f2b1_166
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = _Cell("removed")
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                                                        if value_173:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_174 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_176 = _Cell("result")
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_176, value_177)
                                                                        _stmt_stack[-1].append(value_178)
                                                                        local_t2p_l316_152145f1e3_178 = _roots.bind(_Cell(value_178))
                                                                    with _roots.heap.statement_context:
                                                                        value_180 = local_t2p_l316_152145f1e3_178.get()
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = _Cell(value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_182 = _Cell("Reflect")
                                                                                _stmt_stack[-1].append(value_182)
                                                                                value_183 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_183)
                                                                                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                                                                                _stmt_stack[-1].append(value_184)
                                                                                local_t2p_l317_421895d534_184 = value_184
                                                                                _roots.scopes[-1].append(local_t2p_l317_421895d534_184)
                                                                            with _roots.heap.statement_context:
                                                                                value_186 = local_t2p_l317_421895d534_184
                                                                                value_187 = _Cell(value_186)
                                                                                _stmt_stack[-1].append(value_187)
                                                                                value_188 = "apply"
                                                                                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = _Cell(value_189)
                                                                                _stmt_stack[-1].append(value_190)
                                                                                value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_187, value_190)
                                                                                _stmt_stack[-1].append(value_191)
                                                                                local_t2p_l318_9016ab678c_191 = value_191
                                                                                _roots.scopes[-1].append(local_t2p_l318_9016ab678c_191)
                                                                            with _roots.heap.statement_context:
                                                                                value_193 = local_t2p_l317_421895d534_184
                                                                                value_194 = _Cell(value_193)
                                                                                _stmt_stack[-1].append(value_194)
                                                                                value_195 = local_t2p_l318_9016ab678c_191
                                                                                value_196 = _Cell(value_195)
                                                                                _stmt_stack[-1].append(value_196)
                                                                                value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_194, value_196)
                                                                                _stmt_stack[-1].append(value_197)
                                                                                local_t2p_l319_55f9447d0a_197 = value_197
                                                                                _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_197)
                                                                            value_199 = local_t2p_l319_55f9447d0a_197
                                                                            value_200 = _Cell(value_199)
                                                                            _stmt_stack[-1].append(value_200)
                                                                            value_201 = local_t2p_l317_421895d534_184
                                                                            value_202 = _Cell(value_201)
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = local_t2p_l318_9016ab678c_191
                                                                            value_204 = _Cell(value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_205 = local_t2p_l315_124c45f2b1_166
                                                                                    value_206 = _Cell(value_205)
                                                                                    _stmt_stack[-1].append(value_206)
                                                                                    value_207 = _Cell("callback")
                                                                                    _stmt_stack[-1].append(value_207)
                                                                                    value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_206, value_207)
                                                                                    _stmt_stack[-1].append(value_208)
                                                                                    value_209 = _Cell(value_208)
                                                                                    _stmt_stack[-1].append(value_209)
                                                                                    value_210 = local_t2p_l291_5809a249c8_6.get()
                                                                                    _stmt_stack[-1].append(value_210)
                                                                                    value_211 = _Cell(value_210)
                                                                                    _stmt_stack[-1].append(value_211)
                                                                                    value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = _Cell(value_212)
                                                                                    _stmt_stack[-1].append(value_213)
                                                                                    value_214 = local_t2p_l290_3751000242_2.get()
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = _Cell(value_214)
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = _roots.keep(_Vector([value_209, value_213, value_215], 3))
                                                                                    local_t2p_l320_011cf9de93_216 = _roots.bind(_Cell(value_216))
                                                                                value_218 = _roots.keep(local_t2p_l320_011cf9de93_216)
                                                                                value_219 = value_218
                                                                            value_220 = _Cell(value_219)
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_200, value_202, value_204, value_220)
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = value_221
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_223)
                                                                    with _roots.heap.statement_context:
                                                                        value_225 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                        _stmt_stack[-1].append(value_225)
                                                                        value_226 = _Cell(value_225)
                                                                        _stmt_stack[-1].append(value_226)
                                                                        value_227 = _Cell("isObject")
                                                                        _stmt_stack[-1].append(value_227)
                                                                        value_228 = _Cell("isObject")
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_226, value_227, value_228)
                                                                        _stmt_stack[-1].append(value_229)
                                                                        value_230 = _Cell(value_229)
                                                                        _stmt_stack[-1].append(value_230)
                                                                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_231)
                                                                        value_232 = _Cell(value_231)
                                                                        _stmt_stack[-1].append(value_232)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_233 = local_t2p_l316_152145f1e3_178.get()
                                                                                _stmt_stack[-1].append(value_233)
                                                                                value_234 = _Cell(value_233)
                                                                                _stmt_stack[-1].append(value_234)
                                                                                value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234)
                                                                                _stmt_stack[-1].append(value_235)
                                                                                value_236 = _Cell(value_235)
                                                                                _stmt_stack[-1].append(value_236)
                                                                                value_237 = _roots.keep(_Vector([value_236], 1))
                                                                                local_t2p_l321_fbd27d887b_237 = _roots.bind(_Cell(value_237))
                                                                            value_239 = _roots.keep(local_t2p_l321_fbd27d887b_237)
                                                                            value_240 = value_239
                                                                        value_241 = _Cell(value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        value_242 = _Cell("isObject")
                                                                        _stmt_stack[-1].append(value_242)
                                                                        value_243 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_243)
                                                                        value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_230, value_232, value_241, value_242, value_243)
                                                                        _stmt_stack[-1].append(value_244)
                                                                        value_245 = _Cell(value_244)
                                                                        _stmt_stack[-1].append(value_245)
                                                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_245)
                                                                        if value_246:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_247():
                                                                                            nonlocal local_t2p_l314_1c638b37ab_154
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_248 = _Cell("Promise")
                                                                                                    _stmt_stack[-1].append(value_248)
                                                                                                    value_249 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_249)
                                                                                                    value_250 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_248, value_249)
                                                                                                    _stmt_stack[-1].append(value_250)
                                                                                                    local_t2p_l322_de35ee4485_250 = value_250
                                                                                                    _roots.scopes[-1].append(local_t2p_l322_de35ee4485_250)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_252 = local_t2p_l322_de35ee4485_250
                                                                                                    value_253 = _Cell(value_252)
                                                                                                    _stmt_stack[-1].append(value_253)
                                                                                                    value_254 = "resolve"
                                                                                                    value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                                                                                                    _stmt_stack[-1].append(value_255)
                                                                                                    value_256 = _Cell(value_255)
                                                                                                    _stmt_stack[-1].append(value_256)
                                                                                                    value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_253, value_256)
                                                                                                    _stmt_stack[-1].append(value_257)
                                                                                                    local_t2p_l323_ed570822ba_257 = value_257
                                                                                                    _roots.scopes[-1].append(local_t2p_l323_ed570822ba_257)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_259 = local_t2p_l322_de35ee4485_250
                                                                                                    value_260 = _Cell(value_259)
                                                                                                    _stmt_stack[-1].append(value_260)
                                                                                                    value_261 = local_t2p_l323_ed570822ba_257
                                                                                                    value_262 = _Cell(value_261)
                                                                                                    _stmt_stack[-1].append(value_262)
                                                                                                    value_263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_260, value_262)
                                                                                                    _stmt_stack[-1].append(value_263)
                                                                                                    local_t2p_l324_b4cf9a5979_263 = value_263
                                                                                                    _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_263)
                                                                                                value_265 = local_t2p_l324_b4cf9a5979_263
                                                                                                value_266 = _Cell(value_265)
                                                                                                _stmt_stack[-1].append(value_266)
                                                                                                value_267 = local_t2p_l322_de35ee4485_250
                                                                                                value_268 = _Cell(value_267)
                                                                                                _stmt_stack[-1].append(value_268)
                                                                                                value_269 = local_t2p_l323_ed570822ba_257
                                                                                                value_270 = _Cell(value_269)
                                                                                                _stmt_stack[-1].append(value_270)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_271 = local_t2p_l316_152145f1e3_178.get()
                                                                                                        _stmt_stack[-1].append(value_271)
                                                                                                        value_272 = _Cell(value_271)
                                                                                                        _stmt_stack[-1].append(value_272)
                                                                                                        value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                                                                                        _stmt_stack[-1].append(value_273)
                                                                                                        value_274 = _Cell(value_273)
                                                                                                        _stmt_stack[-1].append(value_274)
                                                                                                        value_275 = _roots.keep(_Vector([value_274], 1))
                                                                                                        local_t2p_l325_70cef00322_275 = _roots.bind(_Cell(value_275))
                                                                                                    value_277 = _roots.keep(local_t2p_l325_70cef00322_275)
                                                                                                    value_278 = value_277
                                                                                                value_279 = _Cell(value_278)
                                                                                                _stmt_stack[-1].append(value_279)
                                                                                                value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_266, value_268, value_270, value_279)
                                                                                                _stmt_stack[-1].append(value_280)
                                                                                                value_281 = value_280
                                                                                            return value_281
                                                                                        value_282 = _roots.keep(value_247())
                                                                                        local_t2p_l326_c078a6d1d4_282 = value_282
                                                                                        _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_282)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_284 = local_t2p_l326_c078a6d1d4_282
                                                                                        value_285 = _Cell(value_284)
                                                                                        _stmt_stack[-1].append(value_285)
                                                                                        value_286 = "catch"
                                                                                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                                                                        _stmt_stack[-1].append(value_287)
                                                                                        value_288 = _Cell(value_287)
                                                                                        _stmt_stack[-1].append(value_288)
                                                                                        value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_285, value_288)
                                                                                        _stmt_stack[-1].append(value_289)
                                                                                        local_t2p_l327_e6eb69a503_289 = value_289
                                                                                        _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_289)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_291 = local_t2p_l326_c078a6d1d4_282
                                                                                        value_292 = _Cell(value_291)
                                                                                        _stmt_stack[-1].append(value_292)
                                                                                        value_293 = local_t2p_l327_e6eb69a503_289
                                                                                        value_294 = _Cell(value_293)
                                                                                        _stmt_stack[-1].append(value_294)
                                                                                        value_295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_292, value_294)
                                                                                        _stmt_stack[-1].append(value_295)
                                                                                        local_t2p_l328_670452ffce_295 = value_295
                                                                                        _roots.scopes[-1].append(local_t2p_l328_670452ffce_295)
                                                                                    value_297 = local_t2p_l328_670452ffce_295
                                                                                    value_298 = _Cell(value_297)
                                                                                    _stmt_stack[-1].append(value_298)
                                                                                    value_299 = local_t2p_l326_c078a6d1d4_282
                                                                                    value_300 = _Cell(value_299)
                                                                                    _stmt_stack[-1].append(value_300)
                                                                                    value_301 = local_t2p_l327_e6eb69a503_289
                                                                                    value_302 = _Cell(value_301)
                                                                                    _stmt_stack[-1].append(value_302)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_303 = _Cell("")
                                                                                            _stmt_stack[-1].append(value_303)
                                                                                            value_304 = _Cell(1.0)
                                                                                            _stmt_stack[-1].append(value_304)
                                                                                            value_305 = _Cell("")
                                                                                            _stmt_stack[-1].append(value_305)
                                                                                            value_306 = _Cell(False)
                                                                                            _stmt_stack[-1].append(value_306)
                                                                                            value_307 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_307)
                                                                                            value_308 = local_t2p_l288_8122bdc4d3_0.get()
                                                                                            _stmt_stack[-1].append(value_308)
                                                                                            value_309 = _Cell(value_308)
                                                                                            _stmt_stack[-1].append(value_309)
                                                                                            value_310 = local_t2p_l315_124c45f2b1_166
                                                                                            value_311 = _Cell(value_310)
                                                                                            _stmt_stack[-1].append(value_311)
                                                                                            def value_312(capture0, capture1):
                                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                                    return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                                def clone():
                                                                                                    value_313 = capture0.get()
                                                                                                    value_314 = _Cell(value_313)
                                                                                                    value_315 = capture1.get()
                                                                                                    value_316 = _storage._copy_e18b50ad06c684(value_315, True)
                                                                                                    value_317 = _Cell(value_316)
                                                                                                    return value_312(value_314, value_317)
                                                                                                return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_call_106_a3c0c0ee9c), (state, capture0, capture1,))
                                                                                            value_318 = _roots.keep(value_312(value_309, value_311))
                                                                                            value_319 = _Cell(value_318)
                                                                                            _stmt_stack[-1].append(value_319)
                                                                                            value_320 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_303, value_304, value_305, value_306, value_307, value_319)
                                                                                            _stmt_stack[-1].append(value_320)
                                                                                            value_321 = _Cell(value_320)
                                                                                            _stmt_stack[-1].append(value_321)
                                                                                            value_322 = _roots.keep(_Vector([value_321], 1))
                                                                                            local_t2p_l329_66e44cccec_322 = _roots.bind(_Cell(value_322))
                                                                                        value_324 = _roots.keep(local_t2p_l329_66e44cccec_322)
                                                                                        value_325 = value_324
                                                                                    value_326 = _Cell(value_325)
                                                                                    _stmt_stack[-1].append(value_326)
                                                                                    value_327 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_298, value_300, value_302, value_326)
                                                                                    _stmt_stack[-1].append(value_327)
                                                                                    value_328 = value_327
                                                                        else:
                                                                            pass
                                                            except _Thrown as value_175:
                                                                if value_175.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l330_a7a556d2e6_328 = _roots.bind(_Cell(value_175.value))
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_330 = local_t2p_l294_45012bf809_18.get()
                                                                                    _stmt_stack[-1].append(value_330)
                                                                                    value_331 = _Cell(value_330)
                                                                                    _stmt_stack[-1].append(value_331)
                                                                                    value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                                                                                    _stmt_stack[-1].append(value_332)
                                                                                    local_t2p_l331_04a0b96ad3_332 = value_332
                                                                                    _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_332)
                                                                                with _roots.heap.statement_context:
                                                                                    value_334 = local_t2p_l331_04a0b96ad3_332
                                                                                    value_335 = _Cell(value_334)
                                                                                    _stmt_stack[-1].append(value_335)
                                                                                    value_336 = "push"
                                                                                    value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                                                                                    _stmt_stack[-1].append(value_337)
                                                                                    value_338 = _Cell(value_337)
                                                                                    _stmt_stack[-1].append(value_338)
                                                                                    value_339 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_335, value_338)
                                                                                    _stmt_stack[-1].append(value_339)
                                                                                    local_t2p_l332_2e8e5cea2c_339 = value_339
                                                                                    _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_339)
                                                                                with _roots.heap.statement_context:
                                                                                    value_341 = local_t2p_l331_04a0b96ad3_332
                                                                                    value_342 = _Cell(value_341)
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = local_t2p_l332_2e8e5cea2c_339
                                                                                    value_344 = _Cell(value_343)
                                                                                    _stmt_stack[-1].append(value_344)
                                                                                    value_345 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_342, value_344)
                                                                                    _stmt_stack[-1].append(value_345)
                                                                                    local_t2p_l333_c4a0bbdee7_345 = value_345
                                                                                    _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_345)
                                                                                value_347 = local_t2p_l333_c4a0bbdee7_345
                                                                                value_348 = _Cell(value_347)
                                                                                _stmt_stack[-1].append(value_348)
                                                                                value_349 = local_t2p_l331_04a0b96ad3_332
                                                                                value_350 = _Cell(value_349)
                                                                                _stmt_stack[-1].append(value_350)
                                                                                value_351 = local_t2p_l332_2e8e5cea2c_339
                                                                                value_352 = _Cell(value_351)
                                                                                _stmt_stack[-1].append(value_352)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_353 = local_t2p_l330_a7a556d2e6_328.get()
                                                                                        value_354 = _Cell(value_353)
                                                                                        value_355 = _Vector([value_354], 1)
                                                                                        local_t2p_l334_b526001ead_355 = _roots.bind(_Cell(value_355))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_357 = _roots.keep(local_t2p_l334_b526001ead_355)
                                                                                    value_358 = value_357
                                                                                value_359 = _Cell(value_358)
                                                                                _stmt_stack[-1].append(value_359)
                                                                                value_360 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_348, value_350, value_352, value_359)
                                                                                _stmt_stack[-1].append(value_360)
                                                                                value_361 = value_360
                                                                else:
                                                                    raise
                                                        except BaseException as value_175:
                                                            value_174 = value_175
                                                        if not isinstance(value_174, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_174):
                                                                    pass
                                                            except BaseException as value_175:
                                                                value_174 = value_175
                                                        if value_174 is not None:
                                                            raise value_174
                                            value_161()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_362():
                                                nonlocal local_t2p_l314_1c638b37ab_154
                                                _stmt_stack.append([])
                                                try:
                                                    value_363 = local_t2p_l313_f74b5ddcdd_149.get()
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = _Cell(value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = local_t2p_l314_1c638b37ab_154
                                                    value_366 = value_365 + 1.0
                                                    value_367 = _Cell(value_366)
                                                    _stmt_stack[-1].append(value_367)
                                                    value_368 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_364, value_367)
                                                    local_t2p_l314_1c638b37ab_154 = value_368
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_362()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_157:
                                if value_157.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l335_a902c26e78_368 = _roots.bind(_Cell(value_157.value))
                                        with _roots.heap.statement_context:
                                            value_370 = None
                                            try:
                                                try:
                                                    def value_372():
                                                        nonlocal local_t2p_l314_1c638b37ab_154
                                                        with _roots.heap.statement_context:
                                                            value_373 = local_t2p_l313_f74b5ddcdd_149.get()
                                                            _stmt_stack[-1].append(value_373)
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_374)
                                                    value_372()
                                                except _Thrown as value_371:
                                                    if value_371.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l336_38fbb941ca_375 = _roots.bind(_Cell(value_371.value))
                                                    else:
                                                        raise
                                            except BaseException as value_371:
                                                value_370 = value_371
                                            if not isinstance(value_370, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_370):
                                                        pass
                                                except BaseException as value_371:
                                                    value_370 = value_371
                                            if value_370 is not None:
                                                raise value_370
                                        _stmt_stack.append([])
                                        try:
                                            value_377 = local_t2p_l335_a902c26e78_368.get()
                                            _stmt_stack[-1].append(value_377)
                                            raise _Thrown("_exception_e18b50ad06c684", value_377, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_157:
                            value_156 = value_157
                        if not isinstance(value_156, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_156):
                                    _stmt_stack.append([])
                                    try:
                                        value_378 = local_t2p_l313_f74b5ddcdd_149.get()
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _Cell(value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_379)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_157:
                                value_156 = value_157
                        if value_156 is not None:
                            raise value_156
            _stmt_stack.append([])
            try:
                value_381 = _Cell("vendor_cordis_src_events_ts:307")
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell("aggregate")
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(2.0)
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell("")
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(True)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(True)
                _stmt_stack[-1].append(value_386)
                def value_387():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_387()
                    return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6), (state, ))
                value_388 = _roots.keep(value_387())
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_381, value_382, value_383, value_384, value_385, value_386, value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_394 = local_t2p_l293_f687b2b006_14
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l294_45012bf809_18.get()
                        _stmt_stack[-1].append(value_398)
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = _roots.keep(_Vector([value_397, value_401], 2))
                        local_t2p_l337_e2a8cb9c5b_402 = _roots.bind(_Cell(value_402))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_404 = _roots.keep(local_t2p_l337_e2a8cb9c5b_402)
                    value_405 = value_404
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell("aggregate")
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(True)
                _stmt_stack[-1].append(value_408)
                value_409 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_391, value_393, value_406, value_407, value_408)
                _stmt_stack[-1].append(value_409)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_410)
                raise _Return(value_410)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_5c6499c688 = True
    with state._heap.frame(state, (local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l342_b343c6b969_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164(state, local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a91324b164 = True
    with state._heap.frame(state, (local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l373_fd1ef3ff75_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("hook_11121")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("hook")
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
                value_9 = local_t2p_l373_fd1ef3ff75_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l372_e9c71ca793_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_ce2de8fbfe), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1, unit_a28d0c353178, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_b1fb071eb1 = True
    with state._heap.frame(state, (local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l381_1f63369ed3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("hook_11121")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("hook")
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
                value_9 = local_t2p_l381_1f63369ed3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l380_2a14d53fa9_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_async_11_c1e786ee61), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7, unit_97e3fc1394c8, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7 = True
    with state._heap.frame(state, (local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l397_42544d1d8d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l397_42544d1d8d_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l398_6356d2a8f4_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l398_6356d2a8f4_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l398_6356d2a8f4_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_resolve"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l399_3667e9a70a_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l399_3667e9a70a_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l398_6356d2a8f4_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l399_3667e9a70a_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l400_502dc902b0_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l400_502dc902b0_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l400_502dc902b0_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l398_6356d2a8f4_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l399_3667e9a70a_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = "serial"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l397_42544d1d8d_1.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("args_11032")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_30, value_35], 2))
                            local_t2p_l401_708029a851_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l401_708029a851_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l397_42544d1d8d_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l396_9ca710b6bd_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0):
                    def invoke(argument1):
                        return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c(state, capture0, _Cell(argument1))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        return value_49(value_51)
                    return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_11_08ff51738c), (state, capture0,))
                value_52 = _roots.keep(value_49(value_48))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_53)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3 = False
def fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, local_t2p_l488_78b76163f2_3, local_t2p_l489_42336b02b8_4, local_t2p_l490_58e23165ad_5, local_t2p_l491_126243e8fb_6, local_t2p_l492_e3178678e3_7, local_t2p_l493_fa8f39ed4f_8, local_t2p_l494_ab787e6efb_9, local_t2p_l495_67f356c5ec_10):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3, unit_0dd3dce74113
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_123_360c476ad3 = True
    with state._heap.frame(state, (local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2, local_t2p_l488_78b76163f2_3, local_t2p_l489_42336b02b8_4, local_t2p_l490_58e23165ad_5, local_t2p_l491_126243e8fb_6, local_t2p_l492_e3178678e3_7, local_t2p_l493_fa8f39ed4f_8, local_t2p_l494_ab787e6efb_9, local_t2p_l495_67f356c5ec_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l485_5c45851d91_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l486_cac44bebe9_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l487_b0a398fc1c_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l488_78b76163f2_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l489_42336b02b8_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l490_58e23165ad_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l491_126243e8fb_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l495_67f356c5ec_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l492_e3178678e3_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l493_fa8f39ed4f_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_fn_12375_7b98c59eb8(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d = False
def fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d, unit_1b02ac5f846c, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_122_e7b435439d = True
    with state._heap.frame(state, (local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l522_60f1e343f3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l523_dc52ff6926_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l524_fe15ee999e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_method_1_e985081f1d(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a = False
def fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4, local_t2p_l580_2e3b90f1e5_5):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a, unit_340e9d87ecfb, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_method_1_e4ee761f6a = True
    with state._heap.frame(state, (local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3, local_t2p_l579_5663c96628_4, local_t2p_l580_2e3b90f1e5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("method")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l581_a21ccbd132_9 = value_9
                _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l581_a21ccbd132_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l580_2e3b90f1e5_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("prepend")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    value_20 = "unshift"
                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                    _stmt_stack[-1].append(value_21)
                    value_19 = value_21
                else:
                    value_22 = "push"
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                    _stmt_stack[-1].append(value_23)
                    value_19 = value_23
                value_24 = _Cell(value_19)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = local_t2p_l576_40d0b7954d_1.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("ctx")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("fiber")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l582_9d7e92cd4c_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l582_9d7e92cd4c_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "effect"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l583_86a49d153c_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l583_86a49d153c_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l582_9d7e92cd4c_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l583_86a49d153c_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l584_57f02854f9_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l584_57f02854f9_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l584_57f02854f9_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l582_9d7e92cd4c_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l583_86a49d153c_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = _Cell("")
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(0.0)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l575_47f4bb310b_0.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l576_40d0b7954d_1.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l578_3cf192e1e4_3.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l579_5663c96628_4.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l580_2e3b90f1e5_5.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l581_a21ccbd132_9
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            def value_70(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke(argument6, argument7, argument8, argument9):
                                    return unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                def clone():
                                    value_71 = capture0.get()
                                    value_72 = _Cell(value_71)
                                    value_73 = capture1.get()
                                    value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                                    value_75 = _Cell(value_74)
                                    value_76 = capture2.get()
                                    value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                                    value_78 = _Cell(value_77)
                                    value_79 = capture3.get()
                                    value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                                    value_81 = _Cell(value_80)
                                    value_82 = capture4.get()
                                    value_83 = _storage._copy_e18b50ad06c684(value_82, True)
                                    value_84 = _Cell(value_83)
                                    value_85 = capture5.get()
                                    value_86 = _Cell(value_85)
                                    return value_70(value_72, value_75, value_78, value_81, value_84, value_86)
                                return _Function(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334, invoke, clone, state._function_code(unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_call_129_00ddba9334), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_87 = _roots.keep(value_70(value_59, value_61, value_63, value_65, value_67, value_69))
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_53, value_54, value_55, value_56, value_57, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l577_ad277bd12b_2.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _roots.keep(_Vector([value_90, value_92], 2))
                            local_t2p_l585_ac66cdd81c_93 = _roots.bind(_Cell(value_93))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l585_ac66cdd81c_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
                _roots.operands[0].append(value_99)
                return value_99
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_100)
                return value_100
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe = False
def fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe, unit_ae8ac099c20e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_131_a525ca6dfe = True
    with state._heap.frame(state, (local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l606_548bfca67e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l607_d1388aeabe_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l608_0813a5c274_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l608_0813a5c274_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_method_1_d4be180f98(state, value_5, value_7, value_12, value_17)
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
