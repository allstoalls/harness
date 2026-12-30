# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd, unit_065c0f55de4e, unit_11ed6c08da3e, unit_5f1acd6a945c, unit_adc6ddd27694, unit_cb6cd422308a, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ValidationError")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("ValidationError_773")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d(state)
                    def clone():
                        return value_5()
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("resolveConfig")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("resolveConfig_2770")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005(state)
                    def clone():
                        return value_14()
                    return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("FiberError")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("FiberError_6337")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77(state)
                    def clone():
                        return value_23()
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("Fiber")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("Fiber_7216")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704(state)
                    def clone():
                        return value_32()
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _roots.keep(_Vector([value_9, value_18, value_27, value_36], 4))
                local_t2p_l110_ea352cdc7a_37 = _roots.bind(_Cell(value_37))
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l110_ea352cdc7a_37
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403, unit_60fbd6d9aa40, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403 = True
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l162_8080691cd2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l164_eedf7b2887_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l163_2b47db7f96_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l165_e9f40e69ab_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l253_976a7ba71d_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("state")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = 1.0
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l254_9eb1c5a67d_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l254_9eb1c5a67d_13
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    if value_17:
                        value_19 = local_t2p_l254_9eb1c5a67d_13
                        value_18 = value_19
                    else:
                        value_20 = local_t2p_l253_976a7ba71d_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("state")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = 2.0
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_18 = value_30
                    value_31 = _roots.keep(value_18)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_32)
                return value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447, unit_978244ecfe9e, unit_ac73ed8aef22, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447 = True
    with state._heap.frame(state, (local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l274_814c01004e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("isLive")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                value_9 = not (value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("FiberError")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = "NOT_LIVE"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                value_21 = _Cell(value_20)
                                value_22 = _Vector([value_21], 1)
                                local_t2p_l275_13f950b6f8_22 = _roots.bind(_Cell(value_22))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = _roots.keep(local_t2p_l275_13f950b6f8_22)
                            value_25 = value_24
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_18, value_26)
                        _stmt_stack[-1].append(value_27)
                        raise _Thrown("_exception_e18b50ad06c684", value_27, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                raise _Return(value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f(state, local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f = True
    with state._heap.frame(state, (local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l280_ccb2842d97_1.get()
                        local_t2p_l281_864fd093f5_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l281_864fd093f5_3)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l281_864fd093f5_3
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = "assertLive"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_6, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l282_eccd916f33_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l281_864fd093f5_3
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l282_eccd916f33_10
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_13, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l283_a60f7df81f_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l283_a60f7df81f_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l281_864fd093f5_3
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l282_eccd916f33_10
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    with _roots.heap.scope_context:
                        try:
                            value_24 = _Vector([], 0)
                            local_t2p_l284_dfa7d30a39_24 = _roots.bind(_Cell(value_24))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = _roots.keep(local_t2p_l284_dfa7d30a39_24)
                        value_27 = value_26
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_19, value_21, value_23, value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f = True
    with state._heap.frame(state, (local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l320_011cf9de93_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l321_fbd27d887b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l322_de35ee4485_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l326_c078a6d1d4_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l323_ed570822ba_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l324_b4cf9a5979_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, local_t2p_l362_879b73cb89_3, local_t2p_l363_609a962c3d_4, local_t2p_l364_986e6144f4_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716, unit_232313f05355, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716 = True
    with state._heap.frame(state, (local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, local_t2p_l362_879b73cb89_3, local_t2p_l363_609a962c3d_4, local_t2p_l364_986e6144f4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l364_986e6144f4_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "function"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l360_0fb3d2e78f_1.get()
                                local_t2p_l365_dc11485d25_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l365_dc11485d25_21)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l365_dc11485d25_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = "collect"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l366_a68c10f84e_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l366_a68c10f84e_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l365_dc11485d25_21
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l366_a68c10f84e_28
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l367_14d9630820_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l367_14d9630820_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l367_14d9630820_34
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l365_dc11485d25_21
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l366_a68c10f84e_28
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l364_986e6144f4_5.get()
                                    value_43 = _Cell(value_42)
                                    value_44 = _Vector([value_43], 1)
                                    local_t2p_l368_362cc58a57_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l368_362cc58a57_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = value_49
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("isNullable")
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("isNullable")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_52, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        with _roots.heap.scope_context:
                            try:
                                value_59 = local_t2p_l364_986e6144f4_5.get()
                                value_60 = _Cell(value_59)
                                value_61 = _Vector([value_60], 1)
                                local_t2p_l369_94f30f14f9_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l369_94f30f14f9_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("isNullable")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(True)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_56, value_58, value_65, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                        value_71 = not (value_70)
                        value_72 = value_71
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                        if value_75:
                            _stmt_stack.append([])
                            try:
                                value_76 = _Cell("TypeError")
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(True)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_76, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                with _roots.heap.scope_context:
                                    try:
                                        value_80 = "Invalid effect"
                                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                        value_82 = _Cell(value_81)
                                        value_83 = _Vector([value_82], 1)
                                        local_t2p_l370_2b87c65c33_83 = _roots.bind(_Cell(value_83))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_85 = _roots.keep(local_t2p_l370_2b87c65c33_83)
                                    value_86 = value_85
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_79, value_87)
                                _stmt_stack[-1].append(value_88)
                                raise _Thrown("_exception_e18b50ad06c684", value_88, True)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_89)
                raise _Return(value_89)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2, local_t2p_l408_0278637f05_3, local_t2p_l409_9f61996219_4, local_t2p_l410_988862de5b_5, local_t2p_l411_d1da75cbbd_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0 = True
    with state._heap.frame(state, (local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2, local_t2p_l408_0278637f05_3, local_t2p_l409_9f61996219_4, local_t2p_l410_988862de5b_5, local_t2p_l411_d1da75cbbd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l411_d1da75cbbd_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l411_d1da75cbbd_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("result_16087")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("done")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l411_d1da75cbbd_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l405_1e5446f27f_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l406_d8306e591d_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l407_abe4c55afc_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l408_0278637f05_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l409_9f61996219_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l410_988862de5b_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                        value_41 = _Cell(value_40)
                        value_42 = capture3.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture4.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture5.get()
                        value_47 = _Cell(value_46)
                        return value_33(value_36, value_38, value_41, value_43, value_45, value_47)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_48 = _roots.keep(value_33(value_22, value_24, value_26, value_28, value_30, value_32))
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_49)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = False
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c(state, local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1, local_t2p_l727_e2574c6b2b_2, local_t2p_l728_caa1846780_3, local_t2p_l729_b24802e782_4, local_t2p_l730_a369769739_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c, unit_4d00454b338b
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c = True
    with state._heap.frame(state, (local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1, local_t2p_l727_e2574c6b2b_2, local_t2p_l728_caa1846780_3, local_t2p_l729_b24802e782_4, local_t2p_l730_a369769739_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l725_4c74794d5e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l726_e7c44aaf9c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l730_a369769739_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l727_e2574c6b2b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l728_caa1846780_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, local_t2p_l755_ee96717f92_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161 = True
    with state._heap.frame(state, (local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, local_t2p_l755_ee96717f92_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l755_ee96717f92_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l755_ee96717f92_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:18965:18971:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l755_ee96717f92_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l753_373fe7cb50_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l754_13cbea76dc_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d), (state, capture0, capture1,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, local_t2p_l889_49782b2e23_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8 = True
    with state._heap.frame(state, (local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, local_t2p_l889_49782b2e23_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l886_1e2d09f06c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a(state, local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, local_t2p_l923_8eaca52f49_2, local_t2p_l924_90476d8159_3, local_t2p_l925_62f5dd8f2e_4, local_t2p_l926_b296909323_5, local_t2p_l927_7bd715d3ff_6, local_t2p_l928_9ea648a8e3_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a, unit_065c0f55de4e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a = True
    with state._heap.frame(state, (local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, local_t2p_l923_8eaca52f49_2, local_t2p_l924_90476d8159_3, local_t2p_l925_62f5dd8f2e_4, local_t2p_l926_b296909323_5, local_t2p_l927_7bd715d3ff_6, local_t2p_l928_9ea648a8e3_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l921_7b8cf40a5a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l922_ec6882db8b_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l923_8eaca52f49_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l924_90476d8159_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l928_9ea648a8e3_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l925_62f5dd8f2e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l926_b296909323_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, local_t2p_l943_4bfd2f2df0_4, local_t2p_l944_216d3a158f_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4, unit_7d0fb497d195, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4 = True
    with state._heap.frame(state, (local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, local_t2p_l943_4bfd2f2df0_4, local_t2p_l944_216d3a158f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l939_cbe7f05893_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l940_d44095e315_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l944_216d3a158f_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l941_c4eb588b19_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l942_ac09700e8a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l944_216d3a158f_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541 = True
    with state._heap.frame(state, (local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:21505:21515:parameterInput")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1007_cf393ce8a8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1008_bf0a245b94_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1009_59750beb02_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff(state, local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1, local_t2p_l1332_d3a753b02b_2, local_t2p_l1333_9295fcca58_3, local_t2p_l1334_c303ee934b_4, local_t2p_l1335_3202cb875a_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff = True
    with state._heap.frame(state, (local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1, local_t2p_l1332_d3a753b02b_2, local_t2p_l1333_9295fcca58_3, local_t2p_l1334_c303ee934b_4, local_t2p_l1335_3202cb875a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1331_4485f46601_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_runner")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1332_d3a753b02b_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_14, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l1331_4485f46601_1.get()
                                local_t2p_l1336_2c2947d66e_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_24)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_26 = "inertia"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                local_t2p_l1337_2c99b6794c_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l1337_2c99b6794c_27)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(True)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l1338_7ba322e636_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l1338_7ba322e636_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1336_2c2947d66e_24
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l1337_2c99b6794c_27
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1338_7ba322e636_31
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
                                value_41 = local_t2p_l1338_7ba322e636_31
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_44 = local_t2p_l1331_4485f46601_1.get()
                                local_t2p_l1339_d829d05837_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l1339_d829d05837_44)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_46 = "inertia"
                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                local_t2p_l1340_856eb1152f_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l1340_856eb1152f_47)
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
                                            value_49 = local_t2p_l1331_4485f46601_1.get()
                                            local_t2p_l1341_bd7abc058d_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l1341_bd7abc058d_49)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_51 = local_t2p_l1341_bd7abc058d_49
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = "_unload"
                                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                            _stmt_stack[-1].append(value_56)
                                            local_t2p_l1342_ce08cb95c6_56 = value_56
                                            _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_56)
                                        with _roots.heap.statement_context:
                                            value_58 = local_t2p_l1341_bd7abc058d_49
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = local_t2p_l1342_ce08cb95c6_56
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                            _stmt_stack[-1].append(value_62)
                                            local_t2p_l1343_5f626a2bcc_62 = value_62
                                            _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_62)
                                        value_64 = local_t2p_l1343_5f626a2bcc_62
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l1341_bd7abc058d_49
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l1342_ce08cb95c6_56
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        def value_70():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_71 = _Vector([], 0)
                                                    local_t2p_l1344_a1f778db97_71 = _roots.bind(_Cell(value_71))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_73 = _roots.keep(local_t2p_l1344_a1f778db97_71)
                                                value_74 = value_73
                                            return value_74
                                        value_75 = _roots.keep(value_70())
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = value_77
                                    local_t2p_l1345_5857ac74f1_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l1345_5857ac74f1_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l1339_d829d05837_44
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l1340_856eb1152f_47
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l1345_5857ac74f1_78
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_81, value_83, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = local_t2p_l1345_5857ac74f1_78
                                value_89 = value_88
                            value_90 = _roots.keep(value_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = 5.0
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_91,))
                        _roots.operands[0].append(value_92)
                        return value_92
                    finally:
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
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e(state, local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e = True
    with state._heap.frame(state, (local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1372_b4130465be_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1371_3aa010e72e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2(state, local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2 = True
    with state._heap.frame(state, (local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1412_ae748a23bd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1411_4909ad9f3c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8(state, local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8 = True
    with state._heap.frame(state, (local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1522_212f692a1a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_27854")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1522_212f692a1a_1.get()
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
                value_11 = local_t2p_l1522_212f692a1a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1521_01997123cb_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_cb6cd422308a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238 = True
    with state._heap.frame(state, (local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1588_00f54d98b5_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Promise")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1589_cb5f17c588_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1589_cb5f17c588_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1589_cb5f17c588_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "resolve"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1590_bf43ab69f7_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1590_bf43ab69f7_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1589_cb5f17c588_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1590_bf43ab69f7_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1591_6a01b3a610_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1591_6a01b3a610_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1591_6a01b3a610_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1589_cb5f17c588_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1590_bf43ab69f7_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l1592_e56ce52d78_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l1592_e56ce52d78_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l1588_00f54d98b5_2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1586_768e866e13_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1587_003c71ccc2_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1):
                    def invoke(argument2):
                        return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        return value_44(value_46, value_48)
                    return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882), (state, capture0, capture1,))
                value_49 = _roots.keep(value_44(value_41, value_43))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_50)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b(state, local_t2p_l1739_18e2cbe73b_0, local_t2p_l1740_c799d710c8_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b = True
    with state._heap.frame(state, (local_t2p_l1739_18e2cbe73b_0, local_t2p_l1740_c799d710c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1740_c799d710c8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1740_c799d710c8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece(state, local_t2p_l1743_be3afb5a83_0, local_t2p_l1744_8831f91762_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece, unit_2f3b6f3333d2, unit_514c3ba0a3be, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece = True
    with state._heap.frame(state, (local_t2p_l1743_be3afb5a83_0, local_t2p_l1744_8831f91762_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1744_8831f91762_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1744_8831f91762_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1743_be3afb5a83_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74), (state, capture0,))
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
                        value_18 = local_t2p_l1744_8831f91762_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1743_be3afb5a83_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65(state, local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1, local_t2p_l1808_8d3b704df6_2, local_t2p_l1809_c7c1522d57_3, local_t2p_l1810_149d83d473_4, local_t2p_l1811_fc8bc43709_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65 = True
    with state._heap.frame(state, (local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1, local_t2p_l1808_8d3b704df6_2, local_t2p_l1809_c7c1522d57_3, local_t2p_l1810_149d83d473_4, local_t2p_l1811_fc8bc43709_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = True
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
                            local_t2p_l1812_08ddfd15f3_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l1812_08ddfd15f3_8)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1808_8d3b704df6_2.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = local_t2p_l1812_08ddfd15f3_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_15 = local_t2p_l1812_08ddfd15f3_8
                        value_16 = value_15
                    value_17 = _roots.keep(value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_18 = local_t2p_l1807_3763327257_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1813_869e7240c7_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1813_869e7240c7_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1813_869e7240c7_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "restart"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1814_a6b4e07565_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1814_a6b4e07565_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1813_869e7240c7_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l1814_a6b4e07565_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l1815_54b1aa7ace_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l1815_54b1aa7ace_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l1813_869e7240c7_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l1814_a6b4e07565_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = _Vector([], 0)
                            local_t2p_l1816_4de8ee08d1_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l1816_4de8ee08d1_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

def fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45(state, local_t2p_l1817_f1d8fe27b6_0, local_t2p_l1818_e739cb0fcb_1, local_t2p_l1819_a9f6c5765b_2, local_t2p_l1820_ade621eb4f_3, local_t2p_l1821_0790a6e4dc_4, local_t2p_l1822_f71eb15f2a_5, local_t2p_l1823_5641d3b67c_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45"
    with state._heap.frame(state, (local_t2p_l1817_f1d8fe27b6_0, local_t2p_l1818_e739cb0fcb_1, local_t2p_l1819_a9f6c5765b_2, local_t2p_l1820_ade621eb4f_3, local_t2p_l1821_0790a6e4dc_4, local_t2p_l1822_f71eb15f2a_5, local_t2p_l1823_5641d3b67c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1817_f1d8fe27b6_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1818_e739cb0fcb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1819_a9f6c5765b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1823_5641d3b67c_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1820_ade621eb4f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1821_0790a6e4dc_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef(state, local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, local_t2p_l1840_519ddbc968_2, local_t2p_l1841_37671b7c6f_3, local_t2p_l1842_ea6b8f385e_4, local_t2p_l1843_a2928fea3d_5, local_t2p_l1844_94b0f3c920_6, local_t2p_l1845_fb27d92f6e_7, local_t2p_l1846_c34a4e86d0_8, local_t2p_l1847_695a0eb042_9, local_t2p_l1848_9e43fe2c72_10):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef = True
    with state._heap.frame(state, (local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, local_t2p_l1840_519ddbc968_2, local_t2p_l1841_37671b7c6f_3, local_t2p_l1842_ea6b8f385e_4, local_t2p_l1843_a2928fea3d_5, local_t2p_l1844_94b0f3c920_6, local_t2p_l1845_fb27d92f6e_7, local_t2p_l1846_c34a4e86d0_8, local_t2p_l1847_695a0eb042_9, local_t2p_l1848_9e43fe2c72_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1838_93c4bf17fb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1839_d5e07013e0_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1840_519ddbc968_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1841_37671b7c6f_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1842_ea6b8f385e_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1843_a2928fea3d_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1844_94b0f3c920_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1848_9e43fe2c72_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1845_fb27d92f6e_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1846_c34a4e86d0_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27(state, local_t2p_l1853_8f5ffdd6e7_0, local_t2p_l1854_9627dafb4c_1, local_t2p_l1855_109a78123b_2, local_t2p_l1856_7b4f91d086_3, local_t2p_l1857_e754516cbe_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27 = True
    with state._heap.frame(state, (local_t2p_l1853_8f5ffdd6e7_0, local_t2p_l1854_9627dafb4c_1, local_t2p_l1855_109a78123b_2, local_t2p_l1856_7b4f91d086_3, local_t2p_l1857_e754516cbe_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1853_8f5ffdd6e7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1857_e754516cbe_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1854_9627dafb4c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1855_109a78123b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb(state, local_t2p_l1972_777f13de07_0, local_t2p_l1973_2f094d1985_1, local_t2p_l1974_d7cbbe605a_2, local_t2p_l1975_bfdb10d27a_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb = True
    with state._heap.frame(state, (local_t2p_l1972_777f13de07_0, local_t2p_l1973_2f094d1985_1, local_t2p_l1974_d7cbbe605a_2, local_t2p_l1975_bfdb10d27a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1975_bfdb10d27a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487(state, local_t2p_l2029_00806345f5_0, local_t2p_l2030_58e210c312_1, local_t2p_l2031_33834f0902_2, local_t2p_l2032_92ed1c5f80_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487 = True
    with state._heap.frame(state, (local_t2p_l2029_00806345f5_0, local_t2p_l2030_58e210c312_1, local_t2p_l2031_33834f0902_2, local_t2p_l2032_92ed1c5f80_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2032_92ed1c5f80_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2029_00806345f5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2030_58e210c312_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2031_33834f0902_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_13(value_16, value_19, value_21)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_13(value_8, value_10, value_12))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
