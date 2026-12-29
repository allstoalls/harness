# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4 = False
def fn_boot_4_ready_mjs_t2p_top_0____718fb758d4(state) -> None:
    "Generated function: fn_boot_4_ready_mjs_t2p_top_0____718fb758d4"
    global _linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_4_ready_mjs_t2p_top_0____718fb758d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1 = _Cell("globalThis")
                                _stmt_stack[-1].append(value_1)
                                value_2 = _Cell(True)
                                _stmt_stack[-1].append(value_2)
                                value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1, value_2)
                                _stmt_stack[-1].append(value_3)
                                local_t2p_l1_135d58562b_3 = value_3
                                _roots.scopes[-1].append(local_t2p_l1_135d58562b_3)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_5 = "__DSH_BOOT_READY__"
                                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                                local_t2p_l2_2f5406a576_6 = value_6
                                _roots.scopes[-1].append(local_t2p_l2_2f5406a576_6)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_8 = local_t2p_l1_135d58562b_3
                                    value_9 = _Cell(value_8)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = local_t2p_l2_2f5406a576_6
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_9, value_11)
                                    _stmt_stack[-1].append(value_12)
                                    local_t2p_l3_4724bf89c3_12 = value_12
                                    _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_12)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_14 = local_t2p_l3_4724bf89c3_12
                                value_15 = value_14.tag
                                value_16 = value_15 == 0
                                value_17 = value_16
                                if not value_16:
                                    value_18 = local_t2p_l3_4724bf89c3_12
                                    value_19 = value_18.tag
                                    value_20 = value_19 == 1
                                    value_17 = value_20
                                if value_17:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_22():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_23 = _Cell("Promise")
                                                        _stmt_stack[-1].append(value_23)
                                                        value_24 = _Cell(True)
                                                        _stmt_stack[-1].append(value_24)
                                                        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_23, value_24)
                                                        _stmt_stack[-1].append(value_25)
                                                        local_t2p_l4_683efe3e44_25 = value_25
                                                        _roots.scopes[-1].append(local_t2p_l4_683efe3e44_25)
                                                    with _roots.heap.statement_context:
                                                        value_27 = local_t2p_l4_683efe3e44_25
                                                        value_28 = _Cell(value_27)
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = "withResolvers"
                                                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                                        _stmt_stack[-1].append(value_30)
                                                        value_31 = _Cell(value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                                                        _stmt_stack[-1].append(value_32)
                                                        local_t2p_l5_b0cb50bf84_32 = value_32
                                                        _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_32)
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l4_683efe3e44_25
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l5_b0cb50bf84_32
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l6_67104717c4_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l6_67104717c4_38)
                                                    value_40 = local_t2p_l6_67104717c4_38
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l4_683efe3e44_25
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l5_b0cb50bf84_32
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_46 = _Vector([], 0)
                                                            local_t2p_l7_cf2c831fd4_46 = _roots.bind(_Cell(value_46))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_48 = _roots.keep(local_t2p_l7_cf2c831fd4_46)
                                                        value_49 = value_48
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = value_51
                                                return value_52
                                            value_53 = _roots.keep(value_22())
                                            local_t2p_l8_73d7c64049_53 = value_53
                                            _roots.scopes[-1].append(local_t2p_l8_73d7c64049_53)
                                        _stmt_stack.append([])
                                        try:
                                            value_55 = local_t2p_l1_135d58562b_3
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = local_t2p_l2_2f5406a576_6
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l8_73d7c64049_53
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(True)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_56, value_58, value_60, value_61)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_63 = local_t2p_l8_73d7c64049_53
                                        value_64 = value_63
                                    value_21 = value_64
                                else:
                                    value_65 = local_t2p_l3_4724bf89c3_12
                                    value_21 = value_65
                                value_66 = _roots.keep(value_21)
                            value_67 = _roots.keep(value_66)
                        local_t2p_l9_48b1474cb7_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_67)
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l9_48b1474cb7_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "resolve"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l10_bfb1783f2d_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l9_48b1474cb7_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l10_bfb1783f2d_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l11_3de17e38ad_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l11_3de17e38ad_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l9_48b1474cb7_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l10_bfb1783f2d_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = _Vector([], 0)
                            local_t2p_l12_ce5cecb714_88 = _roots.bind(_Cell(value_88))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_90 = _roots.keep(local_t2p_l12_ce5cecb714_88)
                        value_91 = value_90
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
            return None
        except _Return as returned:
            return returned.value

def fn_boot_4_ready_mjs_t2p_module_body____baa83c5082(state) -> None:
    "Generated function: fn_boot_4_ready_mjs_t2p_module_body____baa83c5082"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_boot_4_ready_mjs_t2p_top_0____718fb758d4(state)
                local_t2p_l13_7c5e0b83ce_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l14_1e0578a88a_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l14_1e0578a88a_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d = False
def fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d(state) -> None:
    "Generated function: fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d"
    global _linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_4_ready_mjs_t2p_module_evaluate____e27147f33d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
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
                value_4 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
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
                value_7 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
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

def fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l15_c11a0aeb31_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l15_c11a0aeb31_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l16_0ee134e0ea_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l16_0ee134e0ea_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_4_ready_mjs_t2p_module_reference_bo_8d77dba533(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_reference_bo_8d77dba533"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74 = False
def fn_boot_4_ready_mjs__initialization_____f831ad5f74(state) -> None:
    "Generated function: fn_boot_4_ready_mjs__initialization_____f831ad5f74"
    global _linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_4_ready_mjs__initialization_____f831ad5f74 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471(state)
                    def clone():
                        return value_3()
                    return _Function(fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_dependencies_e7e7594471), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_boot_4_ready_mjs_t2p_module_body____baa83c5082(state)
                    def clone():
                        return value_6()
                    return _Function(fn_boot_4_ready_mjs_t2p_module_body____baa83c5082, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_body____baa83c5082), (state, ))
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
                value_10 = state.global_boot_4_ready_mjs_t2p_module_record____d43407b8c1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41(state)
                    def clone():
                        return value_12()
                    return _Function(fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_exports____8b23b68c41), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2(state)
                    def clone():
                        return value_15()
                    return _Function(fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2, invoke, clone, state._function_code(fn_boot_4_ready_mjs_t2p_module_imports____3ad037ebd2), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb = False
def fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb(state):
    "Generated function: fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb"
    global _linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb, unit_fa6768f26563
    if not _linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_4_ready_mjs_t2p_module_record___ini_f8018deffb = True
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

def fn_boot_4_ready_mjs__initialization_cell____a1672a5765(state) -> None:
    "Generated function: fn_boot_4_ready_mjs__initialization_cell____a1672a5765"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_boot_4_ready_mjs__initialization_____f831ad5f74(state)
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
