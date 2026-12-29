# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd, unit_065c0f55de4e, unit_514c3ba0a3be, unit_5f1acd6a945c, unit_adc6ddd27694, unit_cb6cd422308a, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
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
                value_19 = _Cell("CordisError")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("CordisError_5941")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_c991ce6ab3(state)
                    def clone():
                        return value_23()
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_c991ce6ab3, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_c991ce6ab3), (state, ))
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
                value_31 = _Cell("Fiber_6691")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93(state)
                    def clone():
                        return value_32()
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_4b5bcdbe93), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _roots.keep(_Vector([value_9, value_18, value_27, value_36], 4))
                local_t2p_l91_73f9084c56_37 = _roots.bind(_Cell(value_37))
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l91_73f9084c56_37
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
def fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403, unit_60fbd6d9aa40, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403 = True
    with state._heap.frame(state, (local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l146_e0c98ecf34_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l143_6d81c35155_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l145_0cd52f4c23_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l144_afba9a0f90_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l146_e0c98ecf34_3.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, local_t2p_l194_cfeac37c04_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3, unit_2f3b6f3333d2, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3 = True
    with state._heap.frame(state, (local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, local_t2p_l194_cfeac37c04_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l190_f685e4f0ec_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l194_cfeac37c04_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l191_cb775d94fb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l192_b4c235048b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l194_cfeac37c04_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_a2b24b37e6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_a2b24b37e6(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_a2b24b37e6"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_a2b24b37e6, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_a2b24b37e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_a2b24b37e6 = True
    with state._heap.frame(state, (local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l218_d0778f7314_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("uid")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_16)
                        raise _Return(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = state.global_vendor_cordis_src_fiber_ts_CordisError_5_16243523ec.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("CordisError")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = "INACTIVE_EFFECT"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        value_24 = _Cell(value_23)
                        value_25 = _Vector([value_24], 1)
                        local_t2p_l219_02df5149c4_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l219_02df5149c4_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_21, value_29)
                _stmt_stack[-1].append(value_30)
                raise _Thrown("_exception_e18b50ad06c684", value_30, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_31)
                raise _Return(value_31)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_10ee03297a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_10ee03297a(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4, local_t2p_l289_4cb4af9464_5, local_t2p_l290_3751000242_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_10ee03297a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_10ee03297a, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_10ee03297a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_10ee03297a = True
    with state._heap.frame(state, (local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, local_t2p_l288_8122bdc4d3_4, local_t2p_l289_4cb4af9464_5, local_t2p_l290_3751000242_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l290_3751000242_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("result_14442")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l290_3751000242_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_9, value_10, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l290_3751000242_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l284_dfa7d30a39_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l285_2425caa580_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l286_8dc26dbca8_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l287_01dde00aec_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l288_8122bdc4d3_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l289_4cb4af9464_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_142_a0a51451d1(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture3.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_38, value_40, value_42, value_44)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_142_a0a51451d1, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_142_a0a51451d1), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb(state, local_t2p_l735_f2e3b34d93_0, local_t2p_l736_ceda6febf0_1, local_t2p_l737_ae3796d40f_2, local_t2p_l738_fd51c84d26_3, local_t2p_l739_4aee615c49_4, local_t2p_l740_230f100a43_5, local_t2p_l741_e8080ec6eb_6, local_t2p_l742_10aee942ea_7, local_t2p_l743_aba8945b7f_8, local_t2p_l744_2ee26dfba0_9, local_t2p_l745_f8b0d923a9_10, local_t2p_l746_59fb67cb5d_11, local_t2p_l747_6887dac200_12, local_t2p_l748_c69dc87999_13):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb = True
    with state._heap.frame(state, (local_t2p_l735_f2e3b34d93_0, local_t2p_l736_ceda6febf0_1, local_t2p_l737_ae3796d40f_2, local_t2p_l738_fd51c84d26_3, local_t2p_l739_4aee615c49_4, local_t2p_l740_230f100a43_5, local_t2p_l741_e8080ec6eb_6, local_t2p_l742_10aee942ea_7, local_t2p_l743_aba8945b7f_8, local_t2p_l744_2ee26dfba0_9, local_t2p_l745_f8b0d923a9_10, local_t2p_l746_59fb67cb5d_11, local_t2p_l747_6887dac200_12, local_t2p_l748_c69dc87999_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l735_f2e3b34d93_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l736_ceda6febf0_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l737_ae3796d40f_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l738_fd51c84d26_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l739_4aee615c49_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l740_230f100a43_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l741_e8080ec6eb_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l742_10aee942ea_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l743_aba8945b7f_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l744_2ee26dfba0_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l748_c69dc87999_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l745_f8b0d923a9_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l746_59fb67cb5d_11.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_18088__bacf1e68a9(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7(state, local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, local_t2p_l807_11a7516021_4, local_t2p_l808_fcfd6368a8_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7, unit_c5fed1039dd5, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7 = True
    with state._heap.frame(state, (local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, local_t2p_l807_11a7516021_4, local_t2p_l808_fcfd6368a8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l803_d977491218_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l804_35ac0914a3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l808_fcfd6368a8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l805_7b21692dbc_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l806_16615175a1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l808_fcfd6368a8_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_fn_19760__6effceabc6(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_b9f89c6d40 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_199_b9f89c6d40(state, local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_199_b9f89c6d40"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_b9f89c6d40, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_b9f89c6d40:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_199_b9f89c6d40 = True
    with state._heap.frame(state, (local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l878_8a378dbd45_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("onFulfilled_19965")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l878_8a378dbd45_3.get()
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
                value_13 = local_t2p_l878_8a378dbd45_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l875_a1e9e482e6_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l876_47a0f54ff9_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l877_419d30831f_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_199_029eca7e82(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_199_029eca7e82, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_199_029eca7e82), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69(state, local_t2p_l1047_ebda1aa032_0, local_t2p_l1048_766e164b27_1, local_t2p_l1049_1a0bc7ea77_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69, unit_c5fed1039dd5, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2064_e554431f69 = True
    with state._heap.frame(state, (local_t2p_l1047_ebda1aa032_0, local_t2p_l1048_766e164b27_1, local_t2p_l1049_1a0bc7ea77_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1047_ebda1aa032_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1048_766e164b27_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1049_1a0bc7ea77_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360(state, local_t2p_l1294_54ab7f0ac5_0, local_t2p_l1295_bfe53dcffb_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360 = True
    with state._heap.frame(state, (local_t2p_l1294_54ab7f0ac5_0, local_t2p_l1295_bfe53dcffb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1295_bfe53dcffb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_24027")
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
                value_9 = local_t2p_l1295_bfe53dcffb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1294_54ab7f0ac5_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_787a11bb90 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_787a11bb90(state, local_t2p_l1298_908198bfe8_0, local_t2p_l1299_edf5fcfe9a_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_787a11bb90"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_787a11bb90, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_787a11bb90:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_787a11bb90 = True
    with state._heap.frame(state, (local_t2p_l1298_908198bfe8_0, local_t2p_l1299_edf5fcfe9a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1299_edf5fcfe9a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1299_edf5fcfe9a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_4, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1299_edf5fcfe9a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1298_908198bfe8_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_9369b0bd2c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_9369b0bd2c(state, local_t2p_l1321_25514f801d_0, local_t2p_l1322_756a391089_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_9369b0bd2c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_9369b0bd2c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_9369b0bd2c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_9369b0bd2c = True
    with state._heap.frame(state, (local_t2p_l1321_25514f801d_0, local_t2p_l1322_756a391089_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1322_756a391089_1.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_4b59069a40 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_4b59069a40(state, local_t2p_l1388_4c3a0f93fa_0, local_t2p_l1389_9c7da1fcaa_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_4b59069a40"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_4b59069a40, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f12dc68dab1e, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_4b59069a40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_4b59069a40 = True
    with state._heap.frame(state, (local_t2p_l1388_4c3a0f93fa_0, local_t2p_l1389_9c7da1fcaa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1389_9c7da1fcaa_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1390_68d6b882e2_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1390_68d6b882e2_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1390_68d6b882e2_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "values"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1391_81777cf70c_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1391_81777cf70c_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1390_68d6b882e2_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1391_81777cf70c_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1392_2607ed0ebc_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1392_2607ed0ebc_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1392_2607ed0ebc_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1390_68d6b882e2_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1391_81777cf70c_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l1389_9c7da1fcaa_1.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("committed")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l1393_f40d76a80a_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l1393_f40d76a80a_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = local_t2p_l1393_f40d76a80a_33
                                value_36 = value_35.tag
                                value_37 = value_36 == 0
                                value_38 = value_37
                                if not value_37:
                                    value_39 = local_t2p_l1393_f40d76a80a_33
                                    value_40 = value_39.tag
                                    value_41 = value_40 == 1
                                    value_38 = value_41
                                if value_38:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_43 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_43)
                                            local_t2p_l1394_5457be2611_43 = value_43
                                            _roots.scopes[-1].append(local_t2p_l1394_5457be2611_43)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_45 = local_t2p_l1394_5457be2611_43
                                        value_46 = value_45
                                    value_42 = value_46
                                else:
                                    value_47 = local_t2p_l1393_f40d76a80a_33
                                    value_42 = value_47
                                value_48 = _roots.keep(value_42)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l1395_1bd7a035ca_50 = _roots.bind(_Cell(value_50))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l1395_1bd7a035ca_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l1389_9c7da1fcaa_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l1388_4c3a0f93fa_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0):
                    def invoke(argument1):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce(state, capture0, _Cell(argument1))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        return value_63(value_65)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_10eb458cce), (state, capture0,))
                value_66 = _roots.keep(value_63(value_62))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_60, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54(state, local_t2p_l1620_77574b5ffb_0, local_t2p_l1621_5eca5aa561_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54, unit_a28d0c353178, unit_ac73ed8aef22, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54 = True
    with state._heap.frame(state, (local_t2p_l1620_77574b5ffb_0, local_t2p_l1621_5eca5aa561_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1621_5eca5aa561_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1621_5eca5aa561_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("ctx")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("fiber")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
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
                value_16 = local_t2p_l1621_5eca5aa561_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1620_77574b5ffb_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0):
                    def invoke(argument1):
                        return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0(state, capture0, _Cell(argument1))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        return value_20(value_22)
                    return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_267_54269bd0b0), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653(state, local_t2p_l1622_fa4d1e5576_0, local_t2p_l1623_8aa01d5e3c_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653 = True
    with state._heap.frame(state, (local_t2p_l1622_fa4d1e5576_0, local_t2p_l1623_8aa01d5e3c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1623_8aa01d5e3c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("fiber_26761")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("fiber")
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
                value_9 = local_t2p_l1623_8aa01d5e3c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1622_fa4d1e5576_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_267_79cc85ff54), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_27_c12ba829f8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_27_c12ba829f8(state, local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1, local_t2p_l1683_417405a233_2, local_t2p_l1684_164d789558_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_27_c12ba829f8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_27_c12ba829f8, unit_232313f05355, unit_4d89f1d7a209, unit_5bbac5f8a3a6, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f12dc68dab1e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_27_c12ba829f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_27_c12ba829f8 = True
    with state._heap.frame(state, (local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1, local_t2p_l1683_417405a233_2, local_t2p_l1684_164d789558_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l1684_164d789558_3.get()
                        local_t2p_l1685_791d5f4095_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1685_791d5f4095_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l1685_791d5f4095_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = False
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l1685_791d5f4095_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l1686_fc54688f4c_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1686_fc54688f4c_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("fiber")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1687_333aa36c35_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1687_333aa36c35_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("loaded")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1688_0a5879c86c_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1688_0a5879c86c_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("resolved")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1689_c3f853fbdd_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1689_c3f853fbdd_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("configRevision")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1690_235914cbbd_30 = value_30
                _roots.scopes[-1].append(local_t2p_l1690_235914cbbd_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("epoch")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1691_5103abea50_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1691_5103abea50_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("committed")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l1692_eda90cdc6e_38 = value_38
                _roots.scopes[-1].append(local_t2p_l1692_eda90cdc6e_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("restarted")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l1693_155f42afa1_42 = value_42
                _roots.scopes[-1].append(local_t2p_l1693_155f42afa1_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = _Cell("restart")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l1694_652d4f0a7a_46 = value_46
                _roots.scopes[-1].append(local_t2p_l1694_652d4f0a7a_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell("publish")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l1695_0aae7a2891_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1695_0aae7a2891_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = _Cell("result")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l1696_7c082f9cd6_54 = value_54
                _roots.scopes[-1].append(local_t2p_l1696_7c082f9cd6_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = _Cell("task")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l1697_c311290fba_58 = value_58
                _roots.scopes[-1].append(local_t2p_l1697_c311290fba_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l1687_333aa36c35_18
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l1682_9317f877b3_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("ctx")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("fiber")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_71 = local_t2p_l1687_333aa36c35_18
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l1698_874b103f2b_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1698_874b103f2b_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l1698_874b103f2b_73
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = "assertActive"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_76, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l1699_9ba02651eb_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l1699_9ba02651eb_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l1698_874b103f2b_73
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l1699_9ba02651eb_80
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_83, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l1700_2c73da1af7_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l1700_2c73da1af7_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = local_t2p_l1700_2c73da1af7_86
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = local_t2p_l1698_874b103f2b_73
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = local_t2p_l1699_9ba02651eb_80
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    with _roots.heap.scope_context:
                        try:
                            value_94 = _Vector([], 0)
                            local_t2p_l1701_d334225e2d_94 = _roots.bind(_Cell(value_94))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_96 = _roots.keep(local_t2p_l1701_d334225e2d_94)
                        value_97 = value_96
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_89, value_91, value_93, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = value_99
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l1688_0a5879c86c_22
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l1687_333aa36c35_18
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("_runner")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("epoch")
                _stmt_stack[-1].append(value_110)
                value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6446_4f9dc630eb.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("INACTIVE")
                _stmt_stack[-1].append(value_115)
                value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_114, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_112, value_117)
                value_119 = not (value_118)
                value_120 = value_119
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_124 = local_t2p_l1689_c3f853fbdd_26
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l1688_0a5879c86c_22
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_129)
                if value_130:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_132 = local_t2p_l1687_333aa36c35_18
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                            _stmt_stack[-1].append(value_134)
                            local_t2p_l1702_81478edeba_134 = value_134
                            _roots.scopes[-1].append(local_t2p_l1702_81478edeba_134)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_136 = local_t2p_l1702_81478edeba_134
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = "resolveConfig"
                            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_137, value_140)
                            _stmt_stack[-1].append(value_141)
                            local_t2p_l1703_c1481a5fc4_141 = value_141
                            _roots.scopes[-1].append(local_t2p_l1703_c1481a5fc4_141)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l1702_81478edeba_134
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l1703_c1481a5fc4_141
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_144, value_146)
                            _stmt_stack[-1].append(value_147)
                            local_t2p_l1704_1b585e45bc_147 = value_147
                            _roots.scopes[-1].append(local_t2p_l1704_1b585e45bc_147)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_149 = local_t2p_l1704_1b585e45bc_147
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = local_t2p_l1702_81478edeba_134
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l1703_c1481a5fc4_141
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        with _roots.heap.scope_context:
                            try:
                                value_155 = local_t2p_l1683_417405a233_2.get()
                                value_156 = _Cell(value_155)
                                value_157 = _Vector([value_156], 1)
                                local_t2p_l1705_ce9486d568_157 = _roots.bind(_Cell(value_157))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_159 = _roots.keep(local_t2p_l1705_ce9486d568_157)
                            value_160 = value_159
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_150, value_152, value_154, value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = value_162
                    value_131 = value_163
                else:
                    value_164 = _Cell("undefined")
                    _stmt_stack[-1].append(value_164)
                    value_165 = _Cell(True)
                    _stmt_stack[-1].append(value_165)
                    value_166 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_164, value_165)
                    _stmt_stack[-1].append(value_166)
                    value_131 = value_166
                value_167 = _Cell(value_131)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_125, value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_169 = local_t2p_l1686_fc54688f4c_14
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_170)
                value_172 = not (value_171)
                value_173 = value_172
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                if value_176:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l1687_333aa36c35_18
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell("context")
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_181)
                                _stmt_stack[-1].append(value_182)
                                local_t2p_l1706_072e590982_182 = value_182
                                _roots.scopes[-1].append(local_t2p_l1706_072e590982_182)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_184 = local_t2p_l1706_072e590982_182
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = "emit"
                                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_185, value_188)
                                _stmt_stack[-1].append(value_189)
                                local_t2p_l1707_3c87365ab9_189 = value_189
                                _roots.scopes[-1].append(local_t2p_l1707_3c87365ab9_189)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_191 = local_t2p_l1706_072e590982_182
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = local_t2p_l1707_3c87365ab9_189
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_192, value_194)
                                _stmt_stack[-1].append(value_195)
                                local_t2p_l1708_1a9188ee38_195 = value_195
                                _roots.scopes[-1].append(local_t2p_l1708_1a9188ee38_195)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_197 = local_t2p_l1708_1a9188ee38_195
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l1706_072e590982_182
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = local_t2p_l1707_3c87365ab9_189
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_203 = "internal/commit"
                                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l1687_333aa36c35_18
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = local_t2p_l1683_417405a233_2.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _roots.keep(_Vector([value_205, value_209, value_211], 3))
                                    local_t2p_l1709_3be538cd91_212 = _roots.bind(_Cell(value_212))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_214 = _roots.keep(local_t2p_l1709_3be538cd91_212)
                                value_215 = value_214
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_198, value_200, value_202, value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = value_217
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_219 = local_t2p_l1687_333aa36c35_18
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l1710_9db5d9f9de_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l1710_9db5d9f9de_221)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_223 = "config"
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                        local_t2p_l1711_eff5b67206_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1711_eff5b67206_224)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_226 = local_t2p_l1683_417405a233_2.get()
                            local_t2p_l1712_3c4a552f24_226 = value_226
                            _roots.scopes[-1].append(local_t2p_l1712_3c4a552f24_226)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_228 = local_t2p_l1710_9db5d9f9de_221
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = local_t2p_l1711_eff5b67206_224
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = local_t2p_l1712_3c4a552f24_226
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(True)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_229, value_231, value_233, value_234)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_236 = local_t2p_l1712_3c4a552f24_226
                        value_237 = value_236
                    value_238 = _roots.keep(value_237)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_239 = local_t2p_l1687_333aa36c35_18
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                        _stmt_stack[-1].append(value_241)
                        local_t2p_l1713_0e73cc2573_241 = value_241
                        _roots.scopes[-1].append(local_t2p_l1713_0e73cc2573_241)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_243 = "_error"
                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                        local_t2p_l1714_0656b8ade9_244 = value_244
                        _roots.scopes[-1].append(local_t2p_l1714_0656b8ade9_244)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_246 = _Cell("undefined")
                            _stmt_stack[-1].append(value_246)
                            value_247 = _Cell(True)
                            _stmt_stack[-1].append(value_247)
                            value_248 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_246, value_247)
                            _stmt_stack[-1].append(value_248)
                            local_t2p_l1715_87f095d5a5_248 = value_248
                            _roots.scopes[-1].append(local_t2p_l1715_87f095d5a5_248)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_250 = local_t2p_l1713_0e73cc2573_241
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = local_t2p_l1714_0656b8ade9_244
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = local_t2p_l1715_87f095d5a5_248
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell(True)
                            _stmt_stack[-1].append(value_256)
                            value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_251, value_253, value_255, value_256)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_258 = local_t2p_l1715_87f095d5a5_248
                        value_259 = value_258
                    value_260 = _roots.keep(value_259)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_261 = local_t2p_l1690_235914cbbd_30
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_263 = local_t2p_l1687_333aa36c35_18
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                        _stmt_stack[-1].append(value_265)
                        local_t2p_l1716_01c8f5e0f8_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l1716_01c8f5e0f8_265)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_267 = "_configRevision"
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                        local_t2p_l1717_aa343da678_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l1717_aa343da678_268)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_270 = local_t2p_l1716_01c8f5e0f8_265
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = local_t2p_l1717_aa343da678_268
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_271, value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_275)
                        _stmt_stack[-1].append(value_276)
                        local_t2p_l1718_b778939fb9_276 = value_276
                        _roots.scopes[-1].append(local_t2p_l1718_b778939fb9_276)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_278 = local_t2p_l1718_b778939fb9_276
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(1.0)
                        _stmt_stack[-1].append(value_280)
                        value_281 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_279, value_280)
                        _stmt_stack[-1].append(value_281)
                        local_t2p_l1719_f3dbdfe22f_281 = value_281
                        _roots.scopes[-1].append(local_t2p_l1719_f3dbdfe22f_281)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l1716_01c8f5e0f8_265
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = local_t2p_l1717_aa343da678_268
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = local_t2p_l1719_f3dbdfe22f_281
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(True)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_284, value_286, value_288, value_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_291 = local_t2p_l1719_f3dbdfe22f_281
                    value_292 = value_291
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_262, value_293)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_295 = local_t2p_l1691_5103abea50_34
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = local_t2p_l1687_333aa36c35_18
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell("_runner")
                _stmt_stack[-1].append(value_301)
                value_302 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_300, value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell("epoch")
                _stmt_stack[-1].append(value_304)
                value_305 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_303, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_296, value_306)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_308 = local_t2p_l1692_eda90cdc6e_38
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = local_t2p_l1687_333aa36c35_18
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell("committed")
                _stmt_stack[-1].append(value_314)
                value_315 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_313, value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_309, value_316)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_318 = local_t2p_l1693_155f42afa1_42
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = False
                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_320,))
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_319, value_322)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_324 = local_t2p_l1694_652d4f0a7a_46
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell("restart")
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(0.0)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell("")
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell(False)
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(True)
                _stmt_stack[-1].append(value_330)
                value_331 = local_t2p_l1681_d4ba3146b3_0.get()
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = local_t2p_l1687_333aa36c35_18
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = local_t2p_l1693_155f42afa1_42
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                def value_337(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2784_bbbabd3b18(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_338 = capture0.get()
                        value_339 = _Cell(value_338)
                        value_340 = capture1.get()
                        value_341 = _Cell(value_340)
                        value_342 = capture2.get()
                        value_343 = _Cell(value_342)
                        return value_337(value_339, value_341, value_343)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2784_bbbabd3b18, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2784_bbbabd3b18), (state, capture0, capture1, capture2,))
                value_344 = _roots.keep(value_337(value_332, value_334, value_336))
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_326, value_327, value_328, value_329, value_330, value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_325, value_347)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_349 = local_t2p_l1695_0aae7a2891_50
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell("publish")
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(0.0)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell("")
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(False)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(True)
                _stmt_stack[-1].append(value_355)
                value_356 = local_t2p_l1681_d4ba3146b3_0.get()
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = local_t2p_l1687_333aa36c35_18
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = local_t2p_l1689_c3f853fbdd_26
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = local_t2p_l1690_235914cbbd_30
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = local_t2p_l1691_5103abea50_34
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = local_t2p_l1692_eda90cdc6e_38
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = local_t2p_l1693_155f42afa1_42
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                def value_370(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7, argument8, argument9, argument10):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                    def clone():
                        value_371 = capture0.get()
                        value_372 = _Cell(value_371)
                        value_373 = capture1.get()
                        value_374 = _Cell(value_373)
                        value_375 = capture2.get()
                        value_376 = _Cell(value_375)
                        value_377 = capture3.get()
                        value_378 = _Cell(value_377)
                        value_379 = capture4.get()
                        value_380 = _Cell(value_379)
                        value_381 = capture5.get()
                        value_382 = _Cell(value_381)
                        value_383 = capture6.get()
                        value_384 = _Cell(value_383)
                        return value_370(value_372, value_374, value_376, value_378, value_380, value_382, value_384)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_385 = _roots.keep(value_370(value_357, value_359, value_361, value_363, value_365, value_367, value_369))
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_351, value_352, value_353, value_354, value_355, value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_350, value_388)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_390 = local_t2p_l1696_7c082f9cd6_54
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = local_t2p_l1688_0a5879c86c_22
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_395)
                if value_396:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_398 = local_t2p_l1687_333aa36c35_18
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            value_402 = _Cell("context")
                            _stmt_stack[-1].append(value_402)
                            value_403 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_401, value_402)
                            _stmt_stack[-1].append(value_403)
                            local_t2p_l1720_a205effc23_403 = value_403
                            _roots.scopes[-1].append(local_t2p_l1720_a205effc23_403)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_405 = local_t2p_l1720_a205effc23_403
                            value_406 = _Cell(value_405)
                            _stmt_stack[-1].append(value_406)
                            value_407 = "waterfall"
                            value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_406, value_409)
                            _stmt_stack[-1].append(value_410)
                            local_t2p_l1721_2091e83c55_410 = value_410
                            _roots.scopes[-1].append(local_t2p_l1721_2091e83c55_410)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_412 = local_t2p_l1720_a205effc23_403
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = local_t2p_l1721_2091e83c55_410
                            value_415 = _Cell(value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_413, value_415)
                            _stmt_stack[-1].append(value_416)
                            local_t2p_l1722_6f7e1af8a8_416 = value_416
                            _roots.scopes[-1].append(local_t2p_l1722_6f7e1af8a8_416)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_418 = local_t2p_l1722_6f7e1af8a8_416
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = local_t2p_l1720_a205effc23_403
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = local_t2p_l1721_2091e83c55_410
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_424 = local_t2p_l1687_333aa36c35_18
                                value_425 = _Cell(value_424)
                                _stmt_stack[-1].append(value_425)
                                value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                                _stmt_stack[-1].append(value_426)
                                value_427 = _Cell(value_426)
                                _stmt_stack[-1].append(value_427)
                                value_428 = "internal/update"
                                value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
                                _stmt_stack[-1].append(value_429)
                                value_430 = _Cell(value_429)
                                _stmt_stack[-1].append(value_430)
                                value_431 = local_t2p_l1689_c3f853fbdd_26
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432)
                                _stmt_stack[-1].append(value_433)
                                value_434 = _Cell(value_433)
                                _stmt_stack[-1].append(value_434)
                                value_435 = local_t2p_l1694_652d4f0a7a_46
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                value_437 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_436)
                                _stmt_stack[-1].append(value_437)
                                value_438 = _Cell(value_437)
                                _stmt_stack[-1].append(value_438)
                                value_439 = _roots.keep(_Vector([value_427, value_430, value_434, value_438], 4))
                                local_t2p_l1723_8c3b309948_439 = _roots.bind(_Cell(value_439))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_441 = _roots.keep(local_t2p_l1723_8c3b309948_439)
                            value_442 = value_441
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_419, value_421, value_423, value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = value_444
                    value_397 = value_445
                else:
                    value_446 = local_t2p_l1694_652d4f0a7a_46
                    value_447 = _Cell(value_446)
                    _stmt_stack[-1].append(value_447)
                    value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_447)
                    _stmt_stack[-1].append(value_448)
                    value_449 = _Cell(value_448)
                    _stmt_stack[-1].append(value_449)
                    value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_450)
                    value_451 = _Cell(value_450)
                    _stmt_stack[-1].append(value_451)
                    with _roots.heap.scope_context:
                        try:
                            value_452 = _Vector([], 0)
                            local_t2p_l1724_6f8d172757_452 = _roots.bind(_Cell(value_452))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_454 = _roots.keep(local_t2p_l1724_6f8d172757_452)
                        value_455 = value_454
                    value_456 = _Cell(value_455)
                    _stmt_stack[-1].append(value_456)
                    value_457 = _Cell("restart")
                    _stmt_stack[-1].append(value_457)
                    value_458 = _Cell(True)
                    _stmt_stack[-1].append(value_458)
                    value_459 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_449, value_451, value_456, value_457, value_458)
                    _stmt_stack[-1].append(value_459)
                    value_397 = value_459
                value_460 = _Cell(value_397)
                _stmt_stack[-1].append(value_460)
                value_461 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_391, value_460)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_462 = local_t2p_l1696_7c082f9cd6_54
                value_463 = _Cell(value_462)
                _stmt_stack[-1].append(value_463)
                value_464 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_463)
                _stmt_stack[-1].append(value_464)
                value_465 = _Cell(value_464)
                _stmt_stack[-1].append(value_465)
                value_466 = _Cell("undefined")
                _stmt_stack[-1].append(value_466)
                value_467 = _Cell(True)
                _stmt_stack[-1].append(value_467)
                value_468 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_466, value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_465, value_469)
                value_471 = value_470
                value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_471,))
                _stmt_stack[-1].append(value_472)
                value_473 = _Cell(value_472)
                _stmt_stack[-1].append(value_473)
                value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_473)
                if value_474:
                    _stmt_stack.append([])
                    try:
                        value_475 = local_t2p_l1695_0aae7a2891_50
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell(value_477)
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = _Vector([], 0)
                                local_t2p_l1725_8f6917fb6b_481 = _roots.bind(_Cell(value_481))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_483 = _roots.keep(local_t2p_l1725_8f6917fb6b_481)
                            value_484 = value_483
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell("publish")
                        _stmt_stack[-1].append(value_486)
                        value_487 = _Cell(True)
                        _stmt_stack[-1].append(value_487)
                        value_488 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_478, value_480, value_485, value_486, value_487)
                        _stmt_stack[-1].append(value_488)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_489)
                        return value_489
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
                value_490 = local_t2p_l1697_c311290fba_58
                value_491 = _Cell(value_490)
                _stmt_stack[-1].append(value_491)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_492 = _Cell("Promise")
                                _stmt_stack[-1].append(value_492)
                                value_493 = _Cell(True)
                                _stmt_stack[-1].append(value_493)
                                value_494 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_492, value_493)
                                _stmt_stack[-1].append(value_494)
                                local_t2p_l1726_00abcf0e1f_494 = value_494
                                _roots.scopes[-1].append(local_t2p_l1726_00abcf0e1f_494)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_496 = local_t2p_l1726_00abcf0e1f_494
                                value_497 = _Cell(value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = "resolve"
                                value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                                _stmt_stack[-1].append(value_499)
                                value_500 = _Cell(value_499)
                                _stmt_stack[-1].append(value_500)
                                value_501 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_497, value_500)
                                _stmt_stack[-1].append(value_501)
                                local_t2p_l1727_5c9ab8bba3_501 = value_501
                                _roots.scopes[-1].append(local_t2p_l1727_5c9ab8bba3_501)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_503 = local_t2p_l1726_00abcf0e1f_494
                                value_504 = _Cell(value_503)
                                _stmt_stack[-1].append(value_504)
                                value_505 = local_t2p_l1727_5c9ab8bba3_501
                                value_506 = _Cell(value_505)
                                _stmt_stack[-1].append(value_506)
                                value_507 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_504, value_506)
                                _stmt_stack[-1].append(value_507)
                                local_t2p_l1728_bc9a76fea5_507 = value_507
                                _roots.scopes[-1].append(local_t2p_l1728_bc9a76fea5_507)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_509 = local_t2p_l1728_bc9a76fea5_507
                            value_510 = _Cell(value_509)
                            _stmt_stack[-1].append(value_510)
                            value_511 = local_t2p_l1726_00abcf0e1f_494
                            value_512 = _Cell(value_511)
                            _stmt_stack[-1].append(value_512)
                            value_513 = local_t2p_l1727_5c9ab8bba3_501
                            value_514 = _Cell(value_513)
                            _stmt_stack[-1].append(value_514)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_515 = local_t2p_l1696_7c082f9cd6_54
                                    value_516 = _Cell(value_515)
                                    _stmt_stack[-1].append(value_516)
                                    value_517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_516)
                                    _stmt_stack[-1].append(value_517)
                                    value_518 = _Cell(value_517)
                                    _stmt_stack[-1].append(value_518)
                                    value_519 = _roots.keep(_Vector([value_518], 1))
                                    local_t2p_l1729_d5fb8267a7_519 = _roots.bind(_Cell(value_519))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_521 = _roots.keep(local_t2p_l1729_d5fb8267a7_519)
                                value_522 = value_521
                            value_523 = _Cell(value_522)
                            _stmt_stack[-1].append(value_523)
                            value_524 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_510, value_512, value_514, value_523)
                            _stmt_stack[-1].append(value_524)
                            value_525 = value_524
                        local_t2p_l1730_05bb28ad5a_525 = value_525
                        _roots.scopes[-1].append(local_t2p_l1730_05bb28ad5a_525)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_527 = local_t2p_l1730_05bb28ad5a_525
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = "then"
                        value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_528, value_531)
                        _stmt_stack[-1].append(value_532)
                        local_t2p_l1731_c24e0893ea_532 = value_532
                        _roots.scopes[-1].append(local_t2p_l1731_c24e0893ea_532)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_534 = local_t2p_l1730_05bb28ad5a_525
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        value_536 = local_t2p_l1731_c24e0893ea_532
                        value_537 = _Cell(value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_535, value_537)
                        _stmt_stack[-1].append(value_538)
                        local_t2p_l1732_87c7f8248c_538 = value_538
                        _roots.scopes[-1].append(local_t2p_l1732_87c7f8248c_538)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_540 = local_t2p_l1732_87c7f8248c_538
                    value_541 = _Cell(value_540)
                    _stmt_stack[-1].append(value_541)
                    value_542 = local_t2p_l1730_05bb28ad5a_525
                    value_543 = _Cell(value_542)
                    _stmt_stack[-1].append(value_543)
                    value_544 = local_t2p_l1731_c24e0893ea_532
                    value_545 = _Cell(value_544)
                    _stmt_stack[-1].append(value_545)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_546 = local_t2p_l1695_0aae7a2891_50
                            value_547 = _Cell(value_546)
                            _stmt_stack[-1].append(value_547)
                            value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547)
                            _stmt_stack[-1].append(value_548)
                            value_549 = _Cell(value_548)
                            _stmt_stack[-1].append(value_549)
                            value_550 = _roots.keep(_Vector([value_549], 1))
                            local_t2p_l1733_9f592727ef_550 = _roots.bind(_Cell(value_550))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_552 = _roots.keep(local_t2p_l1733_9f592727ef_550)
                        value_553 = value_552
                    value_554 = _Cell(value_553)
                    _stmt_stack[-1].append(value_554)
                    value_555 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_541, value_543, value_545, value_554)
                    _stmt_stack[-1].append(value_555)
                    value_556 = value_555
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_491, value_557)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_559 = local_t2p_l1697_c311290fba_58
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        value_561 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_560)
                        _stmt_stack[-1].append(value_561)
                        local_t2p_l1734_7752b93034_561 = value_561
                        _roots.scopes[-1].append(local_t2p_l1734_7752b93034_561)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_563 = local_t2p_l1734_7752b93034_561
                        value_564 = _Cell(value_563)
                        _stmt_stack[-1].append(value_564)
                        value_565 = "catch"
                        value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_565,))
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(value_566)
                        _stmt_stack[-1].append(value_567)
                        value_568 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_564, value_567)
                        _stmt_stack[-1].append(value_568)
                        local_t2p_l1735_548abfbf50_568 = value_568
                        _roots.scopes[-1].append(local_t2p_l1735_548abfbf50_568)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_570 = local_t2p_l1734_7752b93034_561
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = local_t2p_l1735_548abfbf50_568
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_571, value_573)
                        _stmt_stack[-1].append(value_574)
                        local_t2p_l1736_d5257b47c1_574 = value_574
                        _roots.scopes[-1].append(local_t2p_l1736_d5257b47c1_574)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_576 = local_t2p_l1736_d5257b47c1_574
                    value_577 = _Cell(value_576)
                    _stmt_stack[-1].append(value_577)
                    value_578 = local_t2p_l1734_7752b93034_561
                    value_579 = _Cell(value_578)
                    _stmt_stack[-1].append(value_579)
                    value_580 = local_t2p_l1735_548abfbf50_568
                    value_581 = _Cell(value_580)
                    _stmt_stack[-1].append(value_581)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_582 = _Cell("")
                            _stmt_stack[-1].append(value_582)
                            value_583 = _Cell(0.0)
                            _stmt_stack[-1].append(value_583)
                            value_584 = _Cell("")
                            _stmt_stack[-1].append(value_584)
                            value_585 = _Cell(False)
                            _stmt_stack[-1].append(value_585)
                            value_586 = _Cell(True)
                            _stmt_stack[-1].append(value_586)
                            value_587 = local_t2p_l1681_d4ba3146b3_0.get()
                            _stmt_stack[-1].append(value_587)
                            value_588 = _Cell(value_587)
                            _stmt_stack[-1].append(value_588)
                            def value_589(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_590 = capture0.get()
                                    value_591 = _Cell(value_590)
                                    return value_589(value_591)
                                return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2870_344208d2c4), (state, capture0,))
                            value_592 = _roots.keep(value_589(value_588))
                            value_593 = _Cell(value_592)
                            _stmt_stack[-1].append(value_593)
                            value_594 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_582, value_583, value_584, value_585, value_586, value_593)
                            _stmt_stack[-1].append(value_594)
                            value_595 = _Cell(value_594)
                            _stmt_stack[-1].append(value_595)
                            value_596 = _roots.keep(_Vector([value_595], 1))
                            local_t2p_l1737_c8d83a8490_596 = _roots.bind(_Cell(value_596))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_598 = _roots.keep(local_t2p_l1737_c8d83a8490_596)
                        value_599 = value_598
                    value_600 = _Cell(value_599)
                    _stmt_stack[-1].append(value_600)
                    value_601 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_577, value_579, value_581, value_600)
                    _stmt_stack[-1].append(value_601)
                    value_602 = value_601
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_603 = local_t2p_l1697_c311290fba_58
                value_604 = _Cell(value_603)
                _stmt_stack[-1].append(value_604)
                value_605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_604)
                _stmt_stack[-1].append(value_605)
                _roots.operands[0].append(value_605)
                return value_605
            except (_Return, _Thrown) as _stmt_error:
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
                value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_606)
                return value_606
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a(state, local_t2p_l1798_f92d3c0738_0, local_t2p_l1799_9a9d270da1_1, local_t2p_l1800_9f6d11f8b0_2, local_t2p_l1801_9eb8df6596_3, local_t2p_l1802_17c11b5b6a_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a = True
    with state._heap.frame(state, (local_t2p_l1798_f92d3c0738_0, local_t2p_l1799_9a9d270da1_1, local_t2p_l1800_9f6d11f8b0_2, local_t2p_l1801_9eb8df6596_3, local_t2p_l1802_17c11b5b6a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1802_17c11b5b6a_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
