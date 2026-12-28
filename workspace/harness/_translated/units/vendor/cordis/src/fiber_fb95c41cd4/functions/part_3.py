# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf, unit_5f1acd6a945c, unit_adc6ddd27694, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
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
                value_4 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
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
                value_7 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_2b7c952f3d = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_12_2b7c952f3d(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_12_2b7c952f3d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_2b7c952f3d, unit_4d89f1d7a209, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_2b7c952f3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_2b7c952f3d = True
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("fiber")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l210_0f00f135c2_5 = value_5
                _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l210_0f00f135c2_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l209_724b6680cc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l211_804722c2e7_11 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l211_804722c2e7_11
                            value_14 = value_13
                            if not value_13:
                                value_15 = local_t2p_l210_0f00f135c2_5
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l210_0f00f135c2_5
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell("parent")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("fiber")
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_18, value_28)
                                value_30 = not (value_29)
                                value_31 = value_30
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_31,))
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_33)
                                value_14 = value_34
                            value_35 = value_14
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            try:
                                local_t2p_l211_804722c2e7_11 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l210_0f00f135c2_5
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell("runtime")
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_39, value_40)
                                        _stmt_stack[-1].append(value_41)
                                        local_t2p_l212_c44a312e45_41 = value_41
                                        _roots.scopes[-1].append(local_t2p_l212_c44a312e45_41)
                                    value_43 = local_t2p_l212_c44a312e45_41
                                    value_44 = value_43.tag
                                    value_45 = value_44 == 0
                                    value_46 = value_45
                                    if not value_45:
                                        value_47 = local_t2p_l212_c44a312e45_41
                                        value_48 = value_47.tag
                                        value_49 = value_48 == 1
                                        value_46 = value_49
                                    if value_46:
                                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_51)
                                        value_50 = value_51
                                    else:
                                        value_52 = local_t2p_l212_c44a312e45_41
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell("name")
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_53, value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_50 = value_55
                                    value_56 = _roots.keep(value_50)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_57)
                                if value_58:
                                    with _roots.heap.statement_context:
                                        value_59 = local_t2p_l210_0f00f135c2_5
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell("runtime")
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_62, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("name")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_65, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        _roots.operands[0].append(value_67)
                                        return value_67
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
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_68 = local_t2p_l210_0f00f135c2_5
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("parent")
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_71, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell("fiber")
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_74, value_75)
                                            _stmt_stack[-1].append(value_76)
                                            local_t2p_l213_82c75efeee_76 = value_76
                                            _roots.scopes[-1].append(local_t2p_l213_82c75efeee_76)
                                        with _roots.heap.statement_context:
                                            value_78 = local_t2p_l210_0f00f135c2_5
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = local_t2p_l213_82c75efeee_76
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_79, value_81)
                                        value_83 = local_t2p_l213_82c75efeee_76
                                        value_84 = value_83
                                    value_85 = _roots.keep(value_84)
                            except (_Return, _Thrown) as _stmt_error:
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
                            pass
                        except _Break:
                            break
                        try:
                            pass
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_86 = "root"
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_86,))
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, local_t2p_l301_ffbfeb1fe0_3, local_t2p_l302_10e8864d93_4, local_t2p_l303_3e82642130_5, local_t2p_l304_f7bf752b09_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033, unit_4d00454b338b, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033 = True
    with state._heap.frame(state, (local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, local_t2p_l301_ffbfeb1fe0_3, local_t2p_l302_10e8864d93_4, local_t2p_l303_3e82642130_5, local_t2p_l304_f7bf752b09_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l304_f7bf752b09_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l302_10e8864d93_4.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l305_b60955803d_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l305_b60955803d_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l305_b60955803d_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "next"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l306_e215249c92_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l306_e215249c92_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l305_b60955803d_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l306_e215249c92_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l307_165bfd6498_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l307_165bfd6498_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l307_165bfd6498_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l305_b60955803d_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l306_e215249c92_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = _Vector([], 0)
                            local_t2p_l308_3e54626ab3_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l308_3e54626ab3_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_28, value_30, value_32, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l304_f7bf752b09_6.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l298_485020c907_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l299_75376850f1_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l300_5837fcac6d_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l301_ffbfeb1fe0_3.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l302_10e8864d93_4.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l303_3e82642130_5.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_142_64d3e719cc(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _storage._copy_1aae260824799b(value_57, True)
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture2.get()
                        value_63 = _storage._copy_1aae260824799b(value_62, True)
                        value_64 = _Cell(value_63)
                        value_65 = capture3.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture4.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture5.get()
                        value_70 = _Cell(value_69)
                        return value_56(value_59, value_61, value_64, value_66, value_68, value_70)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_142_64d3e719cc, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_142_64d3e719cc), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_71 = _roots.keep(value_56(value_45, value_47, value_49, value_51, value_53, value_55))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f(state, local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f, unit_5af20307eeeb, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1313_dac618db4f = True
    with state._heap.frame(state, (local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l451_be64301109_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l452_bb5b1c697e_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l453_89415d9cf4_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_method_13_4207b8148d(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17125__da1f559b3d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_17125__da1f559b3d(state, local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, local_t2p_l568_4d938ee070_3, local_t2p_l569_e4066fede4_4, local_t2p_l570_031a6232cd_5, local_t2p_l571_1d9b267f7c_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_17125__da1f559b3d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17125__da1f559b3d, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17125__da1f559b3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17125__da1f559b3d = True
    with state._heap.frame(state, (local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, local_t2p_l568_4d938ee070_3, local_t2p_l569_e4066fede4_4, local_t2p_l570_031a6232cd_5, local_t2p_l571_1d9b267f7c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l568_4d938ee070_3.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell("setupBarrier")
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, value_10)
                            _stmt_stack[-1].append(value_11)
                            local_t2p_l572_9c6a68fa26_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l572_9c6a68fa26_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_13 = local_t2p_l572_9c6a68fa26_11
                        value_14 = value_13.tag
                        value_15 = value_14 == 0
                        value_16 = value_15
                        if not value_15:
                            value_17 = local_t2p_l572_9c6a68fa26_11
                            value_18 = value_17.tag
                            value_19 = value_18 == 1
                            value_16 = value_19
                        if value_16:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = _Cell("Promise")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(True)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_25 = _Cell("")
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_26)
                                            value_27 = _Cell("")
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = _Cell(False)
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(True)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = local_t2p_l565_579a05e406_0.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _Cell(value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = local_t2p_l566_9f1d9cc683_1.get()
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = local_t2p_l567_87123bd059_2.get()
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell(value_34)
                                            _stmt_stack[-1].append(value_35)
                                            def value_36(capture0, capture1, capture2):
                                                def invoke(argument3, argument4, argument5, argument6):
                                                    return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                def clone():
                                                    value_37 = capture0.get()
                                                    value_38 = _Cell(value_37)
                                                    value_39 = capture1.get()
                                                    value_40 = _Cell(value_39)
                                                    value_41 = capture2.get()
                                                    value_42 = _Cell(value_41)
                                                    return value_36(value_38, value_40, value_42)
                                                return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c), (state, capture0, capture1, capture2,))
                                            value_43 = _roots.keep(value_36(value_31, value_33, value_35))
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSourceCallable_69130____6efd203900(state, value_25, value_26, value_27, value_28, value_29, value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _roots.keep(_Vector([value_46], 1))
                                            local_t2p_l573_faea95a5e7_47 = _roots.bind(_Cell(value_47))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_49 = _roots.keep(local_t2p_l573_faea95a5e7_47)
                                        value_50 = value_49
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_24, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l574_0796ad2be3_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l574_0796ad2be3_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l568_4d938ee070_3.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l574_0796ad2be3_52
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_59 = local_t2p_l574_0796ad2be3_52
                                value_60 = value_59
                            value_20 = value_60
                        else:
                            value_61 = local_t2p_l572_9c6a68fa26_11
                            value_20 = value_61
                        value_62 = _roots.keep(value_20)
                    value_63 = _roots.keep(value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l568_4d938ee070_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30 = True
    with state._heap.frame(state, (local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l609_8eb6f84026_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l607_d1388aeabe_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l610_8fcb7e5587_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l610_8fcb7e5587_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("dispose")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l609_8eb6f84026_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l607_d1388aeabe_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l608_0813a5c274_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        return value_28(value_30, value_32)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070), (state, capture0, capture1,))
                value_33 = _roots.keep(value_28(value_25, value_27))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e(state, local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e = True
    with state._heap.frame(state, (local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l613_d8b1291d46_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l611_023b6f0a0f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l612_762577214f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_174_e4319f6d30), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe(state, local_t2p_l809_89e6ac0d34_0, local_t2p_l810_81e3dd0f30_1, local_t2p_l811_dbc73851c1_2, local_t2p_l812_8be75d12a9_3, local_t2p_l813_c80be2be52_4, local_t2p_l814_96e50a172b_5, local_t2p_l815_2b5c5f8886_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe = True
    with state._heap.frame(state, (local_t2p_l809_89e6ac0d34_0, local_t2p_l810_81e3dd0f30_1, local_t2p_l811_dbc73851c1_2, local_t2p_l812_8be75d12a9_3, local_t2p_l813_c80be2be52_4, local_t2p_l814_96e50a172b_5, local_t2p_l815_2b5c5f8886_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l811_dbc73851c1_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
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
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_21)
                        return value_21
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l811_dbc73851c1_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l816_7a38bb7514_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l816_7a38bb7514_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = "epoch"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                        local_t2p_l817_3c945fe32a_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l817_3c945fe32a_27)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_29 = False
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_29,))
                            local_t2p_l818_9c61db4393_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l818_9c61db4393_30)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l816_7a38bb7514_24
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l817_3c945fe32a_27
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l818_9c61db4393_30
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_33, value_35, value_37, value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = local_t2p_l818_9c61db4393_30
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l812_8be75d12a9_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l810_81e3dd0f30_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _roots.keep(_Vector([value_52], 1))
                        local_t2p_l819_ac1b72ef0e_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l819_ac1b72ef0e_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_46, value_48, value_57, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                _roots.operands[0].append(value_60)
                return value_60
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_61)
                return value_61
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_1982_1787e8d75e(state, local_t2p_l820_155c17c366_0, local_t2p_l821_1fd1a58e33_1, local_t2p_l822_2e65f76d5d_2, local_t2p_l823_f61a35aebc_3, local_t2p_l824_24222d541b_4, local_t2p_l825_ee2860b1a6_5, local_t2p_l826_eb84f48600_6, local_t2p_l827_cb9fe9de61_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1982_1787e8d75e"
    with state._heap.frame(state, (local_t2p_l820_155c17c366_0, local_t2p_l821_1fd1a58e33_1, local_t2p_l822_2e65f76d5d_2, local_t2p_l823_f61a35aebc_3, local_t2p_l824_24222d541b_4, local_t2p_l825_ee2860b1a6_5, local_t2p_l826_eb84f48600_6, local_t2p_l827_cb9fe9de61_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l820_155c17c366_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l821_1fd1a58e33_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l822_2e65f76d5d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l823_f61a35aebc_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l827_cb9fe9de61_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l824_24222d541b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l825_ee2860b1a6_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_vendor_cordis_src_fiber_ts_t2p_fn_19827__a624325ffe(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_028a960102 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_199_028a960102(state, local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_199_028a960102"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_028a960102, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_028a960102:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_028a960102 = True
    with state._heap.frame(state, (local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l831_ccd751c3fb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b(state, local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2171_069254898b = True
    with state._heap.frame(state, (local_t2p_l1095_baf5403672_0, local_t2p_l1096_5d05e007d6_1, local_t2p_l1097_e0f447ecb2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1095_baf5403672_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1096_5d05e007d6_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_method_21_0bd1d6e359(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd(state, local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd = True
    with state._heap.frame(state, (local_t2p_l1147_0f0441cc3f_0, local_t2p_l1148_47a2de92d5_1, local_t2p_l1149_9821e3a5c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1148_47a2de92d5_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("ctx")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("fiber")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1150_5c304d2740_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1150_5c304d2740_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = "config"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        local_t2p_l1151_df4acaaa09_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1151_df4acaaa09_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = local_t2p_l1149_9821e3a5c3_2.get()
                            local_t2p_l1152_98e9b8f484_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1152_98e9b8f484_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l1150_5c304d2740_10
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1151_df4acaaa09_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l1152_98e9b8f484_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_18, value_20, value_22, value_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l1152_98e9b8f484_15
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l1148_47a2de92d5_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("ctx")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("fiber")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1153_6cd3bb7472_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = "_configRevision"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_36,))
                        local_t2p_l1154_e0e91b4285_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l1154_e0e91b4285_37)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1153_6cd3bb7472_34
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1154_e0e91b4285_37
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_40, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumeric_155029____00457d7502(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l1155_4e1c5f6b6a_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l1155_4e1c5f6b6a_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l1155_4e1c5f6b6a_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(1.0)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNumericStep_156224____fcf68778c1(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l1156_b2736ff5fa_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1156_b2736ff5fa_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l1153_6cd3bb7472_34
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l1154_e0e91b4285_37
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l1156_b2736ff5fa_50
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_53, value_55, value_57, value_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l1155_4e1c5f6b6a_45
                    value_61 = value_60
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f35d221bdf = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_f35d221bdf(state, local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_f35d221bdf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f35d221bdf, unit_11ed6c08da3e, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f35d221bdf:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f35d221bdf = True
    with state._heap.frame(state, (local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1233_02930c609c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1233_02930c609c_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1232_a20fc405fc_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_fd28ad644d(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_fd28ad644d, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_fd28ad644d), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1233_02930c609c_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1232_a20fc405fc_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_068337044a(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_068337044a, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_068337044a), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209(state, local_t2p_l1276_43936b19d9_0, local_t2p_l1277_94638e1996_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209, unit_11ed6c08da3e, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209 = True
    with state._heap.frame(state, (local_t2p_l1276_43936b19d9_0, local_t2p_l1277_94638e1996_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1277_94638e1996_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1277_94638e1996_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_runner")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1277_94638e1996_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1276_43936b19d9_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0):
                    def invoke(argument1):
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_0a5e0ceb39(state, capture0, _Cell(argument1))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        return value_20(value_22)
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_0a5e0ceb39, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_0a5e0ceb39), (state, capture0,))
                value_23 = _roots.keep(value_20(value_19))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6a693cec87 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_6a693cec87(state, local_t2p_l1382_39d7107cdb_0, local_t2p_l1383_af411e62a2_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_6a693cec87"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6a693cec87, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6a693cec87:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6a693cec87 = True
    with state._heap.frame(state, (local_t2p_l1382_39d7107cdb_0, local_t2p_l1383_af411e62a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1383_af411e62a2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_25718")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("impl")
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
                value_9 = local_t2p_l1383_af411e62a2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1382_39d7107cdb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_eb17725b6d), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed(state, local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1, local_t2p_l1457_fed9838c88_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed = True
    with state._heap.frame(state, (local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1, local_t2p_l1457_fed9838c88_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1457_fed9838c88_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("info_25404")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1457_fed9838c88_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1457_fed9838c88_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1455_12aa55b642_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1456_c9ca9afa10_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_253_f67db78626(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_253_f67db78626, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_253_f67db78626), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_25211__ebac2f8a4a = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_25211__ebac2f8a4a(state, local_t2p_l1530_bff00b1b89_0, local_t2p_l1531_b5bcb4915c_1, local_t2p_l1532_3de3f6f628_2, local_t2p_l1533_4e7cc570f9_3, local_t2p_l1534_2f0126af09_4, local_t2p_l1535_5856fc5108_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_25211__ebac2f8a4a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_25211__ebac2f8a4a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_25211__ebac2f8a4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_25211__ebac2f8a4a = True
    with state._heap.frame(state, (local_t2p_l1530_bff00b1b89_0, local_t2p_l1531_b5bcb4915c_1, local_t2p_l1532_3de3f6f628_2, local_t2p_l1533_4e7cc570f9_3, local_t2p_l1534_2f0126af09_4, local_t2p_l1535_5856fc5108_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1531_b5bcb4915c_1.get()
                        local_t2p_l1536_d8bb7059b9_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1536_d8bb7059b9_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "_release"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        local_t2p_l1537_806582c30e_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1537_806582c30e_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_12 = local_t2p_l1535_5856fc5108_5.get()
                            local_t2p_l1538_ad9b9c5e2f_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1538_ad9b9c5e2f_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1536_d8bb7059b9_7
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1537_806582c30e_10
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1538_ad9b9c5e2f_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1538_ad9b9c5e2f_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885(state, local_t2p_l1550_3ce6083f5f_0, local_t2p_l1551_ca47dee3aa_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885, unit_11ed6c08da3e, unit_60fbd6d9aa40, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885 = True
    with state._heap.frame(state, (local_t2p_l1550_3ce6083f5f_0, local_t2p_l1551_ca47dee3aa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1551_ca47dee3aa_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1551_ca47dee3aa_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1550_3ce6083f5f_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_248_d4efac9331(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_248_d4efac9331, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_248_d4efac9331), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1551_ca47dee3aa_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1550_3ce6083f5f_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_281c8928aa(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_281c8928aa, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_281c8928aa), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_c1ce9935b9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_c1ce9935b9(state, local_t2p_l1552_aea2c7e525_0, local_t2p_l1553_65593a3de1_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_c1ce9935b9"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_c1ce9935b9, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_c1ce9935b9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_c1ce9935b9 = True
    with state._heap.frame(state, (local_t2p_l1552_aea2c7e525_0, local_t2p_l1553_65593a3de1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1553_65593a3de1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1552_aea2c7e525_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a178e5666c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_263_a178e5666c(state, local_t2p_l1577_59efa7a20f_0, local_t2p_l1578_7ac6d9586f_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_263_a178e5666c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a178e5666c, unit_5af20307eeeb, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a178e5666c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a178e5666c = True
    with state._heap.frame(state, (local_t2p_l1577_59efa7a20f_0, local_t2p_l1578_7ac6d9586f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1578_7ac6d9586f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1578_7ac6d9586f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("inertia")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1578_7ac6d9586f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1577_59efa7a20f_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_3208f19d37(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_3208f19d37, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_3208f19d37), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2b5356fb9c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_263_2b5356fb9c(state, local_t2p_l1581_2d87df055c_0, local_t2p_l1582_c8f5bd2fef_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_263_2b5356fb9c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2b5356fb9c, unit_514c3ba0a3be, unit_5af20307eeeb, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2b5356fb9c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2b5356fb9c = True
    with state._heap.frame(state, (local_t2p_l1581_2d87df055c_0, local_t2p_l1582_c8f5bd2fef_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1582_c8f5bd2fef_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1582_c8f5bd2fef_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1581_2d87df055c_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_263_75b04f6cb6(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_263_75b04f6cb6, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_263_75b04f6cb6), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1582_c8f5bd2fef_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1581_2d87df055c_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_099035716f(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_099035716f, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_099035716f), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4(state, local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4 = True
    with state._heap.frame(state, (local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1584_dc044e874b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1583_a645ce4491_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_263_4c02215dac(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_263_4c02215dac, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_263_4c02215dac), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf(state, local_t2p_l1585_321631bf4c_0, local_t2p_l1586_768e866e13_1, local_t2p_l1587_003c71ccc2_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_35600db1bf = True
    with state._heap.frame(state, (local_t2p_l1585_321631bf4c_0, local_t2p_l1586_768e866e13_1, local_t2p_l1587_003c71ccc2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1586_768e866e13_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1587_003c71ccc2_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1588_00f54d98b5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1588_00f54d98b5_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l1588_00f54d98b5_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l1585_321631bf4c_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            def value_16(capture0):
                                def invoke(argument1):
                                    return fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4(state, capture0, _Cell(argument1))
                                def clone():
                                    value_17 = capture0.get()
                                    value_18 = _Cell(value_17)
                                    return value_16(value_18)
                                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_263_7f4ca41ef4), (state, capture0,))
                            value_19 = _roots.keep(value_16(value_15))
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_13, value_20)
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
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l1589_cb5f17c588_21 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l1588_00f54d98b5_8
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l1589_cb5f17c588_21.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_24, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l1588_00f54d98b5_8
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    raise _Return(value_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_d122b78481 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_d122b78481(state, local_t2p_l1946_3867da3718_0, local_t2p_l1947_7d23d56ec0_1, local_t2p_l1948_3a6e1f72a0_2, local_t2p_l1949_63bca7a4ee_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_d122b78481"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_d122b78481, unit_5bbac5f8a3a6, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_d122b78481:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_d122b78481 = True
    with state._heap.frame(state, (local_t2p_l1946_3867da3718_0, local_t2p_l1947_7d23d56ec0_1, local_t2p_l1948_3a6e1f72a0_2, local_t2p_l1949_63bca7a4ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1947_7d23d56ec0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1949_63bca7a4ee_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1946_3867da3718_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1949_63bca7a4ee_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1949_63bca7a4ee_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_62cee03ff3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_62cee03ff3(state, local_t2p_l1956_42b7cc1990_0, local_t2p_l1957_1d4b5b89c9_1, local_t2p_l1958_64a041347a_2, local_t2p_l1959_956617fd9c_3, local_t2p_l1960_1baf76544d_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_62cee03ff3"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_62cee03ff3, unit_514c3ba0a3be, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_62cee03ff3:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_62cee03ff3 = True
    with state._heap.frame(state, (local_t2p_l1956_42b7cc1990_0, local_t2p_l1957_1d4b5b89c9_1, local_t2p_l1958_64a041347a_2, local_t2p_l1959_956617fd9c_3, local_t2p_l1960_1baf76544d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1960_1baf76544d_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1961_2b72974e14_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1961_2b72974e14_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = "uid"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        local_t2p_l1962_a090753d35_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1962_a090753d35_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                            local_t2p_l1963_76f0b6ca26_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l1963_76f0b6ca26_13)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l1961_2b72974e14_8
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1962_a090753d35_11
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1963_76f0b6ca26_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_16, value_18, value_20, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = local_t2p_l1963_76f0b6ca26_13
                        value_24 = value_23
                    value_25 = _roots.keep(value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1960_1baf76544d_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1956_42b7cc1990_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1957_1d4b5b89c9_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1958_64a041347a_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1959_956617fd9c_3.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_980_45eb2723c1(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_1aae260824799b(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _storage._copy_1aae260824799b(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture2.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture3.get()
                        value_46 = _Cell(value_45)
                        return value_36(value_39, value_42, value_44, value_46)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_980_45eb2723c1, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_980_45eb2723c1), (state, capture0, capture1, capture2, capture3,))
                value_47 = _roots.keep(value_36(value_29, value_31, value_33, value_35))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_48)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_Fiber_6691____5da144d001 = False
def fn_vendor_cordis_src_fiber_ts_Fiber_6691____5da144d001(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_Fiber_6691____5da144d001"
    global _linked_fn_vendor_cordis_src_fiber_ts_Fiber_6691____5da144d001, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_Fiber_6691____5da144d001:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_Fiber_6691____5da144d001 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Fiber")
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
