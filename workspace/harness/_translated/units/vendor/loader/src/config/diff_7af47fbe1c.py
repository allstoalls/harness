# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1 = False
def fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1"
    global _linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1, unit_232313f05355, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l4_683efe3e44_3.get()
                        local_t2p_l5_b0cb50bf84_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l5_b0cb50bf84_5
                    value_8 = value_7.tag
                    value_9 = value_8 == 0
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l5_b0cb50bf84_5
                        value_12 = value_11.tag
                        value_13 = value_12 == 1
                        value_10 = value_13
                    if value_10:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_15)
                        value_14 = value_15
                    else:
                        value_16 = local_t2p_l5_b0cb50bf84_5
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "~standard"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("vendor")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_14 = value_24
                    value_25 = _roots.keep(value_14)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = "schemastery"
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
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
            try:
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f = False
def fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3):
    "Generated function: fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f"
    global _linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f, unit_232313f05355, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("prototype")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l10_bfb1783f2d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_7)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l9_48b1474cb7_3.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                        value_12 = not (value_11)
                        value_13 = value_12
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l11_3de17e38ad_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_16:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l11_3de17e38ad_14.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                                    value_20 = not (value_19)
                                    if value_20:
                                        def value_21():
                                            _stmt_stack.append([])
                                            try:
                                                value_22 = local_t2p_l9_48b1474cb7_3.get()
                                                _stmt_stack[-1].append(value_22)
                                                value_23 = _Cell(value_22)
                                                _stmt_stack[-1].append(value_23)
                                                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_23)
                                                value_25 = value_24
                                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                                _stmt_stack[-1].append(value_26)
                                                value_27 = _Cell(value_26)
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = "object"
                                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_30)
                                                value_32 = not (value_31)
                                                value_33 = value_32
                                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                                                _stmt_stack[-1].append(value_34)
                                                local_t2p_l11_3de17e38ad_14.value = value_34
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_21()
                                    else:
                                        def value_35():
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
                                        value_35()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_36 = local_t2p_l11_3de17e38ad_14.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                                    value_39 = not (value_38)
                                    if value_39:
                                        def value_40():
                                            with _roots.heap.statement_context:
                                                value_41 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell("isJsExpr")
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell("isJsExpr")
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_42, value_43, value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_49 = local_t2p_l9_48b1474cb7_3.get()
                                                        value_50 = _Cell(value_49)
                                                        value_51 = _Vector([value_50], 1)
                                                        local_t2p_l12_ce5cecb714_51 = _roots.bind(_Cell(value_51))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_53 = _roots.keep(local_t2p_l12_ce5cecb714_51)
                                                    value_54 = value_53
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell("isJsExpr")
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(True)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_46, value_48, value_55, value_56, value_57)
                                                _stmt_stack[-1].append(value_58)
                                                local_t2p_l11_3de17e38ad_14.value = value_58
                                        value_40()
                                    else:
                                        def value_59():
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
                                        value_59()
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
                    value_60 = local_t2p_l11_3de17e38ad_14.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                if value_63:
                    try:
                        value_64 = False
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                        _roots.operands[0].append(value_65)
                        return value_65
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l10_bfb1783f2d_7
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = _Cell("Object")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(True)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l13_7c5e0b83ce_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l13_7c5e0b83ce_70
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = "getPrototypeOf"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l14_1e0578a88a_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l13_7c5e0b83ce_70
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l14_1e0578a88a_77
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l15_c11a0aeb31_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = local_t2p_l15_c11a0aeb31_83
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l13_7c5e0b83ce_70
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l14_1e0578a88a_77
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    with _roots.heap.scope_context:
                        try:
                            value_91 = local_t2p_l9_48b1474cb7_3.get()
                            value_92 = _Cell(value_91)
                            value_93 = _Vector([value_92], 1)
                            local_t2p_l16_0ee134e0ea_93 = _roots.bind(_Cell(value_93))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l16_0ee134e0ea_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_102 = local_t2p_l10_bfb1783f2d_7
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("Object")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(True)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("prototype")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_105, value_112)
                        value_114 = value_113
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l17_abcbcd630c_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l17_abcbcd630c_115
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                    if value_119:
                        value_121 = local_t2p_l17_abcbcd630c_115
                        value_120 = value_121
                    else:
                        value_122 = local_t2p_l10_bfb1783f2d_7
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_125, value_127)
                        value_129 = value_128
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_120 = value_130
                    value_131 = _roots.keep(value_120)
                _roots.operands[0].append(value_131)
                return value_131
            except (_Return, _Thrown) as _stmt_error:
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
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_132)
                return value_132
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc = False
def fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6):
    "Generated function: fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc"
    global _linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc = True
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, local_t2p_l24_80c640f929_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("left")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l25_e68f9c066f_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("right")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l26_3953cfda15_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("dict")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l27_bbe1d21ecf_18 = value_18
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = local_t2p_l23_70c7383ef8_5.get()
                        local_t2p_l28_fa5f01525c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_20)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l28_fa5f01525c_20
                    value_23 = value_22.tag
                    value_24 = value_23 == 0
                    value_25 = value_24
                    if not value_24:
                        value_26 = local_t2p_l28_fa5f01525c_20
                        value_27 = value_26.tag
                        value_28 = value_27 == 1
                        value_25 = value_28
                    if value_25:
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_30)
                        value_29 = value_30
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l28_fa5f01525c_20
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("meta")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l29_4c5d1997b2_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l29_4c5d1997b2_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l29_4c5d1997b2_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_44)
                                value_43 = value_44
                            else:
                                value_45 = local_t2p_l29_4c5d1997b2_34
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell("volatile")
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                value_43 = value_48
                            value_49 = _roots.keep(value_43)
                        value_29 = value_49
                    value_50 = _roots.keep(value_29)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = True
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        raise _Return(value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            try:
                                value_55 = local_t2p_l23_70c7383ef8_5.get()
                                local_t2p_l30_f4b3324412_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_55)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = local_t2p_l30_f4b3324412_55
                            value_58 = value_57.tag
                            value_59 = value_58 == 0
                            value_60 = value_59
                            if not value_59:
                                value_61 = local_t2p_l30_f4b3324412_55
                                value_62 = value_61.tag
                                value_63 = value_62 == 1
                                value_60 = value_63
                            if value_60:
                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_65)
                                value_64 = value_65
                            else:
                                value_66 = local_t2p_l30_f4b3324412_55
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell("type")
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                                _stmt_stack[-1].append(value_69)
                                value_64 = value_69
                            value_70 = _roots.keep(value_64)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = "object"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_71, value_74)
                        value_76 = not (value_75)
                        value_77 = value_76
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l31_c45a39a612_78 = _roots.bind(_Cell(value_78))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_80 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_80:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l31_c45a39a612_78.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                    value_84 = not (value_83)
                                    if value_84:
                                        def value_85():
                                            _stmt_stack.append([])
                                            try:
                                                value_86 = local_t2p_l23_70c7383ef8_5.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell("dict")
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                                                value_92 = not (value_91)
                                                value_93 = value_92
                                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                                _stmt_stack[-1].append(value_94)
                                                local_t2p_l31_c45a39a612_78.value = value_94
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_85()
                                    else:
                                        def value_95():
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
                                        value_95()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_96 = local_t2p_l31_c45a39a612_78.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                                    value_99 = not (value_98)
                                    if value_99:
                                        def value_100():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_101 = local_t2p_l24_80c640f929_6.get()
                                                        local_t2p_l32_adacdc6612_101 = value_101
                                                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_101)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_103 = local_t2p_l32_adacdc6612_101
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = "has"
                                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_104, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l33_2273933e52_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l33_2273933e52_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = local_t2p_l32_adacdc6612_101
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l33_2273933e52_108
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_111, value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        local_t2p_l34_ff37ecc8ca_114 = value_114
                                                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_114)
                                                    value_116 = local_t2p_l34_ff37ecc8ca_114
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = local_t2p_l32_adacdc6612_101
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = local_t2p_l33_2273933e52_108
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_122 = local_t2p_l23_70c7383ef8_5.get()
                                                            value_123 = _Cell(value_122)
                                                            value_124 = _Vector([value_123], 1)
                                                            local_t2p_l35_b2aa569bbd_124 = _roots.bind(_Cell(value_124))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_126 = _roots.keep(local_t2p_l35_b2aa569bbd_124)
                                                        value_127 = value_126
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_117, value_119, value_121, value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = value_129
                                                local_t2p_l31_c45a39a612_78.value = value_130
                                        value_100()
                                    else:
                                        def value_131():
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
                                        value_131()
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
                    value_132 = local_t2p_l31_c45a39a612_78.get()
                    _stmt_stack[-1].append(value_132)
                    value_133 = value_132
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                if value_135:
                    _stmt_stack.append([])
                    try:
                        value_136 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("deepEqual")
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("deepEqual")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_137, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        with _roots.heap.scope_context:
                            try:
                                value_144 = local_t2p_l21_5df930dc86_3.get()
                                value_145 = _Cell(value_144)
                                value_146 = local_t2p_l22_ac72df1520_4.get()
                                value_147 = _Cell(value_146)
                                value_148 = True
                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                                value_150 = _Cell(value_149)
                                value_151 = _Vector([value_145, value_147, value_150], 3)
                                local_t2p_l36_817f2a98e4_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l36_817f2a98e4_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell("deepEqual")
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(True)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_141, value_143, value_155, value_156, value_157)
                        _stmt_stack[-1].append(value_158)
                        raise _Return(value_158)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_159 = local_t2p_l25_e68f9c066f_10.get()
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                with _roots.heap.scope_context:
                    try:
                        value_161 = local_t2p_l21_5df930dc86_3.get()
                        local_t2p_l37_91a9f6584d_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_161)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_163 = local_t2p_l37_91a9f6584d_161
                    value_164 = value_163.tag
                    value_165 = value_164 == 0
                    value_166 = value_165
                    if not value_165:
                        value_167 = local_t2p_l37_91a9f6584d_161
                        value_168 = value_167.tag
                        value_169 = value_168 == 1
                        value_166 = value_169
                    if value_166:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_171 = local_t2p_l23_70c7383ef8_5.get()
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell("meta")
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                                _stmt_stack[-1].append(value_174)
                                local_t2p_l38_1ba6fabe56_174 = value_174
                                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_174)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_176 = local_t2p_l38_1ba6fabe56_174
                            value_177 = value_176.tag
                            value_178 = value_177 == 0
                            value_179 = value_178
                            if not value_178:
                                value_180 = local_t2p_l38_1ba6fabe56_174
                                value_181 = value_180.tag
                                value_182 = value_181 == 1
                                value_179 = value_182
                            if value_179:
                                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_184)
                                value_183 = value_184
                            else:
                                value_185 = local_t2p_l38_1ba6fabe56_174
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell("default")
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_186, value_187)
                                _stmt_stack[-1].append(value_188)
                                value_183 = value_188
                            value_189 = _roots.keep(value_183)
                        value_170 = value_189
                    else:
                        value_190 = local_t2p_l37_91a9f6584d_161
                        value_170 = value_190
                    value_191 = _roots.keep(value_170)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_192)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_194 = local_t2p_l26_3953cfda15_14.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                with _roots.heap.scope_context:
                    try:
                        value_196 = local_t2p_l22_ac72df1520_4.get()
                        local_t2p_l39_f5e4bdac94_196 = value_196
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_196)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_198 = local_t2p_l39_f5e4bdac94_196
                    value_199 = value_198.tag
                    value_200 = value_199 == 0
                    value_201 = value_200
                    if not value_200:
                        value_202 = local_t2p_l39_f5e4bdac94_196
                        value_203 = value_202.tag
                        value_204 = value_203 == 1
                        value_201 = value_204
                    if value_201:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l23_70c7383ef8_5.get()
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell("meta")
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_207, value_208)
                                _stmt_stack[-1].append(value_209)
                                local_t2p_l40_8779ef86a9_209 = value_209
                                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_209)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_211 = local_t2p_l40_8779ef86a9_209
                            value_212 = value_211.tag
                            value_213 = value_212 == 0
                            value_214 = value_213
                            if not value_213:
                                value_215 = local_t2p_l40_8779ef86a9_209
                                value_216 = value_215.tag
                                value_217 = value_216 == 1
                                value_214 = value_217
                            if value_214:
                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_219)
                                value_218 = value_219
                            else:
                                value_220 = local_t2p_l40_8779ef86a9_209
                                value_221 = _Cell(value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell("default")
                                _stmt_stack[-1].append(value_222)
                                value_223 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_221, value_222)
                                _stmt_stack[-1].append(value_223)
                                value_218 = value_223
                            value_224 = _roots.keep(value_218)
                        value_205 = value_224
                    else:
                        value_225 = local_t2p_l39_f5e4bdac94_196
                        value_205 = value_225
                    value_226 = _roots.keep(value_205)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_195, value_227)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_229 = _Cell("vendor_loader_src_config_diff_ts:437")
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell("isRecord")
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(1.0)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell("")
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(True)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(True)
                        _stmt_stack[-1].append(value_234)
                        def value_235():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_235()
                            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b), (state, ))
                        value_236 = _roots.keep(value_235())
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_229, value_230, value_231, value_232, value_233, value_234, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_242 = local_t2p_l25_e68f9c066f_10.get()
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = _roots.keep(_Vector([value_245], 1))
                                local_t2p_l41_2e65edf862_246 = _roots.bind(_Cell(value_246))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l41_2e65edf862_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("isRecord")
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(True)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_239, value_241, value_250, value_251, value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_254)
                        value_256 = not (value_255)
                        value_257 = value_256
                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
                        _stmt_stack[-1].append(value_258)
                        local_t2p_l42_cf6373f4d7_258 = value_258
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_260 = local_t2p_l42_cf6373f4d7_258
                    value_261 = _Cell(value_260)
                    _stmt_stack[-1].append(value_261)
                    value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_261)
                    if value_262:
                        value_264 = local_t2p_l42_cf6373f4d7_258
                        value_263 = value_264
                    else:
                        value_265 = _Cell("vendor_loader_src_config_diff_ts:437")
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell("isRecord")
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(1.0)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell("")
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(True)
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(True)
                        _stmt_stack[-1].append(value_270)
                        def value_271():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_271()
                            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b), (state, ))
                        value_272 = _roots.keep(value_271())
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_265, value_266, value_267, value_268, value_269, value_270, value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_278 = local_t2p_l26_3953cfda15_14.get()
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = _roots.keep(_Vector([value_281], 1))
                                local_t2p_l43_afdf41e8b9_282 = _roots.bind(_Cell(value_282))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_284 = _roots.keep(local_t2p_l43_afdf41e8b9_282)
                            value_285 = value_284
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell("isRecord")
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(True)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_275, value_277, value_286, value_287, value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_290)
                        value_292 = not (value_291)
                        value_293 = value_292
                        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_293,))
                        _stmt_stack[-1].append(value_294)
                        value_263 = value_294
                    value_295 = _roots.keep(value_263)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_296)
                if value_297:
                    _stmt_stack.append([])
                    try:
                        value_298 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell("deepEqual")
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell("deepEqual")
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_299, value_300, value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_306 = local_t2p_l25_e68f9c066f_10.get()
                                _stmt_stack[-1].append(value_306)
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_307)
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = local_t2p_l26_3953cfda15_14.get()
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell(value_310)
                                _stmt_stack[-1].append(value_311)
                                value_312 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = True
                                value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_314,))
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = _roots.keep(_Vector([value_309, value_313, value_316], 3))
                                local_t2p_l44_98e87f3811_317 = _roots.bind(_Cell(value_317))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_319 = _roots.keep(local_t2p_l44_98e87f3811_317)
                            value_320 = value_319
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell("deepEqual")
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell(True)
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_303, value_305, value_321, value_322, value_323)
                        _stmt_stack[-1].append(value_324)
                        raise _Return(value_324)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_325 = local_t2p_l23_70c7383ef8_5.get()
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_326)
                _stmt_stack[-1].append(value_327)
                local_t2p_l45_43479e4ff3_327 = value_327
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_327)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_329 = local_t2p_l27_bbe1d21ecf_18
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = local_t2p_l45_43479e4ff3_327
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("dict")
                _stmt_stack[-1].append(value_333)
                value_334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_332, value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_330, value_335)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_337 = local_t2p_l24_80c640f929_6.get()
                        local_t2p_l46_1d7e83e9bb_337 = value_337
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_337)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_339 = local_t2p_l46_1d7e83e9bb_337
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = "add"
                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_340, value_343)
                        _stmt_stack[-1].append(value_344)
                        local_t2p_l47_e24738c294_344 = value_344
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_344)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_346 = local_t2p_l46_1d7e83e9bb_337
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = local_t2p_l47_e24738c294_344
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_347, value_349)
                        _stmt_stack[-1].append(value_350)
                        local_t2p_l48_6e13c3f6c3_350 = value_350
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_350)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_352 = local_t2p_l48_6e13c3f6c3_350
                    value_353 = _Cell(value_352)
                    _stmt_stack[-1].append(value_353)
                    value_354 = local_t2p_l46_1d7e83e9bb_337
                    value_355 = _Cell(value_354)
                    _stmt_stack[-1].append(value_355)
                    value_356 = local_t2p_l47_e24738c294_344
                    value_357 = _Cell(value_356)
                    _stmt_stack[-1].append(value_357)
                    with _roots.heap.scope_context:
                        try:
                            value_358 = local_t2p_l23_70c7383ef8_5.get()
                            value_359 = _Cell(value_358)
                            value_360 = _Vector([value_359], 1)
                            local_t2p_l49_dfa465f779_360 = _roots.bind(_Cell(value_360))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_362 = _roots.keep(local_t2p_l49_dfa465f779_360)
                        value_363 = value_362
                    value_364 = _Cell(value_363)
                    _stmt_stack[-1].append(value_364)
                    value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_353, value_355, value_357, value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = value_365
            except (_Return, _Thrown) as _stmt_error:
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
                value_367 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_369 = _Cell("Object")
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(True)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_369, value_370)
                                            _stmt_stack[-1].append(value_371)
                                            local_t2p_l50_a93244f920_371 = value_371
                                            _roots.scopes[-1].append(local_t2p_l50_a93244f920_371)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_373 = local_t2p_l50_a93244f920_371
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = "keys"
                                            value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_374, value_377)
                                            _stmt_stack[-1].append(value_378)
                                            local_t2p_l51_495981ac44_378 = value_378
                                            _roots.scopes[-1].append(local_t2p_l51_495981ac44_378)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_380 = local_t2p_l50_a93244f920_371
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = local_t2p_l51_495981ac44_378
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_381, value_383)
                                            _stmt_stack[-1].append(value_384)
                                            local_t2p_l52_4223434bf1_384 = value_384
                                            _roots.scopes[-1].append(local_t2p_l52_4223434bf1_384)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_386 = local_t2p_l52_4223434bf1_384
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = local_t2p_l50_a93244f920_371
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = local_t2p_l51_495981ac44_378
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        def value_392():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_393 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_393)
                                                            local_t2p_l53_5fc9cb59f5_393 = value_393
                                                            _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_393)
                                                        with _roots.heap.statement_context:
                                                            value_395 = local_t2p_l53_5fc9cb59f5_393
                                                            value_396 = _Cell(value_395)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = local_t2p_l25_e68f9c066f_10.get()
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = _Cell(value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398)
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_396, value_400)
                                                        with _roots.heap.statement_context:
                                                            value_402 = local_t2p_l53_5fc9cb59f5_393
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = local_t2p_l26_3953cfda15_14.get()
                                                            _stmt_stack[-1].append(value_404)
                                                            value_405 = _Cell(value_404)
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _Cell(value_406)
                                                            _stmt_stack[-1].append(value_407)
                                                            value_408 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_403, value_407)
                                                        value_409 = local_t2p_l53_5fc9cb59f5_393
                                                        value_410 = value_409
                                                    value_411 = _Cell(value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = _roots.keep(_Vector([value_411], 1))
                                                    local_t2p_l54_0591951947_412 = _roots.bind(_Cell(value_412))
                                                value_414 = _roots.keep(local_t2p_l54_0591951947_412)
                                                value_415 = value_414
                                            return value_415
                                        value_416 = _roots.keep(value_392())
                                        value_417 = _Cell(value_416)
                                        _stmt_stack[-1].append(value_417)
                                        value_418 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_387, value_389, value_391, value_417)
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = value_418
                                    local_t2p_l55_88de113ff7_419 = value_419
                                    _roots.scopes[-1].append(local_t2p_l55_88de113ff7_419)
                                _stmt_stack.append([])
                                try:
                                    value_421 = local_t2p_l55_88de113ff7_419
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = "every"
                                    value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_423,))
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_422, value_425)
                                    _stmt_stack[-1].append(value_426)
                                    local_t2p_l56_3eec12e389_426 = value_426
                                    _roots.scopes[-1].append(local_t2p_l56_3eec12e389_426)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_428 = local_t2p_l55_88de113ff7_419
                                    value_429 = _Cell(value_428)
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = local_t2p_l56_3eec12e389_426
                                    value_431 = _Cell(value_430)
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_429, value_431)
                                    _stmt_stack[-1].append(value_432)
                                    local_t2p_l57_b6d032597d_432 = value_432
                                    _roots.scopes[-1].append(local_t2p_l57_b6d032597d_432)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_434 = local_t2p_l57_b6d032597d_432
                                value_435 = _Cell(value_434)
                                _stmt_stack[-1].append(value_435)
                                value_436 = local_t2p_l55_88de113ff7_419
                                value_437 = _Cell(value_436)
                                _stmt_stack[-1].append(value_437)
                                value_438 = local_t2p_l56_3eec12e389_426
                                value_439 = _Cell(value_438)
                                _stmt_stack[-1].append(value_439)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_440 = _Cell("")
                                        _stmt_stack[-1].append(value_440)
                                        value_441 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_441)
                                        value_442 = _Cell("")
                                        _stmt_stack[-1].append(value_442)
                                        value_443 = _Cell(False)
                                        _stmt_stack[-1].append(value_443)
                                        value_444 = _Cell(True)
                                        _stmt_stack[-1].append(value_444)
                                        value_445 = local_t2p_l24_80c640f929_6.get()
                                        _stmt_stack[-1].append(value_445)
                                        value_446 = _Cell(value_445)
                                        _stmt_stack[-1].append(value_446)
                                        value_447 = local_t2p_l25_e68f9c066f_10.get()
                                        _stmt_stack[-1].append(value_447)
                                        value_448 = _Cell(value_447)
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = local_t2p_l26_3953cfda15_14.get()
                                        _stmt_stack[-1].append(value_449)
                                        value_450 = _Cell(value_449)
                                        _stmt_stack[-1].append(value_450)
                                        value_451 = local_t2p_l27_bbe1d21ecf_18
                                        value_452 = _Cell(value_451)
                                        _stmt_stack[-1].append(value_452)
                                        def value_453(capture0, capture1, capture2, capture3):
                                            def invoke(argument4, argument5, argument6, argument7):
                                                return fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                            def clone():
                                                value_454 = capture0.get()
                                                value_455 = _storage._copy_e18b50ad06c684(value_454, True)
                                                value_456 = _Cell(value_455)
                                                value_457 = capture1.get()
                                                value_458 = _Cell(value_457)
                                                value_459 = capture2.get()
                                                value_460 = _Cell(value_459)
                                                value_461 = capture3.get()
                                                value_462 = _Cell(value_461)
                                                return value_453(value_456, value_458, value_460, value_462)
                                            return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d), (state, capture0, capture1, capture2, capture3,))
                                        value_463 = _roots.keep(value_453(value_446, value_448, value_450, value_452))
                                        value_464 = _Cell(value_463)
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_440, value_441, value_442, value_443, value_444, value_464)
                                        _stmt_stack[-1].append(value_465)
                                        value_466 = _Cell(value_465)
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = _roots.keep(_Vector([value_466], 1))
                                        local_t2p_l58_6c79e4146d_467 = _roots.bind(_Cell(value_467))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_469 = _roots.keep(local_t2p_l58_6c79e4146d_467)
                                    value_470 = value_469
                                value_471 = _Cell(value_470)
                                _stmt_stack[-1].append(value_471)
                                value_472 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_435, value_437, value_439, value_471)
                                _stmt_stack[-1].append(value_472)
                                value_473 = value_472
                            raise _Return(value_473)
                    except _Thrown as value_368:
                        raise
                except BaseException as value_368:
                    value_367 = value_368
                if not isinstance(value_367, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_367):
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_474 = local_t2p_l24_80c640f929_6.get()
                                        local_t2p_l59_1390630493_474 = value_474
                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_474)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_476 = local_t2p_l59_1390630493_474
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = "delete"
                                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                                        _stmt_stack[-1].append(value_479)
                                        value_480 = _Cell(value_479)
                                        _stmt_stack[-1].append(value_480)
                                        value_481 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_477, value_480)
                                        _stmt_stack[-1].append(value_481)
                                        local_t2p_l60_9f8a8b22eb_481 = value_481
                                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_481)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_483 = local_t2p_l59_1390630493_474
                                        value_484 = _Cell(value_483)
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = local_t2p_l60_9f8a8b22eb_481
                                        value_486 = _Cell(value_485)
                                        _stmt_stack[-1].append(value_486)
                                        value_487 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_484, value_486)
                                        _stmt_stack[-1].append(value_487)
                                        local_t2p_l61_2f58a2b6a6_487 = value_487
                                        _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_487)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_489 = local_t2p_l61_2f58a2b6a6_487
                                    value_490 = _Cell(value_489)
                                    _stmt_stack[-1].append(value_490)
                                    value_491 = local_t2p_l59_1390630493_474
                                    value_492 = _Cell(value_491)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = local_t2p_l60_9f8a8b22eb_481
                                    value_494 = _Cell(value_493)
                                    _stmt_stack[-1].append(value_494)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_495 = local_t2p_l23_70c7383ef8_5.get()
                                            value_496 = _Cell(value_495)
                                            value_497 = _Vector([value_496], 1)
                                            local_t2p_l62_b3013a9588_497 = _roots.bind(_Cell(value_497))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_499 = _roots.keep(local_t2p_l62_b3013a9588_497)
                                        value_500 = value_499
                                    value_501 = _Cell(value_500)
                                    _stmt_stack[-1].append(value_501)
                                    value_502 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_490, value_492, value_494, value_501)
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = value_502
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_368:
                        value_367 = value_368
                if value_367 is not None:
                    raise value_367
            _stmt_stack.append([])
            try:
                value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_504)
                raise _Return(value_504)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990 = False
def fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5):
    "Generated function: fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990"
    global _linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990, unit_232313f05355, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990 = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("vendor_loader_src_config_diff_ts:301")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isSchemastery")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = local_t2p_l68_7c1e8a52bd_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l69_b7c6e616fa_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l69_b7c6e616fa_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("isSchemastery")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                if value_31:
                    value_33 = _Cell("vendor_loader_src_config_diff_ts:696")
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell("equal")
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(4.0)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell("")
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(True)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(True)
                    _stmt_stack[-1].append(value_38)
                    def value_39():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_39()
                        return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0), (state, ))
                    value_40 = _roots.keep(value_39())
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_33, value_34, value_35, value_36, value_37, value_38, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l66_5e235f308e_3.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l67_c324e1f797_4.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l68_7c1e8a52bd_5.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("Set")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            with _roots.heap.scope_context:
                                try:
                                    value_56 = _Vector([], 0)
                                    local_t2p_l70_df915044d4_56 = _roots.bind(_Cell(value_56))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_58 = _roots.keep(local_t2p_l70_df915044d4_56)
                                value_59 = value_58
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_55, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_47, value_49, value_51, value_62], 4))
                            local_t2p_l71_410ee583b3_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l71_410ee583b3_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = _Cell("equal")
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(True)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_67, value_68, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_32 = value_70
                else:
                    value_71 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = _Cell("deepEqual")
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell("deepEqual")
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_72, value_73, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_77)
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    with _roots.heap.scope_context:
                        try:
                            value_79 = local_t2p_l66_5e235f308e_3.get()
                            value_80 = _Cell(value_79)
                            value_81 = local_t2p_l67_c324e1f797_4.get()
                            value_82 = _Cell(value_81)
                            value_83 = True
                            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                            value_85 = _Cell(value_84)
                            value_86 = _Vector([value_80, value_82, value_85], 3)
                            local_t2p_l72_8a8b358134_86 = _roots.bind(_Cell(value_86))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l72_8a8b358134_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = _Cell("deepEqual")
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(True)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_76, value_78, value_90, value_91, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_32 = value_93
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

def fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f, unit_5eff9a3dc39c, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l73_0c46b7f83c_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l73_0c46b7f83c_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_a1018917fb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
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
                value_4 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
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
                value_7 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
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

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("equalExceptVolatile")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("equalExceptVolatile_1962")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264(state)
                    def clone():
                        return value_5()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l74_dfd2936577_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l74_dfd2936577_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("deepEqual")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isJsExpr")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b(state)
                    def clone():
                        return value_10()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l75_8904cfc5f1_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l75_8904cfc5f1_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c7765a4db3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_e40944d74b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_fdee8fda0b = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l77_93acd82ba8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l79_e582939d8a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l79_e582939d8a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_diff_ts_isRecor_c6bf24752f(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0 = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0 = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l81_ac80d6242e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l83_8862fa430a_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_vendor_loader_src_config_diff_ts_equal_6_1d1ca294dc(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7 = False
def fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6, local_t2p_l91_73f9084c56_7):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7 = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3, local_t2p_l88_53a4f681e3_4, local_t2p_l89_8ab40717a2_5, local_t2p_l90_7eadb0def4_6, local_t2p_l91_73f9084c56_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("vendor_loader_src_config_diff_ts:696")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("equal")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(4.0)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_1a4a351ee0), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_9, value_10, value_11, value_12, value_13, value_14, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l85_d19e62c43f_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l91_73f9084c56_7.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l91_73f9084c56_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_38 = _Cell("Object")
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(True)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                local_t2p_l92_887e886a3b_40 = value_40
                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_40)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l92_887e886a3b_40
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = "hasOwn"
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
                                _stmt_stack[-1].append(value_47)
                                local_t2p_l93_bae8f70828_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_47)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l92_887e886a3b_40
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l93_bae8f70828_47
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l94_457d2acd90_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = local_t2p_l94_457d2acd90_53
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l92_887e886a3b_40
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l93_bae8f70828_47
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l87_b8501ed3b0_3.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l91_73f9084c56_7.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _roots.keep(_Vector([value_64, value_66], 2))
                                    local_t2p_l95_83189293b8_67 = _roots.bind(_Cell(value_67))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_69 = _roots.keep(local_t2p_l95_83189293b8_67)
                                value_70 = value_69
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = value_72
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                        if value_75:
                            value_77 = local_t2p_l87_b8501ed3b0_3.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l91_73f9084c56_7.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_80, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_76 = value_83
                        else:
                            value_84 = _Cell("undefined")
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(True)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_84, value_85)
                            _stmt_stack[-1].append(value_86)
                            value_76 = value_86
                        value_87 = _Cell(value_76)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l84_b80febd6a6_0.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _roots.keep(_Vector([value_29, value_37, value_87, value_89], 4))
                        local_t2p_l96_15cb31a92e_90 = _roots.bind(_Cell(value_90))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l96_15cb31a92e_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("equal")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_19, value_21, value_94, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                _roots.operands[0].append(value_97)
                return value_97
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, local_t2p_l99_92f082e013_2, local_t2p_l100_b145b592de_3, local_t2p_l101_11840e347f_4, local_t2p_l102_cfdbf1cea5_5, local_t2p_l103_c6600a5705_6, local_t2p_l104_7e36effbcb_7):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_7aef18d70d = True
    with state._heap.frame(state, (local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, local_t2p_l99_92f082e013_2, local_t2p_l100_b145b592de_3, local_t2p_l101_11840e347f_4, local_t2p_l102_cfdbf1cea5_5, local_t2p_l103_c6600a5705_6, local_t2p_l104_7e36effbcb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l97_710aa6b62f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l98_fb80d8a83a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l99_92f082e013_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l100_b145b592de_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l104_7e36effbcb_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l101_11840e347f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l102_cfdbf1cea5_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l104_7e36effbcb_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_vendor_loader_src_config_diff_ts_t2p_fn__586df20ce7(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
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

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618 = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_2218bdd618 = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l106_ce297db04e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_loader_src_config_diff_ts_isSchem_92580d09d1(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81 = False
def fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81 = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l110_ea352cdc7a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l112_d2555c70f0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l112_d2555c70f0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l112_d2555c70f0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l112_d2555c70f0_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_vendor_loader_src_config_diff_ts_equalEx_83d8595990(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

def fn_vendor_loader_src_config_diff_ts_t2p_mod_7792f26b17(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_7792f26b17"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264 = False
def fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264, unit_8bbb157562b1
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_exp_41d0130264 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_diff_ts:1962")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("equalExceptVolatile")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_cal_487f32de81), (state, ))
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

_linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d = False
def fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d"
    global _linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_2b6e64658f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_75c1d40d14), (state, ))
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
                value_10 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_7042250315), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3, invoke, clone, state._function_code(fn_vendor_loader_src_config_diff_ts_t2p_mod_055d6fd6d3), (state, ))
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
                value_19 = state.global_vendor_loader_src_config_diff_ts_t2p_mod_9a546c0f71.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/loader/src/config/diff.ts")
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

_linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7 = False
def fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7(state):
    "Generated function: fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7"
    global _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_diff_ts_t2p_mod_c1f27c58a7 = True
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

def fn_vendor_loader_src_config_diff_ts__initia_088f8939b1(state) -> None:
    "Generated function: fn_vendor_loader_src_config_diff_ts__initia_088f8939b1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_loader_src_config_diff_ts__initia_77340d6d5d(state)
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
