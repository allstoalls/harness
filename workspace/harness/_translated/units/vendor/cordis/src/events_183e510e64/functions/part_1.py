# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6, unit_0dd3dce74113, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_d52fb743b474, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f25d3cf476a5, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6 = True
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("vendor_cordis_src_events_ts:307")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("aggregate")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(2.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_3, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l156_cfe87aebb9_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("name_9530")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l156_cfe87aebb9_1.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell("errors_9737")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l157_50fb04dc1b_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_24)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_26 = local_t2p_l157_50fb04dc1b_24
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = "map"
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l158_d72a5b5a82_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_31)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_33 = local_t2p_l157_50fb04dc1b_24
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l158_d72a5b5a82_31
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l159_6525af1b89_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = local_t2p_l159_6525af1b89_37
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l157_50fb04dc1b_24
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l158_d72a5b5a82_31
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_45 = _Cell("")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(True)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l155_a896252f35_0.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    def value_52(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_53 = capture0.get()
                                            value_54 = _Cell(value_53)
                                            return value_52(value_54)
                                        return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e), (state, capture0,))
                                    value_55 = _roots.keep(value_52(value_51))
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_45, value_46, value_47, value_48, value_49, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _roots.keep(_Vector([value_58], 1))
                                    local_t2p_l160_dba3228c45_59 = _roots.bind(_Cell(value_59))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l160_dba3228c45_59)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = value_64
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _roots.keep(_Vector([value_20, value_66], 2))
                        local_t2p_l161_56399994a4_67 = _roots.bind(_Cell(value_67))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l161_56399994a4_67)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("aggregate")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(True)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_71, value_72, value_73)
                _stmt_stack[-1].append(value_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l156_cfe87aebb9_1.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l155_a896252f35_0.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                def value_79(capture0):
                    def invoke(argument1):
                        return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578(state, capture0, _Cell(argument1))
                    def clone():
                        value_80 = capture0.get()
                        value_81 = _Cell(value_80)
                        return value_79(value_81)
                    return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578), (state, capture0,))
                value_82 = _roots.keep(value_79(value_78))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_76, value_83)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8(state, local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8 = True
    with state._heap.frame(state, (local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l383_c3ad26a57c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("hooks_11067")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l383_c3ad26a57c_1.get()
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
                value_11 = local_t2p_l383_c3ad26a57c_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l382_eec980ca0d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e = True
    with state._heap.frame(state, (local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l403_6b35d8057f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("thisArg_11058")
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
                value_9 = local_t2p_l403_6b35d8057f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("hooks_11067")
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
                value_15 = local_t2p_l403_6b35d8057f_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l402_f15f260e94_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7), (state, capture0,))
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

_linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578 = False
def fn_vendor_cordis_src_events_ts__initializat_eea4edd578(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts__initializat_eea4edd578"
    global _linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578, unit_2e5ff991553d, unit_5f1acd6a945c, unit_6c6a998cfa17, unit_d52fb743b474, unit_d8d0bbb06088, unit_f04bce8feb40, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578 = True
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
                def value_3():
                    def invoke():
                        return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf(state)
                    def clone():
                        return value_3()
                    return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8(state)
                    def clone():
                        return value_6()
                    return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8), (state, ))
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
                value_10 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1(state)
                    def clone():
                        return value_12()
                    return _Function(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1, invoke, clone, state._function_code(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085(state)
                    def clone():
                        return value_15()
                    return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085), (state, ))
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
                value_19 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/events.ts")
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

_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b = True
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
