# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09 = False
def fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, local_t2p_l128_3a025aedb1_4, local_t2p_l129_56603719a4_5):
    "Generated function: fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09"
    global _linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09, unit_05653589da61, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_8 as unit_05653589da61
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09 = True
    with state._heap.frame(state, (local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, local_t2p_l128_3a025aedb1_4, local_t2p_l129_56603719a4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("compare")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l130_57da4bd172_9 = value_9
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l130_57da4bd172_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("ancestors")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l131_8161343142_18 = value_18
                _roots.scopes[-1].append(local_t2p_l131_8161343142_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l130_57da4bd172_9
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("compare")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l129_56603719a4_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l131_8161343142_18
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l130_57da4bd172_9
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _Cell(value_39)
                        return value_33(value_36, value_38, value_40)
                    return _Function(unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca, invoke, clone, state._function_code(unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca), (state, capture0, capture1, capture2,))
                value_41 = _roots.keep(value_33(value_28, value_30, value_32))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_22, value_23, value_24, value_25, value_26, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l131_8161343142_18
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("Set")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    try:
                        value_52 = _Vector([], 0)
                        local_t2p_l132_5f21fb8a24_52 = _roots.bind(_Cell(value_52))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l132_5f21fb8a24_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_51, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l130_57da4bd172_9
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    try:
                        value_66 = local_t2p_l127_ca7e0756c7_3.get()
                        value_67 = _Cell(value_66)
                        value_68 = local_t2p_l128_3a025aedb1_4.get()
                        value_69 = _Cell(value_68)
                        value_70 = _Vector([value_67, value_69], 2)
                        local_t2p_l133_93c8fd8dd5_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l133_93c8fd8dd5_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("compare")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_63, value_65, value_74, value_75, value_76)
                _stmt_stack[-1].append(value_77)
                _roots.operands[0].append(value_77)
                return value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
