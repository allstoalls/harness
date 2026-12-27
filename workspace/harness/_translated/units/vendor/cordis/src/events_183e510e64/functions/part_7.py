# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf = False
def fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_adc6ddd27694, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l18_8601e4b9fd_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l18_8601e4b9fd_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085 = False
def fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085, unit_0dd3dce74113, unit_2ae09099f07c, unit_3ab0ee1a2b48, unit_5f1acd6a945c, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Context")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./context.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4(state)
                    def clone():
                        return value_10()
                    return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_module_r_d3d60843b4), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("resolveConfig")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./fiber.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4(state)
                    def clone():
                        return value_17()
                    return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state)
                    def clone():
                        return value_24()
                    return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("isObject")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state)
                    def clone():
                        return value_31()
                    return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("symbols")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state)
                    def clone():
                        return value_38()
                    return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42], 6))
                local_t2p_l20_414de710bd_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l20_414de710bd_43
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af = False
def fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af, unit_1b02ac5f846c, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_d as unit_1b02ac5f846c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_933_ad0de0b2af = True
    with state._heap.frame(state, (local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, local_t2p_l143_6d81c35155_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l141_870182163f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l142_7614050236_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l143_6d81c35155_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l143_6d81c35155_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_1b02ac5f846c.fn_vendor_cordis_src_events_ts_t2p_method_9_cfe9e4cdf8(state, value_5, value_7, value_12, value_17)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_10_34a2362d4e = False
def fn_vendor_cordis_src_events_ts_t2p_async_10_34a2362d4e(state, local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_10_34a2362d4e"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_34a2362d4e, unit_930ccb153bdb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_34a2362d4e:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_10_34a2362d4e = True
    with state._heap.frame(state, (local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l224_cf6aece5de_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l224_cf6aece5de_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:10033:10037:parameterInput")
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
                value_13 = local_t2p_l224_cf6aece5de_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l221_d6c300ab65_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l222_6f0d581dde_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l223_5ab93ccfa9_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_10_96ef4ccd41(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_10_96ef4ccd41, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_10_96ef4ccd41), (state, capture0, capture1, capture2,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465 = False
def fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465(state, local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4, local_t2p_l292_88a9b18506_5):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465, unit_0dd3dce74113, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_110_ecc9d98465 = True
    with state._heap.frame(state, (local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4, local_t2p_l292_88a9b18506_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l287_01dde00aec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l288_8122bdc4d3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l292_88a9b18506_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l289_4cb4af9464_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l290_3751000242_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l292_88a9b18506_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_fn_11036_5d9826422b(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2(state, local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2, unit_51fda80c043a, unit_a28d0c353178, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_0bd5a8fbf2 = True
    with state._heap.frame(state, (local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l394_ee865972b1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l394_ee865972b1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:11467:11483:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_9, value_10)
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
                value_14 = local_t2p_l394_ee865972b1_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l393_684f42a4bb_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_74242fc410(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_74242fc410, invoke, clone, state._function_code(unit_b0415463b923.fn_vendor_cordis_src_events_ts_t2p_async_11_74242fc410), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_95df873ff8 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_95df873ff8(state, local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_95df873ff8"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_95df873ff8, unit_2ae09099f07c, unit_a28d0c353178, unit_de618a50001c, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_95df873ff8:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_95df873ff8 = True
    with state._heap.frame(state, (local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l404_5f22ac6c13_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("@t2:async:11467:11483:arrayPattern")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l404_5f22ac6c13_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_4, value_5, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l404_5f22ac6c13_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l403_6b35d8057f_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_11_742b9c9f8b(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_11_742b9c9f8b, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_11_742b9c9f8b), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l404_5f22ac6c13_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l403_6b35d8057f_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0):
                    def invoke(argument1):
                        return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d(state, capture0, _Cell(argument1))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        return value_27(value_29)
                    return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_c78ec3165d), (state, capture0,))
                value_30 = _roots.keep(value_27(value_26))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_31)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_3687cb784f = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_3687cb784f(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_3687cb784f"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_3687cb784f, unit_a28d0c353178, unit_f04bce8feb40
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_3687cb784f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_3687cb784f = True
    with state._heap.frame(state, (local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l414_2e85eb511f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("args_11442")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l414_2e85eb511f_1.get()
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
                value_11 = local_t2p_l414_2e85eb511f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l413_db0194291d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_async_11_bea058854d), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e = False
def fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e(state, local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e, unit_b23a9ebe5ff3, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_119_4e120d330e = True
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
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArgsFrom_100569____7ec8c85c6d(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_method_1_fcfcb0dbc4(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_135_beef4b68d9 = False
def fn_vendor_cordis_src_events_ts_t2p_call_135_beef4b68d9(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_7):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_135_beef4b68d9"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_135_beef4b68d9, unit_98b689c1db8d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_135_beef4b68d9:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_135_beef4b68d9 = True
    with state._heap.frame(state, (local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1, local_t2p_l547_9596fa1b52_2, local_t2p_l548_ea772ff224_3, local_t2p_l549_ee579b0f4e_4, local_t2p_l550_f2642d36b1_5, local_t2p_l551_4aa9d21e64_6, local_t2p_l552_26016538c9_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l545_923cc8f8e1_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l546_a6850d7b55_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l547_9596fa1b52_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l548_ea772ff224_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l552_26016538c9_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l549_ee579b0f4e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l550_f2642d36b1_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_fn_13532_ff4a0bc668(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_133_e0cdc470d4 = False
def fn_vendor_cordis_src_events_ts_t2p_call_133_e0cdc470d4(state, local_t2p_l574_0796ad2be3_0, local_t2p_l575_47f4bb310b_1, local_t2p_l576_40d0b7954d_2, local_t2p_l577_ad277bd12b_3, local_t2p_l578_3cf192e1e4_4, local_t2p_l579_5663c96628_5, local_t2p_l580_2e3b90f1e5_6, local_t2p_l581_a21ccbd132_7, local_t2p_l582_9d7e92cd4c_8, local_t2p_l583_86a49d153c_9):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_133_e0cdc470d4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_133_e0cdc470d4, unit_340e9d87ecfb
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_133_e0cdc470d4:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_a as unit_340e9d87ecfb
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_133_e0cdc470d4 = True
    with state._heap.frame(state, (local_t2p_l574_0796ad2be3_0, local_t2p_l575_47f4bb310b_1, local_t2p_l576_40d0b7954d_2, local_t2p_l577_ad277bd12b_3, local_t2p_l578_3cf192e1e4_4, local_t2p_l579_5663c96628_5, local_t2p_l580_2e3b90f1e5_6, local_t2p_l581_a21ccbd132_7, local_t2p_l582_9d7e92cd4c_8, local_t2p_l583_86a49d153c_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l574_0796ad2be3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l575_47f4bb310b_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l576_40d0b7954d_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l577_ad277bd12b_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l578_3cf192e1e4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l579_5663c96628_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l583_86a49d153c_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l580_2e3b90f1e5_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l581_a21ccbd132_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_340e9d87ecfb.fn_vendor_cordis_src_events_ts_t2p_fn_13381_77f634bbd3(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea = False
def fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea(state, local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea, unit_8bbb157562b1, unit_98b689c1db8d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_153_da06a63cea = True
    with state._heap.frame(state, (local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l685_bed57af6b0_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l686_92366ffb5a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l687_bc56bf406b_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l687_bc56bf406b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l687_bc56bf406b_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(2.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_method_1_05843c409f(state, value_5, value_7, value_12, value_17, value_22)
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

_linked_fn_vendor_cordis_src_events_ts_EventsServic_2a989cf5f1 = False
def fn_vendor_cordis_src_events_ts_EventsServic_2a989cf5f1(state):
    "Generated function: fn_vendor_cordis_src_events_ts_EventsServic_2a989cf5f1"
    global _linked_fn_vendor_cordis_src_events_ts_EventsServic_2a989cf5f1, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_EventsServic_2a989cf5f1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_EventsServic_2a989cf5f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("EventsService")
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

_linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0 = False
def fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0"
    global _linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0, unit_b0415463b923
    if not _linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_1 as unit_b0415463b923
        _linked_fn_vendor_cordis_src_events_ts__initializat_b5791a9ef0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_b0415463b923.fn_vendor_cordis_src_events_ts__initializat_eea4edd578(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
