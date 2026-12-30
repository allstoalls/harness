# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91(state, local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3, local_t2p_l157_50fb04dc1b_4):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91, unit_c5fed1039dd5, unit_f182af95c2a4
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_3 as unit_f182af95c2a4
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91 = True
    with state._heap.frame(state, (local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3, local_t2p_l157_50fb04dc1b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l153_32630c5be0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l157_50fb04dc1b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l154_d6377fcd0c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l155_a896252f35_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l157_50fb04dc1b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_fn_789__5d80c7324e(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32(state, local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, local_t2p_l295_2000fa4f39_4):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32, unit_0d6800c00f43, unit_c5fed1039dd5
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32 = True
    with state._heap.frame(state, (local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, local_t2p_l295_2000fa4f39_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l291_5809a249c8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l295_2000fa4f39_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l292_88a9b18506_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l293_f687b2b006_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l294_45012bf809_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l295_2000fa4f39_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l476_ffeb3cef7b_3, local_t2p_l477_c38470c0d3_4, local_t2p_l478_ae37251f97_5, local_t2p_l479_05409d6a8c_6, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5d9771473774, unit_5f1acd6a945c, unit_5f3557233179, unit_609d2319c44d, unit_63eca28218a2, unit_73e301235121, unit_7ea42d348ed7, unit_8bbb157562b1, unit_968afcee9ac7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0e25d4f9ffb, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4e99c0a77c5, unit_c5fed1039dd5, unit_cf49a410868e, unit_d79bc5f7d0bd, unit_dbeee1d3e2c3, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_4 as unit_63eca28218a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_c as unit_7ea42d348ed7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_2 as unit_968afcee9ac7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_6 as unit_b4e99c0a77c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b = True
    with state._heap.frame(state, (local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l476_ffeb3cef7b_3, local_t2p_l477_c38470c0d3_4, local_t2p_l478_ae37251f97_5, local_t2p_l479_05409d6a8c_6, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("check")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l482_951451dd01_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l482_951451dd01_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l482_951451dd01_12.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("check")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(2.0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l480_3616a0eccc_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l481_b96326ab50_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        return value_30(value_33, value_36)
                    return _Function(unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769, invoke, clone, state._function_code(unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769), (state, capture0, capture1,))
                value_37 = _roots.keep(value_30(value_27, value_29))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_21, value_22, value_23, value_24, value_25, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_20, value_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l480_3616a0eccc_7.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l481_b96326ab50_8.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_43, value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = True
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        raise _Return(value_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_53 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("isVolatile")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("isVolatile")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_54, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = local_t2p_l480_3616a0eccc_7.get()
                                value_62 = _Cell(value_61)
                                value_63 = _Vector([value_62], 1)
                                local_t2p_l483_22f2ebc3d5_63 = _roots.bind(_Cell(value_63))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = _roots.keep(local_t2p_l483_22f2ebc3d5_63)
                            value_66 = value_65
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("isVolatile")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(True)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_58, value_60, value_67, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l484_6f79ce13b2_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l484_6f79ce13b2_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l484_6f79ce13b2_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                    if value_74:
                        value_76 = local_t2p_l484_6f79ce13b2_70
                        value_75 = value_76
                    else:
                        value_77 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("isVolatile")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("isVolatile")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_78, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        with _roots.heap.scope_context:
                            try:
                                value_85 = local_t2p_l481_b96326ab50_8.get()
                                value_86 = _Cell(value_85)
                                value_87 = _Vector([value_86], 1)
                                local_t2p_l485_5c45851d91_87 = _roots.bind(_Cell(value_87))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_89 = _roots.keep(local_t2p_l485_5c45851d91_87)
                            value_90 = value_89
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("isVolatile")
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(True)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_82, value_84, value_91, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_75 = value_94
                    value_95 = _roots.keep(value_75)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                if value_97:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_98 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell("isVolatile")
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell("isVolatile")
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_99, value_100, value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                with _roots.heap.scope_context:
                                    try:
                                        value_106 = local_t2p_l480_3616a0eccc_7.get()
                                        value_107 = _Cell(value_106)
                                        value_108 = _Vector([value_107], 1)
                                        local_t2p_l486_cac44bebe9_108 = _roots.bind(_Cell(value_108))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_110 = _roots.keep(local_t2p_l486_cac44bebe9_108)
                                    value_111 = value_110
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell("isVolatile")
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(True)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_103, value_105, value_112, value_113, value_114)
                                _stmt_stack[-1].append(value_115)
                                local_t2p_l487_b0a398fc1c_115 = value_115
                                _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_115)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_117 = local_t2p_l487_b0a398fc1c_115
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                            if value_119:
                                value_121 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("isVolatile")
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell("isVolatile")
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_122, value_123, value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                with _roots.heap.scope_context:
                                    try:
                                        value_129 = local_t2p_l481_b96326ab50_8.get()
                                        value_130 = _Cell(value_129)
                                        value_131 = _Vector([value_130], 1)
                                        local_t2p_l488_78b76163f2_131 = _roots.bind(_Cell(value_131))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_133 = _roots.keep(local_t2p_l488_78b76163f2_131)
                                    value_134 = value_133
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell("isVolatile")
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(True)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_126, value_128, value_135, value_136, value_137)
                                _stmt_stack[-1].append(value_138)
                                value_120 = value_138
                            else:
                                value_139 = local_t2p_l487_b0a398fc1c_115
                                value_120 = value_139
                            value_140 = _roots.keep(value_120)
                        raise _Return(value_140)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l473_c953517ffb_0.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                        value_144 = not (value_143)
                        value_145 = value_144
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l489_42336b02b8_146 = _roots.bind(_Cell(value_146))
                    except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            try:
                                value_148 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_148:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_149 = local_t2p_l489_42336b02b8_146.get()
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                                    if value_151:
                                        def value_152():
                                            with _roots.heap.statement_context:
                                                value_153 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = _Cell(value_153)
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = _Cell("isNullable")
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell("isNullable")
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_154, value_155, value_156)
                                                _stmt_stack[-1].append(value_157)
                                                value_158 = _Cell(value_157)
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _stmt_stack[-1].append(value_160)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_161 = local_t2p_l480_3616a0eccc_7.get()
                                                        value_162 = _Cell(value_161)
                                                        value_163 = _Vector([value_162], 1)
                                                        local_t2p_l490_58e23165ad_163 = _roots.bind(_Cell(value_163))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_165 = _roots.keep(local_t2p_l490_58e23165ad_163)
                                                    value_166 = value_165
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = _Cell("isNullable")
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = _Cell(True)
                                                _stmt_stack[-1].append(value_169)
                                                value_170 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_158, value_160, value_167, value_168, value_169)
                                                _stmt_stack[-1].append(value_170)
                                                local_t2p_l489_42336b02b8_146.value = value_170
                                        value_152()
                                    else:
                                        def value_171():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_171()
                                with _roots.heap.statement_context:
                                    value_172 = local_t2p_l489_42336b02b8_146.get()
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_173)
                                    if value_174:
                                        def value_175():
                                            with _roots.heap.statement_context:
                                                value_176 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = _Cell(value_176)
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = _Cell("isNullable")
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = _Cell("isNullable")
                                                _stmt_stack[-1].append(value_179)
                                                value_180 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_177, value_178, value_179)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = _Cell(value_180)
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_182)
                                                value_183 = _Cell(value_182)
                                                _stmt_stack[-1].append(value_183)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_184 = local_t2p_l481_b96326ab50_8.get()
                                                        value_185 = _Cell(value_184)
                                                        value_186 = _Vector([value_185], 1)
                                                        local_t2p_l491_126243e8fb_186 = _roots.bind(_Cell(value_186))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_188 = _roots.keep(local_t2p_l491_126243e8fb_186)
                                                    value_189 = value_188
                                                value_190 = _Cell(value_189)
                                                _stmt_stack[-1].append(value_190)
                                                value_191 = _Cell("isNullable")
                                                _stmt_stack[-1].append(value_191)
                                                value_192 = _Cell(True)
                                                _stmt_stack[-1].append(value_192)
                                                value_193 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_181, value_183, value_190, value_191, value_192)
                                                _stmt_stack[-1].append(value_193)
                                                local_t2p_l489_42336b02b8_146.value = value_193
                                        value_175()
                                    else:
                                        def value_194():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_194()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_195 = local_t2p_l489_42336b02b8_146.get()
                    _stmt_stack[-1].append(value_195)
                    value_196 = value_195
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_197)
                if value_198:
                    _stmt_stack.append([])
                    try:
                        value_199 = True
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_199,))
                        _stmt_stack[-1].append(value_200)
                        raise _Return(value_200)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l480_3616a0eccc_7.get()
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_202)
                        value_204 = value_203
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l481_b96326ab50_8.get()
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_208)
                        value_210 = value_209
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_206, value_212)
                        value_214 = not (value_213)
                        value_215 = value_214
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
                        _stmt_stack[-1].append(value_216)
                        local_t2p_l492_e3178678e3_216 = _roots.bind(_Cell(value_216))
                    except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            try:
                                value_218 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_218:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_219 = local_t2p_l492_e3178678e3_216.get()
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_220)
                                    value_222 = not (value_221)
                                    if value_222:
                                        def value_223():
                                            with _roots.heap.statement_context:
                                                value_224 = local_t2p_l480_3616a0eccc_7.get()
                                                _stmt_stack[-1].append(value_224)
                                                value_225 = _Cell(value_224)
                                                _stmt_stack[-1].append(value_225)
                                                value_226 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_225)
                                                value_227 = value_226
                                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                                _stmt_stack[-1].append(value_228)
                                                value_229 = _Cell(value_228)
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = "object"
                                                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                                _stmt_stack[-1].append(value_231)
                                                value_232 = _Cell(value_231)
                                                _stmt_stack[-1].append(value_232)
                                                value_233 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_229, value_232)
                                                value_234 = not (value_233)
                                                value_235 = value_234
                                                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_235,))
                                                _stmt_stack[-1].append(value_236)
                                                local_t2p_l492_e3178678e3_216.value = value_236
                                        value_223()
                                    else:
                                        def value_237():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_237()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_238 = local_t2p_l492_e3178678e3_216.get()
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_239)
                                    value_241 = not (value_240)
                                    if value_241:
                                        def value_242():
                                            with _roots.heap.statement_context:
                                                value_243 = local_t2p_l480_3616a0eccc_7.get()
                                                _stmt_stack[-1].append(value_243)
                                                value_244 = _Cell(value_243)
                                                _stmt_stack[-1].append(value_244)
                                                value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_244)
                                                value_246 = not (value_245)
                                                value_247 = value_246
                                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                                _stmt_stack[-1].append(value_248)
                                                local_t2p_l492_e3178678e3_216.value = value_248
                                        value_242()
                                    else:
                                        def value_249():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_249()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_250 = local_t2p_l492_e3178678e3_216.get()
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_251)
                                    value_253 = not (value_252)
                                    if value_253:
                                        def value_254():
                                            with _roots.heap.statement_context:
                                                value_255 = local_t2p_l481_b96326ab50_8.get()
                                                _stmt_stack[-1].append(value_255)
                                                value_256 = _Cell(value_255)
                                                _stmt_stack[-1].append(value_256)
                                                value_257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_256)
                                                value_258 = not (value_257)
                                                value_259 = value_258
                                                value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_259,))
                                                _stmt_stack[-1].append(value_260)
                                                local_t2p_l492_e3178678e3_216.value = value_260
                                        value_254()
                                    else:
                                        def value_261():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_261()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_262 = local_t2p_l492_e3178678e3_216.get()
                    _stmt_stack[-1].append(value_262)
                    value_263 = value_262
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_264)
                if value_265:
                    _stmt_stack.append([])
                    try:
                        value_266 = False
                        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_266,))
                        _stmt_stack[-1].append(value_267)
                        raise _Return(value_267)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_268 = local_t2p_l474_1c07885d0b_1.get()
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        local_t2p_l493_fa8f39ed4f_270 = value_270
                        _roots.scopes[-1].append(local_t2p_l493_fa8f39ed4f_270)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_272 = local_t2p_l493_fa8f39ed4f_270
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = "has"
                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_273, value_276)
                        _stmt_stack[-1].append(value_277)
                        local_t2p_l494_ab787e6efb_277 = value_277
                        _roots.scopes[-1].append(local_t2p_l494_ab787e6efb_277)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_279 = local_t2p_l493_fa8f39ed4f_270
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = local_t2p_l494_ab787e6efb_277
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_280, value_282)
                        _stmt_stack[-1].append(value_283)
                        local_t2p_l495_67f356c5ec_283 = value_283
                        _roots.scopes[-1].append(local_t2p_l495_67f356c5ec_283)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_285 = local_t2p_l495_67f356c5ec_283
                    value_286 = _Cell(value_285)
                    _stmt_stack[-1].append(value_286)
                    value_287 = local_t2p_l493_fa8f39ed4f_270
                    value_288 = _Cell(value_287)
                    _stmt_stack[-1].append(value_288)
                    value_289 = local_t2p_l494_ab787e6efb_277
                    value_290 = _Cell(value_289)
                    _stmt_stack[-1].append(value_290)
                    with _roots.heap.scope_context:
                        try:
                            value_291 = local_t2p_l480_3616a0eccc_7.get()
                            value_292 = _Cell(value_291)
                            value_293 = _Vector([value_292], 1)
                            local_t2p_l496_5b2a6fdfe1_293 = _roots.bind(_Cell(value_293))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_295 = _roots.keep(local_t2p_l496_5b2a6fdfe1_293)
                        value_296 = value_295
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_286, value_288, value_290, value_297)
                    _stmt_stack[-1].append(value_298)
                    value_299 = value_298
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_300)
                if value_301:
                    _stmt_stack.append([])
                    try:
                        value_302 = False
                        value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_302,))
                        _stmt_stack[-1].append(value_303)
                        raise _Return(value_303)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_304 = local_t2p_l474_1c07885d0b_1.get()
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                        _stmt_stack[-1].append(value_306)
                        local_t2p_l497_ae6655a79d_306 = value_306
                        _roots.scopes[-1].append(local_t2p_l497_ae6655a79d_306)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_308 = local_t2p_l497_ae6655a79d_306
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = "add"
                        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_309, value_312)
                        _stmt_stack[-1].append(value_313)
                        local_t2p_l498_469f77a78e_313 = value_313
                        _roots.scopes[-1].append(local_t2p_l498_469f77a78e_313)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_315 = local_t2p_l497_ae6655a79d_306
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l498_469f77a78e_313
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_316, value_318)
                        _stmt_stack[-1].append(value_319)
                        local_t2p_l499_e1383f4d52_319 = value_319
                        _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_319)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_321 = local_t2p_l499_e1383f4d52_319
                    value_322 = _Cell(value_321)
                    _stmt_stack[-1].append(value_322)
                    value_323 = local_t2p_l497_ae6655a79d_306
                    value_324 = _Cell(value_323)
                    _stmt_stack[-1].append(value_324)
                    value_325 = local_t2p_l498_469f77a78e_313
                    value_326 = _Cell(value_325)
                    _stmt_stack[-1].append(value_326)
                    with _roots.heap.scope_context:
                        try:
                            value_327 = local_t2p_l480_3616a0eccc_7.get()
                            value_328 = _Cell(value_327)
                            value_329 = _Vector([value_328], 1)
                            local_t2p_l500_93817ce5d7_329 = _roots.bind(_Cell(value_329))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_331 = _roots.keep(local_t2p_l500_93817ce5d7_329)
                        value_332 = value_331
                    value_333 = _Cell(value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_322, value_324, value_326, value_333)
                    _stmt_stack[-1].append(value_334)
                    value_335 = value_334
            except (_Return, _Thrown) as _stmt_error:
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
                value_336 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_338 = local_t2p_l482_951451dd01_12.get()
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_344 = _Cell("Array")
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell(True)
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_344, value_345)
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = _Cell(value_346)
                                            _stmt_stack[-1].append(value_347)
                                            value_348 = _Cell("isArray")
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_347, value_348)
                                            _stmt_stack[-1].append(value_349)
                                            value_350 = _Cell(value_349)
                                            _stmt_stack[-1].append(value_350)
                                            value_351 = _Cell("")
                                            _stmt_stack[-1].append(value_351)
                                            value_352 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = _Cell("")
                                            _stmt_stack[-1].append(value_353)
                                            value_354 = _Cell(False)
                                            _stmt_stack[-1].append(value_354)
                                            value_355 = _Cell(True)
                                            _stmt_stack[-1].append(value_355)
                                            value_356 = local_t2p_l475_7e914a0058_2.get()
                                            _stmt_stack[-1].append(value_356)
                                            value_357 = _Cell(value_356)
                                            _stmt_stack[-1].append(value_357)
                                            def value_358(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_359 = capture0.get()
                                                    value_360 = _Cell(value_359)
                                                    return value_358(value_360)
                                                return _Function(unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4, invoke, clone, state._function_code(unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4), (state, capture0,))
                                            value_361 = _roots.keep(value_358(value_357))
                                            value_362 = _Cell(value_361)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_351, value_352, value_353, value_354, value_355, value_362)
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _Cell(value_363)
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = _roots.keep(_Vector([value_350, value_364], 2))
                                            local_t2p_l501_1fb8749e80_365 = _roots.bind(_Cell(value_365))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_367 = _roots.keep(local_t2p_l501_1fb8749e80_365)
                                        value_368 = value_367
                                    value_369 = _Cell(value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell("check")
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = _Cell(True)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_341, value_343, value_369, value_370, value_371)
                                    _stmt_stack[-1].append(value_372)
                                    local_t2p_l502_99e128b1e4_372 = _roots.bind(_Cell(value_372))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    while True:
                                        try:
                                            value_374 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_374:
                                            break
                                        try:
                                            def value_375():
                                                with _roots.heap.statement_context:
                                                    value_376 = local_t2p_l502_99e128b1e4_372.get()
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = value_376.tag
                                                    value_378 = value_377 == 0
                                                    value_379 = value_378
                                                    if not value_378:
                                                        value_380 = local_t2p_l502_99e128b1e4_372.get()
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = value_380.tag
                                                        value_382 = value_381 == 1
                                                        value_379 = value_382
                                                    if value_379:
                                                        with _roots.heap.statement_context:
                                                            value_383 = local_t2p_l482_951451dd01_12.get()
                                                            _stmt_stack[-1].append(value_383)
                                                            value_384 = _Cell(value_383)
                                                            _stmt_stack[-1].append(value_384)
                                                            value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384)
                                                            _stmt_stack[-1].append(value_385)
                                                            value_386 = _Cell(value_385)
                                                            _stmt_stack[-1].append(value_386)
                                                            value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_387)
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_389 = _Cell("vendor_cosmokit_src_types_ts:312")
                                                                    _stmt_stack[-1].append(value_389)
                                                                    value_390 = _Cell("is")
                                                                    _stmt_stack[-1].append(value_390)
                                                                    value_391 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_391)
                                                                    value_392 = _Cell("")
                                                                    _stmt_stack[-1].append(value_392)
                                                                    value_393 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_393)
                                                                    value_394 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_394)
                                                                    def value_395():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_395()
                                                                        return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                                                                    value_396 = _roots.keep(value_395())
                                                                    value_397 = _Cell(value_396)
                                                                    _stmt_stack[-1].append(value_397)
                                                                    value_398 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_389, value_390, value_391, value_392, value_393, value_394, value_397)
                                                                    _stmt_stack[-1].append(value_398)
                                                                    value_399 = _Cell(value_398)
                                                                    _stmt_stack[-1].append(value_399)
                                                                    value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_400)
                                                                    value_401 = _Cell(value_400)
                                                                    _stmt_stack[-1].append(value_401)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_402 = "Date"
                                                                            value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                                                                            value_404 = _Cell(value_403)
                                                                            value_405 = _Vector([value_404], 1)
                                                                            local_t2p_l503_ed16e6bea3_405 = _roots.bind(_Cell(value_405))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_407 = _roots.keep(local_t2p_l503_ed16e6bea3_405)
                                                                        value_408 = value_407
                                                                    value_409 = _Cell(value_408)
                                                                    _stmt_stack[-1].append(value_409)
                                                                    value_410 = _Cell("is")
                                                                    _stmt_stack[-1].append(value_410)
                                                                    value_411 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_411)
                                                                    value_412 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_399, value_401, value_409, value_410, value_411)
                                                                    _stmt_stack[-1].append(value_412)
                                                                    value_413 = _Cell(value_412)
                                                                    _stmt_stack[-1].append(value_413)
                                                                    value_414 = _Cell("")
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_415)
                                                                    value_416 = _Cell("")
                                                                    _stmt_stack[-1].append(value_416)
                                                                    value_417 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_417)
                                                                    value_418 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_418)
                                                                    def value_419():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_419()
                                                                        return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e), (state, ))
                                                                    value_420 = _roots.keep(value_419())
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_414, value_415, value_416, value_417, value_418, value_421)
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = _roots.keep(_Vector([value_413, value_423], 2))
                                                                    local_t2p_l504_6040cb87d3_424 = _roots.bind(_Cell(value_424))
                                                                value_426 = _roots.keep(local_t2p_l504_6040cb87d3_424)
                                                                value_427 = value_426
                                                            value_428 = _Cell(value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = _Cell("check")
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = _Cell(True)
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_386, value_388, value_428, value_429, value_430)
                                                            _stmt_stack[-1].append(value_431)
                                                            local_t2p_l502_99e128b1e4_372.value = value_431
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_432 = local_t2p_l502_99e128b1e4_372.get()
                                                    _stmt_stack[-1].append(value_432)
                                                    value_433 = value_432.tag
                                                    value_434 = value_433 == 0
                                                    value_435 = value_434
                                                    if not value_434:
                                                        value_436 = local_t2p_l502_99e128b1e4_372.get()
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = value_436.tag
                                                        value_438 = value_437 == 1
                                                        value_435 = value_438
                                                    if value_435:
                                                        with _roots.heap.statement_context:
                                                            value_439 = local_t2p_l482_951451dd01_12.get()
                                                            _stmt_stack[-1].append(value_439)
                                                            value_440 = _Cell(value_439)
                                                            _stmt_stack[-1].append(value_440)
                                                            value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440)
                                                            _stmt_stack[-1].append(value_441)
                                                            value_442 = _Cell(value_441)
                                                            _stmt_stack[-1].append(value_442)
                                                            value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = _Cell(value_443)
                                                            _stmt_stack[-1].append(value_444)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_445 = _Cell("vendor_cosmokit_src_types_ts:312")
                                                                    _stmt_stack[-1].append(value_445)
                                                                    value_446 = _Cell("is")
                                                                    _stmt_stack[-1].append(value_446)
                                                                    value_447 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_447)
                                                                    value_448 = _Cell("")
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_450)
                                                                    def value_451():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_451()
                                                                        return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                                                                    value_452 = _roots.keep(value_451())
                                                                    value_453 = _Cell(value_452)
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_445, value_446, value_447, value_448, value_449, value_450, value_453)
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = _Cell(value_454)
                                                                    _stmt_stack[-1].append(value_455)
                                                                    value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_456)
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_458 = "URL"
                                                                            value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
                                                                            value_460 = _Cell(value_459)
                                                                            value_461 = _Vector([value_460], 1)
                                                                            local_t2p_l505_c54c4e8bce_461 = _roots.bind(_Cell(value_461))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_463 = _roots.keep(local_t2p_l505_c54c4e8bce_461)
                                                                        value_464 = value_463
                                                                    value_465 = _Cell(value_464)
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = _Cell("is")
                                                                    _stmt_stack[-1].append(value_466)
                                                                    value_467 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_467)
                                                                    value_468 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_455, value_457, value_465, value_466, value_467)
                                                                    _stmt_stack[-1].append(value_468)
                                                                    value_469 = _Cell(value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = _Cell("")
                                                                    _stmt_stack[-1].append(value_470)
                                                                    value_471 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_471)
                                                                    value_472 = _Cell("")
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_474)
                                                                    def value_475():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_475()
                                                                        return _Function(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076, invoke, clone, state._function_code(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076), (state, ))
                                                                    value_476 = _roots.keep(value_475())
                                                                    value_477 = _Cell(value_476)
                                                                    _stmt_stack[-1].append(value_477)
                                                                    value_478 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_470, value_471, value_472, value_473, value_474, value_477)
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = _Cell(value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    value_480 = _roots.keep(_Vector([value_469, value_479], 2))
                                                                    local_t2p_l506_edb8dfdf9f_480 = _roots.bind(_Cell(value_480))
                                                                value_482 = _roots.keep(local_t2p_l506_edb8dfdf9f_480)
                                                                value_483 = value_482
                                                            value_484 = _Cell(value_483)
                                                            _stmt_stack[-1].append(value_484)
                                                            value_485 = _Cell("check")
                                                            _stmt_stack[-1].append(value_485)
                                                            value_486 = _Cell(True)
                                                            _stmt_stack[-1].append(value_486)
                                                            value_487 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_442, value_444, value_484, value_485, value_486)
                                                            _stmt_stack[-1].append(value_487)
                                                            local_t2p_l502_99e128b1e4_372.value = value_487
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_488 = local_t2p_l502_99e128b1e4_372.get()
                                                    _stmt_stack[-1].append(value_488)
                                                    value_489 = value_488.tag
                                                    value_490 = value_489 == 0
                                                    value_491 = value_490
                                                    if not value_490:
                                                        value_492 = local_t2p_l502_99e128b1e4_372.get()
                                                        _stmt_stack[-1].append(value_492)
                                                        value_493 = value_492.tag
                                                        value_494 = value_493 == 1
                                                        value_491 = value_494
                                                    if value_491:
                                                        with _roots.heap.statement_context:
                                                            value_495 = local_t2p_l482_951451dd01_12.get()
                                                            _stmt_stack[-1].append(value_495)
                                                            value_496 = _Cell(value_495)
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_496)
                                                            _stmt_stack[-1].append(value_497)
                                                            value_498 = _Cell(value_497)
                                                            _stmt_stack[-1].append(value_498)
                                                            value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = _Cell(value_499)
                                                            _stmt_stack[-1].append(value_500)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_501 = _Cell("vendor_cosmokit_src_types_ts:312")
                                                                    _stmt_stack[-1].append(value_501)
                                                                    value_502 = _Cell("is")
                                                                    _stmt_stack[-1].append(value_502)
                                                                    value_503 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_503)
                                                                    value_504 = _Cell("")
                                                                    _stmt_stack[-1].append(value_504)
                                                                    value_505 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    def value_507():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_507()
                                                                        return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                                                                    value_508 = _roots.keep(value_507())
                                                                    value_509 = _Cell(value_508)
                                                                    _stmt_stack[-1].append(value_509)
                                                                    value_510 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_501, value_502, value_503, value_504, value_505, value_506, value_509)
                                                                    _stmt_stack[-1].append(value_510)
                                                                    value_511 = _Cell(value_510)
                                                                    _stmt_stack[-1].append(value_511)
                                                                    value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_512)
                                                                    value_513 = _Cell(value_512)
                                                                    _stmt_stack[-1].append(value_513)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_514 = "RegExp"
                                                                            value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                                                                            value_516 = _Cell(value_515)
                                                                            value_517 = _Vector([value_516], 1)
                                                                            local_t2p_l507_974132fc1e_517 = _roots.bind(_Cell(value_517))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_519 = _roots.keep(local_t2p_l507_974132fc1e_517)
                                                                        value_520 = value_519
                                                                    value_521 = _Cell(value_520)
                                                                    _stmt_stack[-1].append(value_521)
                                                                    value_522 = _Cell("is")
                                                                    _stmt_stack[-1].append(value_522)
                                                                    value_523 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_523)
                                                                    value_524 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_511, value_513, value_521, value_522, value_523)
                                                                    _stmt_stack[-1].append(value_524)
                                                                    value_525 = _Cell(value_524)
                                                                    _stmt_stack[-1].append(value_525)
                                                                    value_526 = _Cell("")
                                                                    _stmt_stack[-1].append(value_526)
                                                                    value_527 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_527)
                                                                    value_528 = _Cell("")
                                                                    _stmt_stack[-1].append(value_528)
                                                                    value_529 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_529)
                                                                    value_530 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_530)
                                                                    def value_531():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_531()
                                                                        return _Function(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746, invoke, clone, state._function_code(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746), (state, ))
                                                                    value_532 = _roots.keep(value_531())
                                                                    value_533 = _Cell(value_532)
                                                                    _stmt_stack[-1].append(value_533)
                                                                    value_534 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_526, value_527, value_528, value_529, value_530, value_533)
                                                                    _stmt_stack[-1].append(value_534)
                                                                    value_535 = _Cell(value_534)
                                                                    _stmt_stack[-1].append(value_535)
                                                                    value_536 = _roots.keep(_Vector([value_525, value_535], 2))
                                                                    local_t2p_l508_c00033ee7a_536 = _roots.bind(_Cell(value_536))
                                                                value_538 = _roots.keep(local_t2p_l508_c00033ee7a_536)
                                                                value_539 = value_538
                                                            value_540 = _Cell(value_539)
                                                            _stmt_stack[-1].append(value_540)
                                                            value_541 = _Cell("check")
                                                            _stmt_stack[-1].append(value_541)
                                                            value_542 = _Cell(True)
                                                            _stmt_stack[-1].append(value_542)
                                                            value_543 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_498, value_500, value_540, value_541, value_542)
                                                            _stmt_stack[-1].append(value_543)
                                                            local_t2p_l502_99e128b1e4_372.value = value_543
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_544 = local_t2p_l502_99e128b1e4_372.get()
                                                    _stmt_stack[-1].append(value_544)
                                                    value_545 = value_544.tag
                                                    value_546 = value_545 == 0
                                                    value_547 = value_546
                                                    if not value_546:
                                                        value_548 = local_t2p_l502_99e128b1e4_372.get()
                                                        _stmt_stack[-1].append(value_548)
                                                        value_549 = value_548.tag
                                                        value_550 = value_549 == 1
                                                        value_547 = value_550
                                                    if value_547:
                                                        with _roots.heap.statement_context:
                                                            value_551 = local_t2p_l482_951451dd01_12.get()
                                                            _stmt_stack[-1].append(value_551)
                                                            value_552 = _Cell(value_551)
                                                            _stmt_stack[-1].append(value_552)
                                                            value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_552)
                                                            _stmt_stack[-1].append(value_553)
                                                            value_554 = _Cell(value_553)
                                                            _stmt_stack[-1].append(value_554)
                                                            value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_555)
                                                            value_556 = _Cell(value_555)
                                                            _stmt_stack[-1].append(value_556)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_557 = _Cell("vendor_cosmokit_src_types_ts:974")
                                                                    _stmt_stack[-1].append(value_557)
                                                                    value_558 = _Cell("isArrayBufferLike")
                                                                    _stmt_stack[-1].append(value_558)
                                                                    value_559 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_559)
                                                                    value_560 = _Cell("")
                                                                    _stmt_stack[-1].append(value_560)
                                                                    value_561 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_562)
                                                                    def value_563():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_563()
                                                                        return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
                                                                    value_564 = _roots.keep(value_563())
                                                                    value_565 = _Cell(value_564)
                                                                    _stmt_stack[-1].append(value_565)
                                                                    value_566 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_557, value_558, value_559, value_560, value_561, value_562, value_565)
                                                                    _stmt_stack[-1].append(value_566)
                                                                    value_567 = _Cell(value_566)
                                                                    _stmt_stack[-1].append(value_567)
                                                                    value_568 = _Cell("")
                                                                    _stmt_stack[-1].append(value_568)
                                                                    value_569 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_569)
                                                                    value_570 = _Cell("")
                                                                    _stmt_stack[-1].append(value_570)
                                                                    value_571 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_571)
                                                                    value_572 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_572)
                                                                    def value_573():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_573()
                                                                        return _Function(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a, invoke, clone, state._function_code(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a), (state, ))
                                                                    value_574 = _roots.keep(value_573())
                                                                    value_575 = _Cell(value_574)
                                                                    _stmt_stack[-1].append(value_575)
                                                                    value_576 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_568, value_569, value_570, value_571, value_572, value_575)
                                                                    _stmt_stack[-1].append(value_576)
                                                                    value_577 = _Cell(value_576)
                                                                    _stmt_stack[-1].append(value_577)
                                                                    value_578 = _roots.keep(_Vector([value_567, value_577], 2))
                                                                    local_t2p_l509_30ff9f5cf5_578 = _roots.bind(_Cell(value_578))
                                                                value_580 = _roots.keep(local_t2p_l509_30ff9f5cf5_578)
                                                                value_581 = value_580
                                                            value_582 = _Cell(value_581)
                                                            _stmt_stack[-1].append(value_582)
                                                            value_583 = _Cell("check")
                                                            _stmt_stack[-1].append(value_583)
                                                            value_584 = _Cell(True)
                                                            _stmt_stack[-1].append(value_584)
                                                            value_585 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_554, value_556, value_582, value_583, value_584)
                                                            _stmt_stack[-1].append(value_585)
                                                            local_t2p_l502_99e128b1e4_372.value = value_585
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_586 = local_t2p_l502_99e128b1e4_372.get()
                                                    _stmt_stack[-1].append(value_586)
                                                    value_587 = value_586.tag
                                                    value_588 = value_587 == 0
                                                    value_589 = value_588
                                                    if not value_588:
                                                        value_590 = local_t2p_l502_99e128b1e4_372.get()
                                                        _stmt_stack[-1].append(value_590)
                                                        value_591 = value_590.tag
                                                        value_592 = value_591 == 1
                                                        value_589 = value_592
                                                    if value_589:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_593 = local_t2p_l473_c953517ffb_0.get()
                                                                            _stmt_stack[-1].append(value_593)
                                                                            value_594 = _Cell(value_593)
                                                                            _stmt_stack[-1].append(value_594)
                                                                            value_595 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_594)
                                                                            value_596 = not (value_595)
                                                                            value_597 = value_596
                                                                            value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_597,))
                                                                            _stmt_stack[-1].append(value_598)
                                                                            local_t2p_l510_f728cb540b_598 = value_598
                                                                            _roots.scopes[-1].append(local_t2p_l510_f728cb540b_598)
                                                                        value_600 = local_t2p_l510_f728cb540b_598
                                                                        value_601 = _Cell(value_600)
                                                                        _stmt_stack[-1].append(value_601)
                                                                        value_602 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_601)
                                                                        if value_602:
                                                                            value_604 = local_t2p_l510_f728cb540b_598
                                                                            value_603 = value_604
                                                                        else:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_605 = local_t2p_l480_3616a0eccc_7.get()
                                                                                            value_606 = _Cell(value_605)
                                                                                            value_607 = local_t2p_l481_b96326ab50_8.get()
                                                                                            value_608 = _Cell(value_607)
                                                                                            value_609 = _Vector([value_606, value_608], 2)
                                                                                            local_t2p_l511_fda375da5f_609 = _roots.bind(_Cell(value_609))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_611 = _roots.keep(local_t2p_l511_fda375da5f_609)
                                                                                        value_612 = value_611
                                                                                    value_613 = _Cell(value_612)
                                                                                    _stmt_stack[-1].append(value_613)
                                                                                    value_614 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_613)
                                                                                    _stmt_stack[-1].append(value_614)
                                                                                    local_t2p_l512_06d1e42187_614 = value_614
                                                                                    _roots.scopes[-1].append(local_t2p_l512_06d1e42187_614)
                                                                                with _roots.heap.statement_context:
                                                                                    value_616 = local_t2p_l512_06d1e42187_614
                                                                                    value_617 = _Cell(value_616)
                                                                                    _stmt_stack[-1].append(value_617)
                                                                                    value_618 = "every"
                                                                                    value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_618,))
                                                                                    _stmt_stack[-1].append(value_619)
                                                                                    value_620 = _Cell(value_619)
                                                                                    _stmt_stack[-1].append(value_620)
                                                                                    value_621 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_617, value_620)
                                                                                    _stmt_stack[-1].append(value_621)
                                                                                    local_t2p_l513_e75f8ec5d5_621 = value_621
                                                                                    _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_621)
                                                                                with _roots.heap.statement_context:
                                                                                    value_623 = local_t2p_l512_06d1e42187_614
                                                                                    value_624 = _Cell(value_623)
                                                                                    _stmt_stack[-1].append(value_624)
                                                                                    value_625 = local_t2p_l513_e75f8ec5d5_621
                                                                                    value_626 = _Cell(value_625)
                                                                                    _stmt_stack[-1].append(value_626)
                                                                                    value_627 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_624, value_626)
                                                                                    _stmt_stack[-1].append(value_627)
                                                                                    local_t2p_l514_a1b60fd3d9_627 = value_627
                                                                                    _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_627)
                                                                                value_629 = local_t2p_l514_a1b60fd3d9_627
                                                                                value_630 = _Cell(value_629)
                                                                                _stmt_stack[-1].append(value_630)
                                                                                value_631 = local_t2p_l512_06d1e42187_614
                                                                                value_632 = _Cell(value_631)
                                                                                _stmt_stack[-1].append(value_632)
                                                                                value_633 = local_t2p_l513_e75f8ec5d5_621
                                                                                value_634 = _Cell(value_633)
                                                                                _stmt_stack[-1].append(value_634)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_635 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_635)
                                                                                        value_636 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_636)
                                                                                        value_637 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_637)
                                                                                        value_638 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_638)
                                                                                        value_639 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_639)
                                                                                        def value_640():
                                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                                return unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                            def clone():
                                                                                                return value_640()
                                                                                            return _Function(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d, invoke, clone, state._function_code(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d), (state, ))
                                                                                        value_641 = _roots.keep(value_640())
                                                                                        value_642 = _Cell(value_641)
                                                                                        _stmt_stack[-1].append(value_642)
                                                                                        value_643 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_635, value_636, value_637, value_638, value_639, value_642)
                                                                                        _stmt_stack[-1].append(value_643)
                                                                                        value_644 = _Cell(value_643)
                                                                                        _stmt_stack[-1].append(value_644)
                                                                                        value_645 = _roots.keep(_Vector([value_644], 1))
                                                                                        local_t2p_l515_5a7553e71f_645 = _roots.bind(_Cell(value_645))
                                                                                    value_647 = _roots.keep(local_t2p_l515_5a7553e71f_645)
                                                                                    value_648 = value_647
                                                                                value_649 = _Cell(value_648)
                                                                                _stmt_stack[-1].append(value_649)
                                                                                value_650 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_630, value_632, value_634, value_649)
                                                                                _stmt_stack[-1].append(value_650)
                                                                                value_651 = value_650
                                                                            value_603 = value_651
                                                                        value_652 = _roots.keep(value_603)
                                                                    local_t2p_l516_ae30b01bc5_652 = value_652
                                                                    _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_652)
                                                                value_654 = local_t2p_l516_ae30b01bc5_652
                                                                value_655 = _Cell(value_654)
                                                                _stmt_stack[-1].append(value_655)
                                                                value_656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_655)
                                                                if value_656:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_658 = _Cell("Object")
                                                                                    _stmt_stack[-1].append(value_658)
                                                                                    value_659 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_659)
                                                                                    value_660 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_658, value_659)
                                                                                    _stmt_stack[-1].append(value_660)
                                                                                    local_t2p_l517_0d317d136f_660 = value_660
                                                                                    _roots.scopes[-1].append(local_t2p_l517_0d317d136f_660)
                                                                                with _roots.heap.statement_context:
                                                                                    value_662 = local_t2p_l517_0d317d136f_660
                                                                                    value_663 = _Cell(value_662)
                                                                                    _stmt_stack[-1].append(value_663)
                                                                                    value_664 = "keys"
                                                                                    value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_664,))
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    value_666 = _Cell(value_665)
                                                                                    _stmt_stack[-1].append(value_666)
                                                                                    value_667 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_663, value_666)
                                                                                    _stmt_stack[-1].append(value_667)
                                                                                    local_t2p_l518_0660c091ee_667 = value_667
                                                                                    _roots.scopes[-1].append(local_t2p_l518_0660c091ee_667)
                                                                                with _roots.heap.statement_context:
                                                                                    value_669 = local_t2p_l517_0d317d136f_660
                                                                                    value_670 = _Cell(value_669)
                                                                                    _stmt_stack[-1].append(value_670)
                                                                                    value_671 = local_t2p_l518_0660c091ee_667
                                                                                    value_672 = _Cell(value_671)
                                                                                    _stmt_stack[-1].append(value_672)
                                                                                    value_673 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_670, value_672)
                                                                                    _stmt_stack[-1].append(value_673)
                                                                                    local_t2p_l519_8cffd8b1b1_673 = value_673
                                                                                    _roots.scopes[-1].append(local_t2p_l519_8cffd8b1b1_673)
                                                                                value_675 = local_t2p_l519_8cffd8b1b1_673
                                                                                value_676 = _Cell(value_675)
                                                                                _stmt_stack[-1].append(value_676)
                                                                                value_677 = local_t2p_l517_0d317d136f_660
                                                                                value_678 = _Cell(value_677)
                                                                                _stmt_stack[-1].append(value_678)
                                                                                value_679 = local_t2p_l518_0660c091ee_667
                                                                                value_680 = _Cell(value_679)
                                                                                _stmt_stack[-1].append(value_680)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_681():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_682 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                    _stmt_stack[-1].append(value_682)
                                                                                                    local_t2p_l520_24a0ed1c81_682 = value_682
                                                                                                    _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_682)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_684 = local_t2p_l520_24a0ed1c81_682
                                                                                                    value_685 = _Cell(value_684)
                                                                                                    _stmt_stack[-1].append(value_685)
                                                                                                    value_686 = local_t2p_l480_3616a0eccc_7.get()
                                                                                                    _stmt_stack[-1].append(value_686)
                                                                                                    value_687 = _Cell(value_686)
                                                                                                    _stmt_stack[-1].append(value_687)
                                                                                                    value_688 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_685, value_687)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_689 = local_t2p_l520_24a0ed1c81_682
                                                                                                    value_690 = _Cell(value_689)
                                                                                                    _stmt_stack[-1].append(value_690)
                                                                                                    value_691 = local_t2p_l481_b96326ab50_8.get()
                                                                                                    _stmt_stack[-1].append(value_691)
                                                                                                    value_692 = _Cell(value_691)
                                                                                                    _stmt_stack[-1].append(value_692)
                                                                                                    value_693 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_690, value_692)
                                                                                                value_694 = local_t2p_l520_24a0ed1c81_682
                                                                                                value_695 = value_694
                                                                                            return value_695
                                                                                        value_696 = _roots.keep(value_681())
                                                                                        value_697 = _Cell(value_696)
                                                                                        _stmt_stack[-1].append(value_697)
                                                                                        value_698 = _roots.keep(_Vector([value_697], 1))
                                                                                        local_t2p_l521_fb7dbd9e24_698 = _roots.bind(_Cell(value_698))
                                                                                    value_700 = _roots.keep(local_t2p_l521_fb7dbd9e24_698)
                                                                                    value_701 = value_700
                                                                                value_702 = _Cell(value_701)
                                                                                _stmt_stack[-1].append(value_702)
                                                                                value_703 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_676, value_678, value_680, value_702)
                                                                                _stmt_stack[-1].append(value_703)
                                                                                value_704 = value_703
                                                                            local_t2p_l522_60f1e343f3_704 = value_704
                                                                            _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_704)
                                                                        with _roots.heap.statement_context:
                                                                            value_706 = local_t2p_l522_60f1e343f3_704
                                                                            value_707 = _Cell(value_706)
                                                                            _stmt_stack[-1].append(value_707)
                                                                            value_708 = "every"
                                                                            value_709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_708,))
                                                                            _stmt_stack[-1].append(value_709)
                                                                            value_710 = _Cell(value_709)
                                                                            _stmt_stack[-1].append(value_710)
                                                                            value_711 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_707, value_710)
                                                                            _stmt_stack[-1].append(value_711)
                                                                            local_t2p_l523_dc52ff6926_711 = value_711
                                                                            _roots.scopes[-1].append(local_t2p_l523_dc52ff6926_711)
                                                                        with _roots.heap.statement_context:
                                                                            value_713 = local_t2p_l522_60f1e343f3_704
                                                                            value_714 = _Cell(value_713)
                                                                            _stmt_stack[-1].append(value_714)
                                                                            value_715 = local_t2p_l523_dc52ff6926_711
                                                                            value_716 = _Cell(value_715)
                                                                            _stmt_stack[-1].append(value_716)
                                                                            value_717 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_714, value_716)
                                                                            _stmt_stack[-1].append(value_717)
                                                                            local_t2p_l524_fe15ee999e_717 = value_717
                                                                            _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_717)
                                                                        value_719 = local_t2p_l524_fe15ee999e_717
                                                                        value_720 = _Cell(value_719)
                                                                        _stmt_stack[-1].append(value_720)
                                                                        value_721 = local_t2p_l522_60f1e343f3_704
                                                                        value_722 = _Cell(value_721)
                                                                        _stmt_stack[-1].append(value_722)
                                                                        value_723 = local_t2p_l523_dc52ff6926_711
                                                                        value_724 = _Cell(value_723)
                                                                        _stmt_stack[-1].append(value_724)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_725 = _Cell("")
                                                                                _stmt_stack[-1].append(value_725)
                                                                                value_726 = _Cell(1.0)
                                                                                _stmt_stack[-1].append(value_726)
                                                                                value_727 = _Cell("")
                                                                                _stmt_stack[-1].append(value_727)
                                                                                value_728 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_728)
                                                                                value_729 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_729)
                                                                                value_730 = local_t2p_l475_7e914a0058_2.get()
                                                                                _stmt_stack[-1].append(value_730)
                                                                                value_731 = _Cell(value_730)
                                                                                _stmt_stack[-1].append(value_731)
                                                                                value_732 = local_t2p_l480_3616a0eccc_7.get()
                                                                                _stmt_stack[-1].append(value_732)
                                                                                value_733 = _Cell(value_732)
                                                                                _stmt_stack[-1].append(value_733)
                                                                                value_734 = local_t2p_l481_b96326ab50_8.get()
                                                                                _stmt_stack[-1].append(value_734)
                                                                                value_735 = _Cell(value_734)
                                                                                _stmt_stack[-1].append(value_735)
                                                                                def value_736(capture0, capture1, capture2):
                                                                                    def invoke(argument3, argument4, argument5, argument6):
                                                                                        return unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                    def clone():
                                                                                        value_737 = capture0.get()
                                                                                        value_738 = _Cell(value_737)
                                                                                        value_739 = capture1.get()
                                                                                        value_740 = _storage._copy_e18b50ad06c684(value_739, True)
                                                                                        value_741 = _Cell(value_740)
                                                                                        value_742 = capture2.get()
                                                                                        value_743 = _storage._copy_e18b50ad06c684(value_742, True)
                                                                                        value_744 = _Cell(value_743)
                                                                                        return value_736(value_738, value_741, value_744)
                                                                                    return _Function(unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf, invoke, clone, state._function_code(unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf), (state, capture0, capture1, capture2,))
                                                                                value_745 = _roots.keep(value_736(value_731, value_733, value_735))
                                                                                value_746 = _Cell(value_745)
                                                                                _stmt_stack[-1].append(value_746)
                                                                                value_747 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_725, value_726, value_727, value_728, value_729, value_746)
                                                                                _stmt_stack[-1].append(value_747)
                                                                                value_748 = _Cell(value_747)
                                                                                _stmt_stack[-1].append(value_748)
                                                                                value_749 = _roots.keep(_Vector([value_748], 1))
                                                                                local_t2p_l525_a3d70e171d_749 = _roots.bind(_Cell(value_749))
                                                                            value_751 = _roots.keep(local_t2p_l525_a3d70e171d_749)
                                                                            value_752 = value_751
                                                                        value_753 = _Cell(value_752)
                                                                        _stmt_stack[-1].append(value_753)
                                                                        value_754 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_720, value_722, value_724, value_753)
                                                                        _stmt_stack[-1].append(value_754)
                                                                        value_755 = value_754
                                                                    value_657 = value_755
                                                                else:
                                                                    value_756 = local_t2p_l516_ae30b01bc5_652
                                                                    value_657 = value_756
                                                                value_757 = _roots.keep(value_657)
                                                            local_t2p_l502_99e128b1e4_372.value = value_757
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_375()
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
                                value_758 = local_t2p_l502_99e128b1e4_372.get()
                                _stmt_stack[-1].append(value_758)
                                value_759 = value_758
                            raise _Return(value_759)
                    except _Thrown as value_337:
                        raise
                except BaseException as value_337:
                    value_336 = value_337
                if not isinstance(value_336, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_336):
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_760 = local_t2p_l474_1c07885d0b_1.get()
                                        _stmt_stack[-1].append(value_760)
                                        value_761 = _Cell(value_760)
                                        _stmt_stack[-1].append(value_761)
                                        value_762 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_761)
                                        _stmt_stack[-1].append(value_762)
                                        local_t2p_l526_573d1a5220_762 = value_762
                                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_762)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_764 = local_t2p_l526_573d1a5220_762
                                        value_765 = _Cell(value_764)
                                        _stmt_stack[-1].append(value_765)
                                        value_766 = "delete"
                                        value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_766,))
                                        _stmt_stack[-1].append(value_767)
                                        value_768 = _Cell(value_767)
                                        _stmt_stack[-1].append(value_768)
                                        value_769 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_765, value_768)
                                        _stmt_stack[-1].append(value_769)
                                        local_t2p_l527_e0c5459c24_769 = value_769
                                        _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_769)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_771 = local_t2p_l526_573d1a5220_762
                                        value_772 = _Cell(value_771)
                                        _stmt_stack[-1].append(value_772)
                                        value_773 = local_t2p_l527_e0c5459c24_769
                                        value_774 = _Cell(value_773)
                                        _stmt_stack[-1].append(value_774)
                                        value_775 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_772, value_774)
                                        _stmt_stack[-1].append(value_775)
                                        local_t2p_l528_c499f3437c_775 = value_775
                                        _roots.scopes[-1].append(local_t2p_l528_c499f3437c_775)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_777 = local_t2p_l528_c499f3437c_775
                                    value_778 = _Cell(value_777)
                                    _stmt_stack[-1].append(value_778)
                                    value_779 = local_t2p_l526_573d1a5220_762
                                    value_780 = _Cell(value_779)
                                    _stmt_stack[-1].append(value_780)
                                    value_781 = local_t2p_l527_e0c5459c24_769
                                    value_782 = _Cell(value_781)
                                    _stmt_stack[-1].append(value_782)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_783 = local_t2p_l480_3616a0eccc_7.get()
                                            value_784 = _Cell(value_783)
                                            value_785 = _Vector([value_784], 1)
                                            local_t2p_l529_e1ecbfe862_785 = _roots.bind(_Cell(value_785))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_787 = _roots.keep(local_t2p_l529_e1ecbfe862_785)
                                        value_788 = value_787
                                    value_789 = _Cell(value_788)
                                    _stmt_stack[-1].append(value_789)
                                    value_790 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_778, value_780, value_782, value_789)
                                    _stmt_stack[-1].append(value_790)
                                    value_791 = value_790
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_337:
                        value_336 = value_337
                if value_336 is not None:
                    raise value_336
            _stmt_stack.append([])
            try:
                value_792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_792)
                raise _Return(value_792)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_types_ts_arrayBuffer_96d78f8535.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b, unit_0d6800c00f43, unit_8bbb157562b1
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cosmokit_src_types_ts:3574")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("clone")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6, invoke, clone, state._function_code(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747 = False
def fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747"
    global _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("arrayBufferToBase64")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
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
