# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3 = False
def fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3"
    global _linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3, unit_232313f05355, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l41_2e65edf862_3.get()
                        local_t2p_l42_cf6373f4d7_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l42_cf6373f4d7_5
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                    if value_9:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l41_2e65edf862_3.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_12)
                                value_14 = value_13
                                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = "object"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_16, value_19)
                                value_21 = value_20
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l43_afdf41e8b9_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l43_afdf41e8b9_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                            if value_26:
                                value_28 = local_t2p_l43_afdf41e8b9_22
                                value_27 = value_28
                            else:
                                value_29 = local_t2p_l41_2e65edf862_3.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_30)
                                value_32 = value_31
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = "function"
                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_34, value_37)
                                value_39 = value_38
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_27 = value_40
                            value_41 = _roots.keep(value_27)
                        value_10 = value_41
                    else:
                        value_42 = local_t2p_l42_cf6373f4d7_5
                        value_10 = value_42
                    value_43 = _roots.keep(value_10)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_44)
                return value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759 = False
def fn_vendor_cordis_src_utils_ts_createCallabl_f541691759(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3, local_t2p_l161_56399994a4_4, local_t2p_l162_8080691cd2_5):
    "Generated function: fn_vendor_cordis_src_utils_ts_createCallabl_f541691759"
    global _linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759, unit_232313f05355, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0446fde00dd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_createCallabl_f541691759 = True
    with state._heap.frame(state, (local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3, local_t2p_l161_56399994a4_4, local_t2p_l162_8080691cd2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("self")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l163_2b47db7f96_9 = value_9
                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l163_2b47db7f96_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("self")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l162_8080691cd2_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l163_2b47db7f96_9
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        return value_22(value_25, value_27)
                    return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_9372_b3c60d8dd9), (state, capture0, capture1,))
                value_28 = _roots.keep(value_22(value_19, value_21))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_13, value_14, value_15, value_16, value_17, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l163_2b47db7f96_9
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "name"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l160_dba3228c45_3.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _roots.keep(_Vector([value_44, value_47, value_49], 3))
                        local_t2p_l164_eedf7b2887_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l164_eedf7b2887_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_54, value_55, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = _Cell("Object")
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l165_e9f40e69ab_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l165_e9f40e69ab_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = "setPrototypeOf"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l166_17780fbaaa_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l165_e9f40e69ab_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l166_17780fbaaa_67
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l167_539316a31d_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l167_539316a31d_73
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l165_e9f40e69ab_60
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l166_17780fbaaa_67
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_81 = local_t2p_l163_2b47db7f96_9
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l161_56399994a4_4.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_84, value_86], 2))
                            local_t2p_l168_b0cb593167_87 = _roots.bind(_Cell(value_87))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_89 = _roots.keep(local_t2p_l168_b0cb593167_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
                _roots.operands[0].append(value_93)
                return value_93
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816 = False
def fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816, unit_232313f05355, unit_2f7f16dcf2c4, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5b26a7a07153, unit_647b88bc90c4, unit_7b3fe7ddb961, unit_80b983c76c91, unit_8bbb157562b1, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e747652a7159, unit_eb829ee37b31, unit_f286ad9b615e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_8 as unit_f286ad9b615e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_utils_ts_DisposableLis_39fe568ea7.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("DisposableList")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l271_bf8de92c10_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l272_de3e04135b_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l272_de3e04135b_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("DisposableList")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l271_bf8de92c10_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l272_de3e04135b_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_9, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l273_599ca134c8_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l273_599ca134c8_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l273_599ca134c8_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("prototype")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l274_814c01004e_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l274_814c01004e_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l274_814c01004e_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("length")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("")
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l271_bf8de92c10_5
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0):
                            def invoke(argument1, argument2):
                                return unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_368__01c964f8cd(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _Cell(value_33)
                                return value_32(value_34)
                            return _Function(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_368__01c964f8cd, invoke, clone, state._function_code(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_368__01c964f8cd), (state, capture0,))
                        value_35 = _roots.keep(value_32(value_31))
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_29, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_27, value_28, value_38, value_40, value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l274_814c01004e_24
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("push")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("push")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(1.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l271_bf8de92c10_5
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        def value_50(capture0):
                            def invoke(argument1, argument2):
                                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_51 = capture0.get()
                                value_52 = _Cell(value_51)
                                return value_50(value_52)
                            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246), (state, capture0,))
                        value_53 = _roots.keep(value_50(value_49))
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_46, value_47, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_44, value_45, value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = local_t2p_l274_814c01004e_24
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("delete")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("delete")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(1.0)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l271_bf8de92c10_5
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        def value_65(capture0):
                            def invoke(argument1, argument2):
                                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_66 = capture0.get()
                                value_67 = _Cell(value_66)
                                return value_65(value_67)
                            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c), (state, capture0,))
                        value_68 = _roots.keep(value_65(value_64))
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_61, value_62, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_59, value_60, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l274_814c01004e_24
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("clear")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("clear")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(0.0)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l271_bf8de92c10_5
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        def value_80(capture0):
                            def invoke(argument1, argument2):
                                return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_81 = capture0.get()
                                value_82 = _Cell(value_81)
                                return value_80(value_82)
                            return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1), (state, capture0,))
                        value_83 = _roots.keep(value_80(value_79))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_76, value_77, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_74, value_75, value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = local_t2p_l274_814c01004e_24
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(True)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_90, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("iterator")
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(0.0)
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l271_bf8de92c10_5
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        def value_103(capture0):
                            def invoke(argument1, argument2):
                                return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_104 = capture0.get()
                                value_105 = _Cell(value_104)
                                return value_103(value_105)
                            return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6), (state, capture0,))
                        value_106 = _roots.keep(value_103(value_102))
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_99, value_100, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("method")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_89, value_98, value_109, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_112 = local_t2p_l274_814c01004e_24
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_114 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(True)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_114, value_115)
                                _stmt_stack[-1].append(value_116)
                                local_t2p_l275_13f950b6f8_116 = value_116
                                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_116)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_118 = local_t2p_l275_13f950b6f8_116
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = "for"
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                                _stmt_stack[-1].append(value_123)
                                local_t2p_l276_55f02fefb6_123 = value_123
                                _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_123)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_125 = local_t2p_l275_13f950b6f8_116
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l276_55f02fefb6_123
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                                _stmt_stack[-1].append(value_129)
                                local_t2p_l277_0aa4415d08_129 = value_129
                                _roots.scopes[-1].append(local_t2p_l277_0aa4415d08_129)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_131 = local_t2p_l277_0aa4415d08_129
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l275_13f950b6f8_116
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l276_55f02fefb6_123
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            with _roots.heap.scope_context:
                                try:
                                    value_137 = "nodejs.util.inspect.custom"
                                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                                    value_139 = _Cell(value_138)
                                    value_140 = _Vector([value_139], 1)
                                    local_t2p_l278_ed361bf816_140 = _roots.bind(_Cell(value_140))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_142 = _roots.keep(local_t2p_l278_ed361bf816_140)
                                value_143 = value_142
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = value_145
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("")
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(0.0)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l271_bf8de92c10_5
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        def value_154(capture0):
                            def invoke(argument1, argument2):
                                return fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_155 = capture0.get()
                                value_156 = _Cell(value_155)
                                return value_154(value_156)
                            return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f), (state, capture0,))
                        value_157 = _roots.keep(value_154(value_153))
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_150, value_151, value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell("method")
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, value_113, value_149, value_160, value_161)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_163 = local_t2p_l271_bf8de92c10_5
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l273_599ca134c8_19
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_164, value_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_168 = local_t2p_l273_599ca134c8_19
                    value_169 = value_168
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_170)
            except (_Return, _Thrown) as _stmt_error:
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
                value_172 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l279_6d31a1df08_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_174)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_176 = local_t2p_l279_6d31a1df08_174
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("shadow")
                        _stmt_stack[-1].append(value_178)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_179 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(True)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_179, value_180)
                                _stmt_stack[-1].append(value_181)
                                local_t2p_l280_ccb2842d97_181 = value_181
                                _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_181)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_183 = local_t2p_l280_ccb2842d97_181
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = "for"
                                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_184, value_187)
                                _stmt_stack[-1].append(value_188)
                                local_t2p_l281_864fd093f5_188 = value_188
                                _roots.scopes[-1].append(local_t2p_l281_864fd093f5_188)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_190 = local_t2p_l280_ccb2842d97_181
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = local_t2p_l281_864fd093f5_188
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_191, value_193)
                                _stmt_stack[-1].append(value_194)
                                local_t2p_l282_eccd916f33_194 = value_194
                                _roots.scopes[-1].append(local_t2p_l282_eccd916f33_194)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_196 = local_t2p_l282_eccd916f33_194
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = local_t2p_l280_ccb2842d97_181
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = local_t2p_l281_864fd093f5_188
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            with _roots.heap.scope_context:
                                try:
                                    value_202 = "cordis.shadow"
                                    value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                                    value_204 = _Cell(value_203)
                                    value_205 = _Vector([value_204], 1)
                                    local_t2p_l283_a60f7df81f_205 = _roots.bind(_Cell(value_205))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_207 = _roots.keep(local_t2p_l283_a60f7df81f_205)
                                value_208 = value_207
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_197, value_199, value_201, value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = value_210
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_212)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_214 = local_t2p_l279_6d31a1df08_174
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("caller")
                        _stmt_stack[-1].append(value_216)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_217 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(True)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_217, value_218)
                                _stmt_stack[-1].append(value_219)
                                local_t2p_l284_dfa7d30a39_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_219)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_221 = local_t2p_l284_dfa7d30a39_219
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = "for"
                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_222, value_225)
                                _stmt_stack[-1].append(value_226)
                                local_t2p_l285_2425caa580_226 = value_226
                                _roots.scopes[-1].append(local_t2p_l285_2425caa580_226)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_228 = local_t2p_l284_dfa7d30a39_219
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l285_2425caa580_226
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_229, value_231)
                                _stmt_stack[-1].append(value_232)
                                local_t2p_l286_8dc26dbca8_232 = value_232
                                _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_232)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_234 = local_t2p_l286_8dc26dbca8_232
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l284_dfa7d30a39_219
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = local_t2p_l285_2425caa580_226
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            with _roots.heap.scope_context:
                                try:
                                    value_240 = "cordis.caller"
                                    value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                                    value_242 = _Cell(value_241)
                                    value_243 = _Vector([value_242], 1)
                                    local_t2p_l287_01dde00aec_243 = _roots.bind(_Cell(value_243))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_245 = _roots.keep(local_t2p_l287_01dde00aec_243)
                                value_246 = value_245
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_235, value_237, value_239, value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_215, value_216, value_250)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_252 = local_t2p_l279_6d31a1df08_174
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell("receiver")
                        _stmt_stack[-1].append(value_254)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_255 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(True)
                                _stmt_stack[-1].append(value_256)
                                value_257 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_255, value_256)
                                _stmt_stack[-1].append(value_257)
                                local_t2p_l288_8122bdc4d3_257 = value_257
                                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_257)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_259 = local_t2p_l288_8122bdc4d3_257
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = "for"
                                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_260, value_263)
                                _stmt_stack[-1].append(value_264)
                                local_t2p_l289_4cb4af9464_264 = value_264
                                _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_264)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_266 = local_t2p_l288_8122bdc4d3_257
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = local_t2p_l289_4cb4af9464_264
                                value_269 = _Cell(value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_267, value_269)
                                _stmt_stack[-1].append(value_270)
                                local_t2p_l290_3751000242_270 = value_270
                                _roots.scopes[-1].append(local_t2p_l290_3751000242_270)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_272 = local_t2p_l290_3751000242_270
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = local_t2p_l288_8122bdc4d3_257
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = local_t2p_l289_4cb4af9464_264
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            with _roots.heap.scope_context:
                                try:
                                    value_278 = "cordis.receiver"
                                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                                    value_280 = _Cell(value_279)
                                    value_281 = _Vector([value_280], 1)
                                    local_t2p_l291_5809a249c8_281 = _roots.bind(_Cell(value_281))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_283 = _roots.keep(local_t2p_l291_5809a249c8_281)
                                value_284 = value_283
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_273, value_275, value_277, value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = value_286
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_253, value_254, value_288)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_290 = local_t2p_l279_6d31a1df08_174
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell("original")
                        _stmt_stack[-1].append(value_292)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_293 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_293)
                                value_294 = _Cell(True)
                                _stmt_stack[-1].append(value_294)
                                value_295 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_293, value_294)
                                _stmt_stack[-1].append(value_295)
                                local_t2p_l292_88a9b18506_295 = value_295
                                _roots.scopes[-1].append(local_t2p_l292_88a9b18506_295)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_297 = local_t2p_l292_88a9b18506_295
                                value_298 = _Cell(value_297)
                                _stmt_stack[-1].append(value_298)
                                value_299 = "for"
                                value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                                _stmt_stack[-1].append(value_300)
                                value_301 = _Cell(value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_298, value_301)
                                _stmt_stack[-1].append(value_302)
                                local_t2p_l293_f687b2b006_302 = value_302
                                _roots.scopes[-1].append(local_t2p_l293_f687b2b006_302)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_304 = local_t2p_l292_88a9b18506_295
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = local_t2p_l293_f687b2b006_302
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_305, value_307)
                                _stmt_stack[-1].append(value_308)
                                local_t2p_l294_45012bf809_308 = value_308
                                _roots.scopes[-1].append(local_t2p_l294_45012bf809_308)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_310 = local_t2p_l294_45012bf809_308
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = local_t2p_l292_88a9b18506_295
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = local_t2p_l293_f687b2b006_302
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            with _roots.heap.scope_context:
                                try:
                                    value_316 = "cordis.original"
                                    value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                                    value_318 = _Cell(value_317)
                                    value_319 = _Vector([value_318], 1)
                                    local_t2p_l295_2000fa4f39_319 = _roots.bind(_Cell(value_319))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_321 = _roots.keep(local_t2p_l295_2000fa4f39_319)
                                value_322 = value_321
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_311, value_313, value_315, value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = value_324
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_291, value_292, value_326)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_328 = local_t2p_l279_6d31a1df08_174
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell("decorator")
                        _stmt_stack[-1].append(value_330)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_331 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_331)
                                value_332 = _Cell(True)
                                _stmt_stack[-1].append(value_332)
                                value_333 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_331, value_332)
                                _stmt_stack[-1].append(value_333)
                                local_t2p_l296_e9b6d1fa5b_333 = value_333
                                _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_333)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_335 = local_t2p_l296_e9b6d1fa5b_333
                                value_336 = _Cell(value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = "for"
                                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                                _stmt_stack[-1].append(value_338)
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_336, value_339)
                                _stmt_stack[-1].append(value_340)
                                local_t2p_l297_2848b409cc_340 = value_340
                                _roots.scopes[-1].append(local_t2p_l297_2848b409cc_340)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_342 = local_t2p_l296_e9b6d1fa5b_333
                                value_343 = _Cell(value_342)
                                _stmt_stack[-1].append(value_343)
                                value_344 = local_t2p_l297_2848b409cc_340
                                value_345 = _Cell(value_344)
                                _stmt_stack[-1].append(value_345)
                                value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_343, value_345)
                                _stmt_stack[-1].append(value_346)
                                local_t2p_l298_485020c907_346 = value_346
                                _roots.scopes[-1].append(local_t2p_l298_485020c907_346)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_348 = local_t2p_l298_485020c907_346
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l296_e9b6d1fa5b_333
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = local_t2p_l297_2848b409cc_340
                            value_353 = _Cell(value_352)
                            _stmt_stack[-1].append(value_353)
                            with _roots.heap.scope_context:
                                try:
                                    value_354 = "cordis.decorator"
                                    value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                                    value_356 = _Cell(value_355)
                                    value_357 = _Vector([value_356], 1)
                                    local_t2p_l299_75376850f1_357 = _roots.bind(_Cell(value_357))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_359 = _roots.keep(local_t2p_l299_75376850f1_357)
                                value_360 = value_359
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_349, value_351, value_353, value_361)
                            _stmt_stack[-1].append(value_362)
                            value_363 = value_362
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_329, value_330, value_364)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_366 = local_t2p_l279_6d31a1df08_174
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = _Cell("initHooks")
                        _stmt_stack[-1].append(value_368)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_369 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_369)
                                value_370 = _Cell(True)
                                _stmt_stack[-1].append(value_370)
                                value_371 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_369, value_370)
                                _stmt_stack[-1].append(value_371)
                                local_t2p_l300_5837fcac6d_371 = value_371
                                _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_371)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_373 = local_t2p_l300_5837fcac6d_371
                                value_374 = _Cell(value_373)
                                _stmt_stack[-1].append(value_374)
                                value_375 = "for"
                                value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                                _stmt_stack[-1].append(value_376)
                                value_377 = _Cell(value_376)
                                _stmt_stack[-1].append(value_377)
                                value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_374, value_377)
                                _stmt_stack[-1].append(value_378)
                                local_t2p_l301_ffbfeb1fe0_378 = value_378
                                _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_378)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_380 = local_t2p_l300_5837fcac6d_371
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = local_t2p_l301_ffbfeb1fe0_378
                                value_383 = _Cell(value_382)
                                _stmt_stack[-1].append(value_383)
                                value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_381, value_383)
                                _stmt_stack[-1].append(value_384)
                                local_t2p_l302_10e8864d93_384 = value_384
                                _roots.scopes[-1].append(local_t2p_l302_10e8864d93_384)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_386 = local_t2p_l302_10e8864d93_384
                            value_387 = _Cell(value_386)
                            _stmt_stack[-1].append(value_387)
                            value_388 = local_t2p_l300_5837fcac6d_371
                            value_389 = _Cell(value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = local_t2p_l301_ffbfeb1fe0_378
                            value_391 = _Cell(value_390)
                            _stmt_stack[-1].append(value_391)
                            with _roots.heap.scope_context:
                                try:
                                    value_392 = "cordis.initHooks"
                                    value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                                    value_394 = _Cell(value_393)
                                    value_395 = _Vector([value_394], 1)
                                    local_t2p_l303_3e82642130_395 = _roots.bind(_Cell(value_395))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_397 = _roots.keep(local_t2p_l303_3e82642130_395)
                                value_398 = value_397
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_387, value_389, value_391, value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = value_400
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_367, value_368, value_402)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_404 = local_t2p_l279_6d31a1df08_174
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell("checkProto")
                        _stmt_stack[-1].append(value_406)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_407 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_407)
                                value_408 = _Cell(True)
                                _stmt_stack[-1].append(value_408)
                                value_409 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_407, value_408)
                                _stmt_stack[-1].append(value_409)
                                local_t2p_l304_f7bf752b09_409 = value_409
                                _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_409)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_411 = local_t2p_l304_f7bf752b09_409
                                value_412 = _Cell(value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = "for"
                                value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                                _stmt_stack[-1].append(value_414)
                                value_415 = _Cell(value_414)
                                _stmt_stack[-1].append(value_415)
                                value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_412, value_415)
                                _stmt_stack[-1].append(value_416)
                                local_t2p_l305_b60955803d_416 = value_416
                                _roots.scopes[-1].append(local_t2p_l305_b60955803d_416)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_418 = local_t2p_l304_f7bf752b09_409
                                value_419 = _Cell(value_418)
                                _stmt_stack[-1].append(value_419)
                                value_420 = local_t2p_l305_b60955803d_416
                                value_421 = _Cell(value_420)
                                _stmt_stack[-1].append(value_421)
                                value_422 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_419, value_421)
                                _stmt_stack[-1].append(value_422)
                                local_t2p_l306_e215249c92_422 = value_422
                                _roots.scopes[-1].append(local_t2p_l306_e215249c92_422)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_424 = local_t2p_l306_e215249c92_422
                            value_425 = _Cell(value_424)
                            _stmt_stack[-1].append(value_425)
                            value_426 = local_t2p_l304_f7bf752b09_409
                            value_427 = _Cell(value_426)
                            _stmt_stack[-1].append(value_427)
                            value_428 = local_t2p_l305_b60955803d_416
                            value_429 = _Cell(value_428)
                            _stmt_stack[-1].append(value_429)
                            with _roots.heap.scope_context:
                                try:
                                    value_430 = "cordis.checkProto"
                                    value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                                    value_432 = _Cell(value_431)
                                    value_433 = _Vector([value_432], 1)
                                    local_t2p_l307_165bfd6498_433 = _roots.bind(_Cell(value_433))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_435 = _roots.keep(local_t2p_l307_165bfd6498_433)
                                value_436 = value_435
                            value_437 = _Cell(value_436)
                            _stmt_stack[-1].append(value_437)
                            value_438 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_425, value_427, value_429, value_437)
                            _stmt_stack[-1].append(value_438)
                            value_439 = value_438
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_405, value_406, value_440)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_442 = local_t2p_l279_6d31a1df08_174
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = _Cell("root")
                        _stmt_stack[-1].append(value_444)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_445 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_445)
                                value_446 = _Cell(True)
                                _stmt_stack[-1].append(value_446)
                                value_447 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_445, value_446)
                                _stmt_stack[-1].append(value_447)
                                local_t2p_l308_3e54626ab3_447 = value_447
                                _roots.scopes[-1].append(local_t2p_l308_3e54626ab3_447)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_449 = local_t2p_l308_3e54626ab3_447
                                value_450 = _Cell(value_449)
                                _stmt_stack[-1].append(value_450)
                                value_451 = "for"
                                value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_451,))
                                _stmt_stack[-1].append(value_452)
                                value_453 = _Cell(value_452)
                                _stmt_stack[-1].append(value_453)
                                value_454 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_450, value_453)
                                _stmt_stack[-1].append(value_454)
                                local_t2p_l309_1a90556cb8_454 = value_454
                                _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_454)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_456 = local_t2p_l308_3e54626ab3_447
                                value_457 = _Cell(value_456)
                                _stmt_stack[-1].append(value_457)
                                value_458 = local_t2p_l309_1a90556cb8_454
                                value_459 = _Cell(value_458)
                                _stmt_stack[-1].append(value_459)
                                value_460 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_457, value_459)
                                _stmt_stack[-1].append(value_460)
                                local_t2p_l310_3975a271aa_460 = value_460
                                _roots.scopes[-1].append(local_t2p_l310_3975a271aa_460)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_462 = local_t2p_l310_3975a271aa_460
                            value_463 = _Cell(value_462)
                            _stmt_stack[-1].append(value_463)
                            value_464 = local_t2p_l308_3e54626ab3_447
                            value_465 = _Cell(value_464)
                            _stmt_stack[-1].append(value_465)
                            value_466 = local_t2p_l309_1a90556cb8_454
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            with _roots.heap.scope_context:
                                try:
                                    value_468 = "cordis.root"
                                    value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_468,))
                                    value_470 = _Cell(value_469)
                                    value_471 = _Vector([value_470], 1)
                                    local_t2p_l311_53ad2dc0e0_471 = _roots.bind(_Cell(value_471))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_473 = _roots.keep(local_t2p_l311_53ad2dc0e0_471)
                                value_474 = value_473
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_463, value_465, value_467, value_475)
                            _stmt_stack[-1].append(value_476)
                            value_477 = value_476
                        value_478 = _Cell(value_477)
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_443, value_444, value_478)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_480 = local_t2p_l279_6d31a1df08_174
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell("effect")
                        _stmt_stack[-1].append(value_482)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_483 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_483)
                                value_484 = _Cell(True)
                                _stmt_stack[-1].append(value_484)
                                value_485 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_483, value_484)
                                _stmt_stack[-1].append(value_485)
                                local_t2p_l312_ab6f8b126c_485 = value_485
                                _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_485)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_487 = local_t2p_l312_ab6f8b126c_485
                                value_488 = _Cell(value_487)
                                _stmt_stack[-1].append(value_488)
                                value_489 = "for"
                                value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                                _stmt_stack[-1].append(value_490)
                                value_491 = _Cell(value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_488, value_491)
                                _stmt_stack[-1].append(value_492)
                                local_t2p_l313_f74b5ddcdd_492 = value_492
                                _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_492)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_494 = local_t2p_l312_ab6f8b126c_485
                                value_495 = _Cell(value_494)
                                _stmt_stack[-1].append(value_495)
                                value_496 = local_t2p_l313_f74b5ddcdd_492
                                value_497 = _Cell(value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_495, value_497)
                                _stmt_stack[-1].append(value_498)
                                local_t2p_l314_1c638b37ab_498 = value_498
                                _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_498)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_500 = local_t2p_l314_1c638b37ab_498
                            value_501 = _Cell(value_500)
                            _stmt_stack[-1].append(value_501)
                            value_502 = local_t2p_l312_ab6f8b126c_485
                            value_503 = _Cell(value_502)
                            _stmt_stack[-1].append(value_503)
                            value_504 = local_t2p_l313_f74b5ddcdd_492
                            value_505 = _Cell(value_504)
                            _stmt_stack[-1].append(value_505)
                            with _roots.heap.scope_context:
                                try:
                                    value_506 = "cordis.effect"
                                    value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_506,))
                                    value_508 = _Cell(value_507)
                                    value_509 = _Vector([value_508], 1)
                                    local_t2p_l315_124c45f2b1_509 = _roots.bind(_Cell(value_509))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_511 = _roots.keep(local_t2p_l315_124c45f2b1_509)
                                value_512 = value_511
                            value_513 = _Cell(value_512)
                            _stmt_stack[-1].append(value_513)
                            value_514 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_501, value_503, value_505, value_513)
                            _stmt_stack[-1].append(value_514)
                            value_515 = value_514
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_481, value_482, value_516)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_518 = local_t2p_l279_6d31a1df08_174
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell("filter")
                        _stmt_stack[-1].append(value_520)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_521 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_521)
                                value_522 = _Cell(True)
                                _stmt_stack[-1].append(value_522)
                                value_523 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_521, value_522)
                                _stmt_stack[-1].append(value_523)
                                local_t2p_l316_152145f1e3_523 = value_523
                                _roots.scopes[-1].append(local_t2p_l316_152145f1e3_523)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_525 = local_t2p_l316_152145f1e3_523
                                value_526 = _Cell(value_525)
                                _stmt_stack[-1].append(value_526)
                                value_527 = "for"
                                value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_527,))
                                _stmt_stack[-1].append(value_528)
                                value_529 = _Cell(value_528)
                                _stmt_stack[-1].append(value_529)
                                value_530 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_526, value_529)
                                _stmt_stack[-1].append(value_530)
                                local_t2p_l317_421895d534_530 = value_530
                                _roots.scopes[-1].append(local_t2p_l317_421895d534_530)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_532 = local_t2p_l316_152145f1e3_523
                                value_533 = _Cell(value_532)
                                _stmt_stack[-1].append(value_533)
                                value_534 = local_t2p_l317_421895d534_530
                                value_535 = _Cell(value_534)
                                _stmt_stack[-1].append(value_535)
                                value_536 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_533, value_535)
                                _stmt_stack[-1].append(value_536)
                                local_t2p_l318_9016ab678c_536 = value_536
                                _roots.scopes[-1].append(local_t2p_l318_9016ab678c_536)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_538 = local_t2p_l318_9016ab678c_536
                            value_539 = _Cell(value_538)
                            _stmt_stack[-1].append(value_539)
                            value_540 = local_t2p_l316_152145f1e3_523
                            value_541 = _Cell(value_540)
                            _stmt_stack[-1].append(value_541)
                            value_542 = local_t2p_l317_421895d534_530
                            value_543 = _Cell(value_542)
                            _stmt_stack[-1].append(value_543)
                            with _roots.heap.scope_context:
                                try:
                                    value_544 = "cordis.filter"
                                    value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_544,))
                                    value_546 = _Cell(value_545)
                                    value_547 = _Vector([value_546], 1)
                                    local_t2p_l319_55f9447d0a_547 = _roots.bind(_Cell(value_547))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_549 = _roots.keep(local_t2p_l319_55f9447d0a_547)
                                value_550 = value_549
                            value_551 = _Cell(value_550)
                            _stmt_stack[-1].append(value_551)
                            value_552 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_539, value_541, value_543, value_551)
                            _stmt_stack[-1].append(value_552)
                            value_553 = value_552
                        value_554 = _Cell(value_553)
                        _stmt_stack[-1].append(value_554)
                        value_555 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_519, value_520, value_554)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_556 = local_t2p_l279_6d31a1df08_174
                        value_557 = _Cell(value_556)
                        _stmt_stack[-1].append(value_557)
                        value_558 = _Cell("isolate")
                        _stmt_stack[-1].append(value_558)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_559 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_559)
                                value_560 = _Cell(True)
                                _stmt_stack[-1].append(value_560)
                                value_561 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_559, value_560)
                                _stmt_stack[-1].append(value_561)
                                local_t2p_l320_011cf9de93_561 = value_561
                                _roots.scopes[-1].append(local_t2p_l320_011cf9de93_561)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_563 = local_t2p_l320_011cf9de93_561
                                value_564 = _Cell(value_563)
                                _stmt_stack[-1].append(value_564)
                                value_565 = "for"
                                value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_565,))
                                _stmt_stack[-1].append(value_566)
                                value_567 = _Cell(value_566)
                                _stmt_stack[-1].append(value_567)
                                value_568 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_564, value_567)
                                _stmt_stack[-1].append(value_568)
                                local_t2p_l321_fbd27d887b_568 = value_568
                                _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_568)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_570 = local_t2p_l320_011cf9de93_561
                                value_571 = _Cell(value_570)
                                _stmt_stack[-1].append(value_571)
                                value_572 = local_t2p_l321_fbd27d887b_568
                                value_573 = _Cell(value_572)
                                _stmt_stack[-1].append(value_573)
                                value_574 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_571, value_573)
                                _stmt_stack[-1].append(value_574)
                                local_t2p_l322_de35ee4485_574 = value_574
                                _roots.scopes[-1].append(local_t2p_l322_de35ee4485_574)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_576 = local_t2p_l322_de35ee4485_574
                            value_577 = _Cell(value_576)
                            _stmt_stack[-1].append(value_577)
                            value_578 = local_t2p_l320_011cf9de93_561
                            value_579 = _Cell(value_578)
                            _stmt_stack[-1].append(value_579)
                            value_580 = local_t2p_l321_fbd27d887b_568
                            value_581 = _Cell(value_580)
                            _stmt_stack[-1].append(value_581)
                            with _roots.heap.scope_context:
                                try:
                                    value_582 = "cordis.isolate"
                                    value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_582,))
                                    value_584 = _Cell(value_583)
                                    value_585 = _Vector([value_584], 1)
                                    local_t2p_l323_ed570822ba_585 = _roots.bind(_Cell(value_585))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_587 = _roots.keep(local_t2p_l323_ed570822ba_585)
                                value_588 = value_587
                            value_589 = _Cell(value_588)
                            _stmt_stack[-1].append(value_589)
                            value_590 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_577, value_579, value_581, value_589)
                            _stmt_stack[-1].append(value_590)
                            value_591 = value_590
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_557, value_558, value_592)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_594 = local_t2p_l279_6d31a1df08_174
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        value_596 = _Cell("intercept")
                        _stmt_stack[-1].append(value_596)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_597 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_597)
                                value_598 = _Cell(True)
                                _stmt_stack[-1].append(value_598)
                                value_599 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_597, value_598)
                                _stmt_stack[-1].append(value_599)
                                local_t2p_l324_b4cf9a5979_599 = value_599
                                _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_599)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_601 = local_t2p_l324_b4cf9a5979_599
                                value_602 = _Cell(value_601)
                                _stmt_stack[-1].append(value_602)
                                value_603 = "for"
                                value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_603,))
                                _stmt_stack[-1].append(value_604)
                                value_605 = _Cell(value_604)
                                _stmt_stack[-1].append(value_605)
                                value_606 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_602, value_605)
                                _stmt_stack[-1].append(value_606)
                                local_t2p_l325_70cef00322_606 = value_606
                                _roots.scopes[-1].append(local_t2p_l325_70cef00322_606)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_608 = local_t2p_l324_b4cf9a5979_599
                                value_609 = _Cell(value_608)
                                _stmt_stack[-1].append(value_609)
                                value_610 = local_t2p_l325_70cef00322_606
                                value_611 = _Cell(value_610)
                                _stmt_stack[-1].append(value_611)
                                value_612 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_609, value_611)
                                _stmt_stack[-1].append(value_612)
                                local_t2p_l326_c078a6d1d4_612 = value_612
                                _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_612)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_614 = local_t2p_l326_c078a6d1d4_612
                            value_615 = _Cell(value_614)
                            _stmt_stack[-1].append(value_615)
                            value_616 = local_t2p_l324_b4cf9a5979_599
                            value_617 = _Cell(value_616)
                            _stmt_stack[-1].append(value_617)
                            value_618 = local_t2p_l325_70cef00322_606
                            value_619 = _Cell(value_618)
                            _stmt_stack[-1].append(value_619)
                            with _roots.heap.scope_context:
                                try:
                                    value_620 = "cordis.intercept"
                                    value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_620,))
                                    value_622 = _Cell(value_621)
                                    value_623 = _Vector([value_622], 1)
                                    local_t2p_l327_e6eb69a503_623 = _roots.bind(_Cell(value_623))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_625 = _roots.keep(local_t2p_l327_e6eb69a503_623)
                                value_626 = value_625
                            value_627 = _Cell(value_626)
                            _stmt_stack[-1].append(value_627)
                            value_628 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_615, value_617, value_619, value_627)
                            _stmt_stack[-1].append(value_628)
                            value_629 = value_628
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_595, value_596, value_630)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_632 = local_t2p_l279_6d31a1df08_174
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = _Cell("init")
                        _stmt_stack[-1].append(value_634)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_635 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_635)
                                value_636 = _Cell(True)
                                _stmt_stack[-1].append(value_636)
                                value_637 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_635, value_636)
                                _stmt_stack[-1].append(value_637)
                                local_t2p_l328_670452ffce_637 = value_637
                                _roots.scopes[-1].append(local_t2p_l328_670452ffce_637)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_639 = local_t2p_l328_670452ffce_637
                                value_640 = _Cell(value_639)
                                _stmt_stack[-1].append(value_640)
                                value_641 = "for"
                                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_641,))
                                _stmt_stack[-1].append(value_642)
                                value_643 = _Cell(value_642)
                                _stmt_stack[-1].append(value_643)
                                value_644 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_640, value_643)
                                _stmt_stack[-1].append(value_644)
                                local_t2p_l329_66e44cccec_644 = value_644
                                _roots.scopes[-1].append(local_t2p_l329_66e44cccec_644)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_646 = local_t2p_l328_670452ffce_637
                                value_647 = _Cell(value_646)
                                _stmt_stack[-1].append(value_647)
                                value_648 = local_t2p_l329_66e44cccec_644
                                value_649 = _Cell(value_648)
                                _stmt_stack[-1].append(value_649)
                                value_650 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_647, value_649)
                                _stmt_stack[-1].append(value_650)
                                local_t2p_l330_a7a556d2e6_650 = value_650
                                _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_650)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_652 = local_t2p_l330_a7a556d2e6_650
                            value_653 = _Cell(value_652)
                            _stmt_stack[-1].append(value_653)
                            value_654 = local_t2p_l328_670452ffce_637
                            value_655 = _Cell(value_654)
                            _stmt_stack[-1].append(value_655)
                            value_656 = local_t2p_l329_66e44cccec_644
                            value_657 = _Cell(value_656)
                            _stmt_stack[-1].append(value_657)
                            with _roots.heap.scope_context:
                                try:
                                    value_658 = "cordis.init"
                                    value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_658,))
                                    value_660 = _Cell(value_659)
                                    value_661 = _Vector([value_660], 1)
                                    local_t2p_l331_04a0b96ad3_661 = _roots.bind(_Cell(value_661))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_663 = _roots.keep(local_t2p_l331_04a0b96ad3_661)
                                value_664 = value_663
                            value_665 = _Cell(value_664)
                            _stmt_stack[-1].append(value_665)
                            value_666 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_653, value_655, value_657, value_665)
                            _stmt_stack[-1].append(value_666)
                            value_667 = value_666
                        value_668 = _Cell(value_667)
                        _stmt_stack[-1].append(value_668)
                        value_669 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_633, value_634, value_668)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_670 = local_t2p_l279_6d31a1df08_174
                        value_671 = _Cell(value_670)
                        _stmt_stack[-1].append(value_671)
                        value_672 = _Cell("check")
                        _stmt_stack[-1].append(value_672)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_673 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_673)
                                value_674 = _Cell(True)
                                _stmt_stack[-1].append(value_674)
                                value_675 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_673, value_674)
                                _stmt_stack[-1].append(value_675)
                                local_t2p_l332_2e8e5cea2c_675 = value_675
                                _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_675)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_677 = local_t2p_l332_2e8e5cea2c_675
                                value_678 = _Cell(value_677)
                                _stmt_stack[-1].append(value_678)
                                value_679 = "for"
                                value_680 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_679,))
                                _stmt_stack[-1].append(value_680)
                                value_681 = _Cell(value_680)
                                _stmt_stack[-1].append(value_681)
                                value_682 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_678, value_681)
                                _stmt_stack[-1].append(value_682)
                                local_t2p_l333_c4a0bbdee7_682 = value_682
                                _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_682)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_684 = local_t2p_l332_2e8e5cea2c_675
                                value_685 = _Cell(value_684)
                                _stmt_stack[-1].append(value_685)
                                value_686 = local_t2p_l333_c4a0bbdee7_682
                                value_687 = _Cell(value_686)
                                _stmt_stack[-1].append(value_687)
                                value_688 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_685, value_687)
                                _stmt_stack[-1].append(value_688)
                                local_t2p_l334_b526001ead_688 = value_688
                                _roots.scopes[-1].append(local_t2p_l334_b526001ead_688)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_690 = local_t2p_l334_b526001ead_688
                            value_691 = _Cell(value_690)
                            _stmt_stack[-1].append(value_691)
                            value_692 = local_t2p_l332_2e8e5cea2c_675
                            value_693 = _Cell(value_692)
                            _stmt_stack[-1].append(value_693)
                            value_694 = local_t2p_l333_c4a0bbdee7_682
                            value_695 = _Cell(value_694)
                            _stmt_stack[-1].append(value_695)
                            with _roots.heap.scope_context:
                                try:
                                    value_696 = "cordis.check"
                                    value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                                    value_698 = _Cell(value_697)
                                    value_699 = _Vector([value_698], 1)
                                    local_t2p_l335_a902c26e78_699 = _roots.bind(_Cell(value_699))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_701 = _roots.keep(local_t2p_l335_a902c26e78_699)
                                value_702 = value_701
                            value_703 = _Cell(value_702)
                            _stmt_stack[-1].append(value_703)
                            value_704 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_691, value_693, value_695, value_703)
                            _stmt_stack[-1].append(value_704)
                            value_705 = value_704
                        value_706 = _Cell(value_705)
                        _stmt_stack[-1].append(value_706)
                        value_707 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_671, value_672, value_706)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_708 = local_t2p_l279_6d31a1df08_174
                        value_709 = _Cell(value_708)
                        _stmt_stack[-1].append(value_709)
                        value_710 = _Cell("invoke")
                        _stmt_stack[-1].append(value_710)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_711 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_711)
                                value_712 = _Cell(True)
                                _stmt_stack[-1].append(value_712)
                                value_713 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_711, value_712)
                                _stmt_stack[-1].append(value_713)
                                local_t2p_l336_38fbb941ca_713 = value_713
                                _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_713)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_715 = local_t2p_l336_38fbb941ca_713
                                value_716 = _Cell(value_715)
                                _stmt_stack[-1].append(value_716)
                                value_717 = "for"
                                value_718 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_717,))
                                _stmt_stack[-1].append(value_718)
                                value_719 = _Cell(value_718)
                                _stmt_stack[-1].append(value_719)
                                value_720 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_716, value_719)
                                _stmt_stack[-1].append(value_720)
                                local_t2p_l337_e2a8cb9c5b_720 = value_720
                                _roots.scopes[-1].append(local_t2p_l337_e2a8cb9c5b_720)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_722 = local_t2p_l336_38fbb941ca_713
                                value_723 = _Cell(value_722)
                                _stmt_stack[-1].append(value_723)
                                value_724 = local_t2p_l337_e2a8cb9c5b_720
                                value_725 = _Cell(value_724)
                                _stmt_stack[-1].append(value_725)
                                value_726 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_723, value_725)
                                _stmt_stack[-1].append(value_726)
                                local_t2p_l338_73e917c1d2_726 = value_726
                                _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_726)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_728 = local_t2p_l338_73e917c1d2_726
                            value_729 = _Cell(value_728)
                            _stmt_stack[-1].append(value_729)
                            value_730 = local_t2p_l336_38fbb941ca_713
                            value_731 = _Cell(value_730)
                            _stmt_stack[-1].append(value_731)
                            value_732 = local_t2p_l337_e2a8cb9c5b_720
                            value_733 = _Cell(value_732)
                            _stmt_stack[-1].append(value_733)
                            with _roots.heap.scope_context:
                                try:
                                    value_734 = "cordis.invoke"
                                    value_735 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_734,))
                                    value_736 = _Cell(value_735)
                                    value_737 = _Vector([value_736], 1)
                                    local_t2p_l339_697156627f_737 = _roots.bind(_Cell(value_737))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_739 = _roots.keep(local_t2p_l339_697156627f_737)
                                value_740 = value_739
                            value_741 = _Cell(value_740)
                            _stmt_stack[-1].append(value_741)
                            value_742 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_729, value_731, value_733, value_741)
                            _stmt_stack[-1].append(value_742)
                            value_743 = value_742
                        value_744 = _Cell(value_743)
                        _stmt_stack[-1].append(value_744)
                        value_745 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_709, value_710, value_744)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_746 = local_t2p_l279_6d31a1df08_174
                        value_747 = _Cell(value_746)
                        _stmt_stack[-1].append(value_747)
                        value_748 = _Cell("metadata")
                        _stmt_stack[-1].append(value_748)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_749 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_749)
                                value_750 = _Cell(True)
                                _stmt_stack[-1].append(value_750)
                                value_751 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_749, value_750)
                                _stmt_stack[-1].append(value_751)
                                local_t2p_l340_8671252379_751 = value_751
                                _roots.scopes[-1].append(local_t2p_l340_8671252379_751)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_753 = local_t2p_l340_8671252379_751
                                value_754 = _Cell(value_753)
                                _stmt_stack[-1].append(value_754)
                                value_755 = "for"
                                value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_755,))
                                _stmt_stack[-1].append(value_756)
                                value_757 = _Cell(value_756)
                                _stmt_stack[-1].append(value_757)
                                value_758 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_754, value_757)
                                _stmt_stack[-1].append(value_758)
                                local_t2p_l341_e05c5baa67_758 = value_758
                                _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_758)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_760 = local_t2p_l340_8671252379_751
                                value_761 = _Cell(value_760)
                                _stmt_stack[-1].append(value_761)
                                value_762 = local_t2p_l341_e05c5baa67_758
                                value_763 = _Cell(value_762)
                                _stmt_stack[-1].append(value_763)
                                value_764 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_761, value_763)
                                _stmt_stack[-1].append(value_764)
                                local_t2p_l342_b343c6b969_764 = value_764
                                _roots.scopes[-1].append(local_t2p_l342_b343c6b969_764)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_766 = local_t2p_l342_b343c6b969_764
                            value_767 = _Cell(value_766)
                            _stmt_stack[-1].append(value_767)
                            value_768 = local_t2p_l340_8671252379_751
                            value_769 = _Cell(value_768)
                            _stmt_stack[-1].append(value_769)
                            value_770 = local_t2p_l341_e05c5baa67_758
                            value_771 = _Cell(value_770)
                            _stmt_stack[-1].append(value_771)
                            with _roots.heap.scope_context:
                                try:
                                    value_772 = "cordis.metadata"
                                    value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_772,))
                                    value_774 = _Cell(value_773)
                                    value_775 = _Vector([value_774], 1)
                                    local_t2p_l343_a5205c3b57_775 = _roots.bind(_Cell(value_775))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_777 = _roots.keep(local_t2p_l343_a5205c3b57_775)
                                value_778 = value_777
                            value_779 = _Cell(value_778)
                            _stmt_stack[-1].append(value_779)
                            value_780 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_767, value_769, value_771, value_779)
                            _stmt_stack[-1].append(value_780)
                            value_781 = value_780
                        value_782 = _Cell(value_781)
                        _stmt_stack[-1].append(value_782)
                        value_783 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_747, value_748, value_782)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_784 = local_t2p_l279_6d31a1df08_174
                        value_785 = _Cell(value_784)
                        _stmt_stack[-1].append(value_785)
                        value_786 = _Cell("extend")
                        _stmt_stack[-1].append(value_786)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_787 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_787)
                                value_788 = _Cell(True)
                                _stmt_stack[-1].append(value_788)
                                value_789 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_787, value_788)
                                _stmt_stack[-1].append(value_789)
                                local_t2p_l344_14dfc5db96_789 = value_789
                                _roots.scopes[-1].append(local_t2p_l344_14dfc5db96_789)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_791 = local_t2p_l344_14dfc5db96_789
                                value_792 = _Cell(value_791)
                                _stmt_stack[-1].append(value_792)
                                value_793 = "for"
                                value_794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_793,))
                                _stmt_stack[-1].append(value_794)
                                value_795 = _Cell(value_794)
                                _stmt_stack[-1].append(value_795)
                                value_796 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_792, value_795)
                                _stmt_stack[-1].append(value_796)
                                local_t2p_l345_3f7dd99a61_796 = value_796
                                _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_796)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_798 = local_t2p_l344_14dfc5db96_789
                                value_799 = _Cell(value_798)
                                _stmt_stack[-1].append(value_799)
                                value_800 = local_t2p_l345_3f7dd99a61_796
                                value_801 = _Cell(value_800)
                                _stmt_stack[-1].append(value_801)
                                value_802 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_799, value_801)
                                _stmt_stack[-1].append(value_802)
                                local_t2p_l346_6915abd1f2_802 = value_802
                                _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_802)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_804 = local_t2p_l346_6915abd1f2_802
                            value_805 = _Cell(value_804)
                            _stmt_stack[-1].append(value_805)
                            value_806 = local_t2p_l344_14dfc5db96_789
                            value_807 = _Cell(value_806)
                            _stmt_stack[-1].append(value_807)
                            value_808 = local_t2p_l345_3f7dd99a61_796
                            value_809 = _Cell(value_808)
                            _stmt_stack[-1].append(value_809)
                            with _roots.heap.scope_context:
                                try:
                                    value_810 = "cordis.extend"
                                    value_811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_810,))
                                    value_812 = _Cell(value_811)
                                    value_813 = _Vector([value_812], 1)
                                    local_t2p_l347_8684e3be51_813 = _roots.bind(_Cell(value_813))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_815 = _roots.keep(local_t2p_l347_8684e3be51_813)
                                value_816 = value_815
                            value_817 = _Cell(value_816)
                            _stmt_stack[-1].append(value_817)
                            value_818 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_805, value_807, value_809, value_817)
                            _stmt_stack[-1].append(value_818)
                            value_819 = value_818
                        value_820 = _Cell(value_819)
                        _stmt_stack[-1].append(value_820)
                        value_821 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_785, value_786, value_820)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_822 = local_t2p_l279_6d31a1df08_174
                        value_823 = _Cell(value_822)
                        _stmt_stack[-1].append(value_823)
                        value_824 = _Cell("tracker")
                        _stmt_stack[-1].append(value_824)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_825 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_825)
                                value_826 = _Cell(True)
                                _stmt_stack[-1].append(value_826)
                                value_827 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_825, value_826)
                                _stmt_stack[-1].append(value_827)
                                local_t2p_l348_5ae7dcd2e8_827 = value_827
                                _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_827)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_829 = local_t2p_l348_5ae7dcd2e8_827
                                value_830 = _Cell(value_829)
                                _stmt_stack[-1].append(value_830)
                                value_831 = "for"
                                value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_831,))
                                _stmt_stack[-1].append(value_832)
                                value_833 = _Cell(value_832)
                                _stmt_stack[-1].append(value_833)
                                value_834 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_830, value_833)
                                _stmt_stack[-1].append(value_834)
                                local_t2p_l349_5e2d6d5316_834 = value_834
                                _roots.scopes[-1].append(local_t2p_l349_5e2d6d5316_834)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_836 = local_t2p_l348_5ae7dcd2e8_827
                                value_837 = _Cell(value_836)
                                _stmt_stack[-1].append(value_837)
                                value_838 = local_t2p_l349_5e2d6d5316_834
                                value_839 = _Cell(value_838)
                                _stmt_stack[-1].append(value_839)
                                value_840 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_837, value_839)
                                _stmt_stack[-1].append(value_840)
                                local_t2p_l350_8dda48208b_840 = value_840
                                _roots.scopes[-1].append(local_t2p_l350_8dda48208b_840)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_842 = local_t2p_l350_8dda48208b_840
                            value_843 = _Cell(value_842)
                            _stmt_stack[-1].append(value_843)
                            value_844 = local_t2p_l348_5ae7dcd2e8_827
                            value_845 = _Cell(value_844)
                            _stmt_stack[-1].append(value_845)
                            value_846 = local_t2p_l349_5e2d6d5316_834
                            value_847 = _Cell(value_846)
                            _stmt_stack[-1].append(value_847)
                            with _roots.heap.scope_context:
                                try:
                                    value_848 = "cordis.tracker"
                                    value_849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_848,))
                                    value_850 = _Cell(value_849)
                                    value_851 = _Vector([value_850], 1)
                                    local_t2p_l351_b2d5fd1391_851 = _roots.bind(_Cell(value_851))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_853 = _roots.keep(local_t2p_l351_b2d5fd1391_851)
                                value_854 = value_853
                            value_855 = _Cell(value_854)
                            _stmt_stack[-1].append(value_855)
                            value_856 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_843, value_845, value_847, value_855)
                            _stmt_stack[-1].append(value_856)
                            value_857 = value_856
                        value_858 = _Cell(value_857)
                        _stmt_stack[-1].append(value_858)
                        value_859 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_823, value_824, value_858)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_860 = local_t2p_l279_6d31a1df08_174
                        value_861 = _Cell(value_860)
                        _stmt_stack[-1].append(value_861)
                        value_862 = _Cell("mergeIntercept")
                        _stmt_stack[-1].append(value_862)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_863 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_863)
                                value_864 = _Cell(True)
                                _stmt_stack[-1].append(value_864)
                                value_865 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_863, value_864)
                                _stmt_stack[-1].append(value_865)
                                local_t2p_l352_a99d0414e6_865 = value_865
                                _roots.scopes[-1].append(local_t2p_l352_a99d0414e6_865)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_867 = local_t2p_l352_a99d0414e6_865
                                value_868 = _Cell(value_867)
                                _stmt_stack[-1].append(value_868)
                                value_869 = "for"
                                value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_869,))
                                _stmt_stack[-1].append(value_870)
                                value_871 = _Cell(value_870)
                                _stmt_stack[-1].append(value_871)
                                value_872 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_868, value_871)
                                _stmt_stack[-1].append(value_872)
                                local_t2p_l353_e7ab0aad91_872 = value_872
                                _roots.scopes[-1].append(local_t2p_l353_e7ab0aad91_872)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_874 = local_t2p_l352_a99d0414e6_865
                                value_875 = _Cell(value_874)
                                _stmt_stack[-1].append(value_875)
                                value_876 = local_t2p_l353_e7ab0aad91_872
                                value_877 = _Cell(value_876)
                                _stmt_stack[-1].append(value_877)
                                value_878 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_875, value_877)
                                _stmt_stack[-1].append(value_878)
                                local_t2p_l354_3cc7795cc5_878 = value_878
                                _roots.scopes[-1].append(local_t2p_l354_3cc7795cc5_878)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_880 = local_t2p_l354_3cc7795cc5_878
                            value_881 = _Cell(value_880)
                            _stmt_stack[-1].append(value_881)
                            value_882 = local_t2p_l352_a99d0414e6_865
                            value_883 = _Cell(value_882)
                            _stmt_stack[-1].append(value_883)
                            value_884 = local_t2p_l353_e7ab0aad91_872
                            value_885 = _Cell(value_884)
                            _stmt_stack[-1].append(value_885)
                            with _roots.heap.scope_context:
                                try:
                                    value_886 = "cordis.mergeIntercept"
                                    value_887 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_886,))
                                    value_888 = _Cell(value_887)
                                    value_889 = _Vector([value_888], 1)
                                    local_t2p_l355_f589554cb5_889 = _roots.bind(_Cell(value_889))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_891 = _roots.keep(local_t2p_l355_f589554cb5_889)
                                value_892 = value_891
                            value_893 = _Cell(value_892)
                            _stmt_stack[-1].append(value_893)
                            value_894 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_881, value_883, value_885, value_893)
                            _stmt_stack[-1].append(value_894)
                            value_895 = value_894
                        value_896 = _Cell(value_895)
                        _stmt_stack[-1].append(value_896)
                        value_897 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_861, value_862, value_896)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_898 = local_t2p_l279_6d31a1df08_174
                        value_899 = _Cell(value_898)
                        _stmt_stack[-1].append(value_899)
                        value_900 = _Cell("resolveIntercept")
                        _stmt_stack[-1].append(value_900)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_901 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_901)
                                value_902 = _Cell(True)
                                _stmt_stack[-1].append(value_902)
                                value_903 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_901, value_902)
                                _stmt_stack[-1].append(value_903)
                                local_t2p_l356_bd67c8ae33_903 = value_903
                                _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_903)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_905 = local_t2p_l356_bd67c8ae33_903
                                value_906 = _Cell(value_905)
                                _stmt_stack[-1].append(value_906)
                                value_907 = "for"
                                value_908 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_907,))
                                _stmt_stack[-1].append(value_908)
                                value_909 = _Cell(value_908)
                                _stmt_stack[-1].append(value_909)
                                value_910 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_906, value_909)
                                _stmt_stack[-1].append(value_910)
                                local_t2p_l357_942e417ea2_910 = value_910
                                _roots.scopes[-1].append(local_t2p_l357_942e417ea2_910)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_912 = local_t2p_l356_bd67c8ae33_903
                                value_913 = _Cell(value_912)
                                _stmt_stack[-1].append(value_913)
                                value_914 = local_t2p_l357_942e417ea2_910
                                value_915 = _Cell(value_914)
                                _stmt_stack[-1].append(value_915)
                                value_916 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_913, value_915)
                                _stmt_stack[-1].append(value_916)
                                local_t2p_l358_0a0b7adb78_916 = value_916
                                _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_916)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_918 = local_t2p_l358_0a0b7adb78_916
                            value_919 = _Cell(value_918)
                            _stmt_stack[-1].append(value_919)
                            value_920 = local_t2p_l356_bd67c8ae33_903
                            value_921 = _Cell(value_920)
                            _stmt_stack[-1].append(value_921)
                            value_922 = local_t2p_l357_942e417ea2_910
                            value_923 = _Cell(value_922)
                            _stmt_stack[-1].append(value_923)
                            with _roots.heap.scope_context:
                                try:
                                    value_924 = "cordis.resolveIntercept"
                                    value_925 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_924,))
                                    value_926 = _Cell(value_925)
                                    value_927 = _Vector([value_926], 1)
                                    local_t2p_l359_4d42653e51_927 = _roots.bind(_Cell(value_927))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_929 = _roots.keep(local_t2p_l359_4d42653e51_927)
                                value_930 = value_929
                            value_931 = _Cell(value_930)
                            _stmt_stack[-1].append(value_931)
                            value_932 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_919, value_921, value_923, value_931)
                            _stmt_stack[-1].append(value_932)
                            value_933 = value_932
                        value_934 = _Cell(value_933)
                        _stmt_stack[-1].append(value_934)
                        value_935 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_899, value_900, value_934)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_936 = local_t2p_l279_6d31a1df08_174
                    value_937 = value_936
                value_938 = _Cell(value_937)
                _stmt_stack[-1].append(value_938)
                value_939 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_938)
            except (_Return, _Thrown) as _stmt_error:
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
                value_940 = state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321.get()
                _stmt_stack[-1].append(value_940)
                value_941 = _Cell(value_940)
                _stmt_stack[-1].append(value_941)
                value_942 = _Cell("")
                _stmt_stack[-1].append(value_942)
                value_943 = _Cell("")
                _stmt_stack[-1].append(value_943)
                def value_944():
                    def invoke(argument0, argument1, argument2):
                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                    def clone():
                        return value_944()
                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866), (state, ))
                value_945 = _roots.keep(value_944())
                value_946 = _Cell(value_945)
                _stmt_stack[-1].append(value_946)
                value_947 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, value_942, value_943, value_946)
                _stmt_stack[-1].append(value_947)
                value_948 = _Cell(value_947)
                _stmt_stack[-1].append(value_948)
                value_949 = _Cell("constructor")
                _stmt_stack[-1].append(value_949)
                value_950 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_948, value_949)
                _stmt_stack[-1].append(value_950)
                value_951 = _Cell(value_950)
                _stmt_stack[-1].append(value_951)
                value_952 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_941, value_951)
            except (_Return, _Thrown) as _stmt_error:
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
                value_953 = state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8.get()
                _stmt_stack[-1].append(value_953)
                value_954 = _Cell(value_953)
                _stmt_stack[-1].append(value_954)
                value_955 = _Cell("")
                _stmt_stack[-1].append(value_955)
                value_956 = _Cell("")
                _stmt_stack[-1].append(value_956)
                value_957 = _Cell(True)
                _stmt_stack[-1].append(value_957)
                value_958 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a4751a1641(state, value_955, value_956, value_957)
                _stmt_stack[-1].append(value_958)
                value_959 = _Cell(value_958)
                _stmt_stack[-1].append(value_959)
                value_960 = _Cell("constructor")
                _stmt_stack[-1].append(value_960)
                value_961 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_959, value_960)
                _stmt_stack[-1].append(value_961)
                value_962 = _Cell(value_961)
                _stmt_stack[-1].append(value_962)
                value_963 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_954, value_962)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df = False
def fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df = True
    with state._heap.frame(state, (local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("sn")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l407_abe4c55afc_6 = value_6
                _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l407_abe4c55afc_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l405_1e5446f27f_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("weak")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l408_0278637f05_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l408_0278637f05_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l408_0278637f05_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "get"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l409_9f61996219_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l409_9f61996219_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l408_0278637f05_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l409_9f61996219_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l410_988862de5b_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l410_988862de5b_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l410_988862de5b_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l408_0278637f05_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l409_9f61996219_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l406_d8306e591d_2.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l411_d1da75cbbd_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l411_d1da75cbbd_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l407_abe4c55afc_6
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                value_50 = not (value_49)
                value_51 = value_50
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                if value_54:
                    try:
                        value_55 = False
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                        _roots.operands[0].append(value_56)
                        return value_56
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
                        value_57 = local_t2p_l405_1e5446f27f_1.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("map")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l412_d6f2a82f83_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l412_d6f2a82f83_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = "delete"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l413_db0194291d_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l413_db0194291d_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l412_d6f2a82f83_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l413_db0194291d_67
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l414_2e85eb511f_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l414_2e85eb511f_73
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l412_d6f2a82f83_60
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l413_db0194291d_67
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_81 = local_t2p_l407_abe4c55afc_6
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _roots.keep(_Vector([value_84], 1))
                            local_t2p_l415_301f0c8f2d_85 = _roots.bind(_Cell(value_85))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_87 = _roots.keep(local_t2p_l415_301f0c8f2d_85)
                        value_88 = value_87
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = value_90
                _roots.operands[0].append(value_91)
                return value_91
            except (_Return, _Thrown) as _stmt_error:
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
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_92)
                return value_92
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f = False
def fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f, unit_647b88bc90c4
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_843__990bcb527f = True
    with state._heap.frame(state, (local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l450_ac16e4845a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l451_be64301109_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7 = False
def fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7(state, local_t2p_l462_8dbc4a143e_0) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_cb2e9c20b7 = True
    with state._heap.frame(state, (local_t2p_l462_8dbc4a143e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l462_8dbc4a143e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9(state, local_t2p_l616_95e6760c10_0, local_t2p_l617_d121c3d9aa_1, local_t2p_l618_d76d2823e2_2, local_t2p_l619_1075a75d17_3, local_t2p_l620_e3a4465859_4, local_t2p_l621_978a7447ec_5, local_t2p_l622_45ac3b43a3_6, local_t2p_l623_9ee99d117b_7):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9, unit_647b88bc90c4, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9 = True
    with state._heap.frame(state, (local_t2p_l616_95e6760c10_0, local_t2p_l617_d121c3d9aa_1, local_t2p_l618_d76d2823e2_2, local_t2p_l619_1075a75d17_3, local_t2p_l620_e3a4465859_4, local_t2p_l621_978a7447ec_5, local_t2p_l622_45ac3b43a3_6, local_t2p_l623_9ee99d117b_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l616_95e6760c10_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l617_d121c3d9aa_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l618_d76d2823e2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l619_1075a75d17_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l623_9ee99d117b_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l620_e3a4465859_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l621_978a7447ec_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l623_9ee99d117b_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l623_9ee99d117b_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l623_9ee99d117b_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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
