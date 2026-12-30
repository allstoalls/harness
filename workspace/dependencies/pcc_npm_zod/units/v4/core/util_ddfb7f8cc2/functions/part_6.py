# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l4_683efe3e44_3.get()
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5029be4469(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5029be4469"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469 = True
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70_df915044d4_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "bigint"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_20 = local_t2p_l70_df915044d4_4.get()
                                local_t2p_l71_410ee583b3_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_20)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l71_410ee583b3_20
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = "toString"
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l72_8a8b358134_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_27)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_29 = local_t2p_l71_410ee583b3_20
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l72_8a8b358134_27
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l73_0c46b7f83c_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = local_t2p_l73_0c46b7f83c_33
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l71_410ee583b3_20
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l72_8a8b358134_27
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = _Vector([], 0)
                                    local_t2p_l74_dfd2936577_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l74_dfd2936577_41)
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
            try:
                value_48 = local_t2p_l70_df915044d4_4.get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b = False
def fn____npm_cache_packages_e149b34141797f1bdf_822262b72b(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, local_t2p_l107_4e12ac27c8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_822262b72b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, local_t2p_l107_4e12ac27c8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("ratio")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l108_d9cd7b3475_8 = value_8
                _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("roundedRatio")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l109_9cb708f1bd_12 = value_12
                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("tolerance")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l110_ea352cdc7a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l108_d9cd7b3475_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l106_ce297db04e_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l107_4e12ac27c8_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l109_9cb708f1bd_12
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Math")
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l111_90fcc95819_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = local_t2p_l111_90fcc95819_31
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "round"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l112_d2555c70f0_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l111_90fcc95819_31
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l112_d2555c70f0_38
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l113_2af19f2002_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l113_2af19f2002_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l111_90fcc95819_31
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = local_t2p_l112_d2555c70f0_38
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l108_d9cd7b3475_8
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_55], 1))
                            local_t2p_l114_c1b047f1d0_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l114_c1b047f1d0_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l110_ea352cdc7a_16
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = 4.0
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("Number")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("EPSILON")
                _stmt_stack[-1].append(value_74)
                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_69, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_79 = _Cell("Math")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(True)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l115_7d3eede67d_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = local_t2p_l115_7d3eede67d_81
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = "max"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_84, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l116_1b5eaeac14_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_88)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_90 = local_t2p_l115_7d3eede67d_81
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l116_1b5eaeac14_88
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_91, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l117_eddef7ff3e_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = local_t2p_l117_eddef7ff3e_94
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l115_7d3eede67d_81
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l116_1b5eaeac14_88
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_102 = _Cell("Math")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(True)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_102, value_103)
                                    _stmt_stack[-1].append(value_104)
                                    local_t2p_l118_0f6ac37989_104 = value_104
                                    _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_104)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_106 = local_t2p_l118_0f6ac37989_104
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = "abs"
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_107, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l119_ee62bc8e3f_111 = value_111
                                    _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_111)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_113 = local_t2p_l118_0f6ac37989_104
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l119_ee62bc8e3f_111
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_114, value_116)
                                    _stmt_stack[-1].append(value_117)
                                    local_t2p_l120_83e9545801_117 = value_117
                                    _roots.scopes[-1].append(local_t2p_l120_83e9545801_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_119 = local_t2p_l120_83e9545801_117
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l118_0f6ac37989_104
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l119_ee62bc8e3f_111
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_125 = local_t2p_l108_d9cd7b3475_8
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _roots.keep(_Vector([value_128], 1))
                                        local_t2p_l121_e79894b9e9_129 = _roots.bind(_Cell(value_129))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_131 = _roots.keep(local_t2p_l121_e79894b9e9_129)
                                    value_132 = value_131
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_120, value_122, value_124, value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = value_134
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = 1.0
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_137,))
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _roots.keep(_Vector([value_136, value_139], 2))
                            local_t2p_l122_6062ad4e09_140 = _roots.bind(_Cell(value_140))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_142 = _roots.keep(local_t2p_l122_6062ad4e09_140)
                        value_143 = value_142
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_97, value_99, value_101, value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = value_145
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_78, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_151 = _Cell("Math")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(True)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l123_b768544202_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l123_b768544202_153)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = local_t2p_l123_b768544202_153
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = "abs"
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_156, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l124_90f030d837_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l124_90f030d837_160)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_162 = local_t2p_l123_b768544202_153
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l124_90f030d837_160
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_163, value_165)
                        _stmt_stack[-1].append(value_166)
                        local_t2p_l125_dfc203f750_166 = value_166
                        _roots.scopes[-1].append(local_t2p_l125_dfc203f750_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_168 = local_t2p_l125_dfc203f750_166
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l123_b768544202_153
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l124_90f030d837_160
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_174 = local_t2p_l108_d9cd7b3475_8
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l109_9cb708f1bd_12
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_177, value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _roots.keep(_Vector([value_183], 1))
                            local_t2p_l126_a538c967b7_184 = _roots.bind(_Cell(value_184))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_186 = _roots.keep(local_t2p_l126_a538c967b7_184)
                        value_187 = value_186
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_169, value_171, value_173, value_188)
                    _stmt_stack[-1].append(value_189)
                    value_190 = value_189
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l110_ea352cdc7a_16
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("Lt")
                _stmt_stack[-1].append(value_196)
                value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_191, value_195, value_196)
                value_198 = value_197
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_198,))
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                if value_201:
                    try:
                        value_202 = 0.0
                        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_202,))
                        _roots.operands[0].append(value_203)
                        return value_203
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
                value_204 = local_t2p_l108_d9cd7b3475_8
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = local_t2p_l109_9cb708f1bd_12
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_207, value_211)
                _stmt_stack[-1].append(value_212)
                _roots.operands[0].append(value_212)
                return value_212
            except (_Return, _Thrown) as _stmt_error:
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
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_213)
                return value_213
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b = False
def fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b = True
    with state._heap.frame(state, (local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("keyCount")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l399_3667e9a70a_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l399_3667e9a70a_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = 0.0
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = _Cell("key")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l400_502dc902b0_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l400_502dc902b0_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l398_6356d2a8f4_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l401_708029a851_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l401_708029a851_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l401_708029a851_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_24)
                                value_26 = value_25
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_26:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_27 = _Cell("key")
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(False)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                                        _stmt_stack[-1].append(value_29)
                                        local_t2p_l402_f15f260e94_29 = _roots.bind(_Cell(value_29))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_31 = local_t2p_l402_f15f260e94_29.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l401_708029a851_21
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_36)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_38():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_39 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell(True)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = _Cell(value_41)
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell("prototype")
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _Cell("hasOwnProperty")
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    local_t2p_l403_6b35d8057f_47 = value_47
                                                    _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_47)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_49 = local_t2p_l403_6b35d8057f_47
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = "call"
                                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _Cell(value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    local_t2p_l404_5f22ac6c13_54 = value_54
                                                    _roots.scopes[-1].append(local_t2p_l404_5f22ac6c13_54)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_56 = local_t2p_l403_6b35d8057f_47
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l404_5f22ac6c13_54
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    local_t2p_l405_1e5446f27f_60 = value_60
                                                    _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_60)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_62 = local_t2p_l405_1e5446f27f_60
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = local_t2p_l403_6b35d8057f_47
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = local_t2p_l404_5f22ac6c13_54
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l398_6356d2a8f4_3.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = local_t2p_l402_f15f260e94_29.get()
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _roots.keep(_Vector([value_69, value_73], 2))
                                                        local_t2p_l406_d8306e591d_74 = _roots.bind(_Cell(value_74))
                                                    value_76 = _roots.keep(local_t2p_l406_d8306e591d_74)
                                                    value_77 = value_76
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = value_79
                                            return value_80
                                        value_81 = _roots.keep(value_38())
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                        if value_83:
                                            def value_84():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_85 = local_t2p_l399_3667e9a70a_7.get()
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = _Cell("keyCount")
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_86, value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = _Cell(value_88)
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            local_t2p_l407_abe4c55afc_90 = value_90
                                                            _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_90)
                                                        with _roots.heap.statement_context:
                                                            value_92 = local_t2p_l407_abe4c55afc_90
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_93, value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            local_t2p_l408_0278637f05_95 = value_95
                                                            _roots.scopes[-1].append(local_t2p_l408_0278637f05_95)
                                                        with _roots.heap.statement_context:
                                                            value_97 = local_t2p_l399_3667e9a70a_7.get()
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = local_t2p_l408_0278637f05_95
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_98, value_100)
                                                        value_102 = local_t2p_l407_abe4c55afc_90
                                                        value_103 = value_102
                                            value_84()
                                        else:
                                            pass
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
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l399_3667e9a70a_7.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                _stmt_stack[-1].append(value_106)
                _roots.operands[0].append(value_106)
                return value_106
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_107)
                return value_107
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f = True
    with state._heap.frame(state, (local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("raw")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l496_5b2a6fdfe1_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("keys")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l497_ae6655a79d_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l496_5b2a6fdfe1_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("sourceShape")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_22()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_16, value_17, value_18, value_19, value_20, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l494_ab787e6efb_3.get()
                        value_30 = _Cell(value_29)
                        value_31 = _Vector([value_30], 1)
                        local_t2p_l498_469f77a78e_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l498_469f77a78e_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("sourceShape")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_26, value_28, value_35, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l497_ae6655a79d_12.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l499_e1383f4d52_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l499_e1383f4d52_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_51 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(True)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_51, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l500_93817ce5d7_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l500_93817ce5d7_53)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_55 = local_t2p_l500_93817ce5d7_53
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = "ownKeys"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l501_1fb8749e80_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l501_1fb8749e80_60)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_62 = local_t2p_l500_93817ce5d7_53
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l501_1fb8749e80_60
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l502_99e128b1e4_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l502_99e128b1e4_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l502_99e128b1e4_66
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l500_93817ce5d7_53
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l501_1fb8749e80_60
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            with _roots.heap.scope_context:
                                try:
                                    value_74 = local_t2p_l495_67f356c5ec_4.get()
                                    value_75 = _Cell(value_74)
                                    value_76 = _Vector([value_75], 1)
                                    local_t2p_l503_ed16e6bea3_76 = _roots.bind(_Cell(value_76))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = _roots.keep(local_t2p_l503_ed16e6bea3_76)
                                value_79 = value_78
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l504_6040cb87d3_84 = _roots.bind(_Cell(value_84))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_86 = local_t2p_l504_6040cb87d3_84.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(0.0)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_87, value_88)
                        local_t2p_l505_c54c4e8bce_89 = value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_93 = local_t2p_l505_c54c4e8bce_89
                                            value_94 = value_93 >= 0.0
                                            value_95 = value_94
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_95:
                                            break
                                        try:
                                            def value_96():
                                                nonlocal local_t2p_l505_c54c4e8bce_89
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_97 = local_t2p_l504_6040cb87d3_84.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l505_c54c4e8bce_89
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_98, value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        local_t2p_l506_edb8dfdf9f_101 = value_101
                                                        _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_101)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_103 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_104)
                                                                        value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_103, value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        local_t2p_l507_974132fc1e_105 = value_105
                                                                        _roots.scopes[-1].append(local_t2p_l507_974132fc1e_105)
                                                                    with _roots.heap.statement_context:
                                                                        value_107 = local_t2p_l507_974132fc1e_105
                                                                        value_108 = _Cell(value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = "getOwnPropertyDescriptor"
                                                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                                                        _stmt_stack[-1].append(value_110)
                                                                        value_111 = _Cell(value_110)
                                                                        _stmt_stack[-1].append(value_111)
                                                                        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_108, value_111)
                                                                        _stmt_stack[-1].append(value_112)
                                                                        local_t2p_l508_c00033ee7a_112 = value_112
                                                                        _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_112)
                                                                    with _roots.heap.statement_context:
                                                                        value_114 = local_t2p_l507_974132fc1e_105
                                                                        value_115 = _Cell(value_114)
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = local_t2p_l508_c00033ee7a_112
                                                                        value_117 = _Cell(value_116)
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_115, value_117)
                                                                        _stmt_stack[-1].append(value_118)
                                                                        local_t2p_l509_30ff9f5cf5_118 = value_118
                                                                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_118)
                                                                    value_120 = local_t2p_l509_30ff9f5cf5_118
                                                                    value_121 = _Cell(value_120)
                                                                    _stmt_stack[-1].append(value_121)
                                                                    value_122 = local_t2p_l507_974132fc1e_105
                                                                    value_123 = _Cell(value_122)
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = local_t2p_l508_c00033ee7a_112
                                                                    value_125 = _Cell(value_124)
                                                                    _stmt_stack[-1].append(value_125)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_126 = local_t2p_l496_5b2a6fdfe1_8.get()
                                                                            _stmt_stack[-1].append(value_126)
                                                                            value_127 = _Cell(value_126)
                                                                            _stmt_stack[-1].append(value_127)
                                                                            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                                                                            _stmt_stack[-1].append(value_128)
                                                                            value_129 = _Cell(value_128)
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = local_t2p_l506_edb8dfdf9f_101
                                                                            value_131 = _Cell(value_130)
                                                                            _stmt_stack[-1].append(value_131)
                                                                            value_132 = _roots.keep(_Vector([value_129, value_131], 2))
                                                                            local_t2p_l510_f728cb540b_132 = _roots.bind(_Cell(value_132))
                                                                        value_134 = _roots.keep(local_t2p_l510_f728cb540b_132)
                                                                        value_135 = value_134
                                                                    value_136 = _Cell(value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_121, value_123, value_125, value_136)
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = value_137
                                                                local_t2p_l511_fda375da5f_138 = value_138
                                                                _roots.scopes[-1].append(local_t2p_l511_fda375da5f_138)
                                                            value_140 = local_t2p_l511_fda375da5f_138
                                                            value_141 = value_140.tag
                                                            value_142 = value_141 == 0
                                                            value_143 = value_142
                                                            if not value_142:
                                                                value_144 = local_t2p_l511_fda375da5f_138
                                                                value_145 = value_144.tag
                                                                value_146 = value_145 == 1
                                                                value_143 = value_146
                                                            if value_143:
                                                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_148)
                                                                value_147 = value_148
                                                            else:
                                                                value_149 = local_t2p_l511_fda375da5f_138
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = _Cell("enumerable")
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_147 = value_152
                                                            value_153 = _roots.keep(value_147)
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_154)
                                                        value_156 = not (value_155)
                                                        value_157 = value_156
                                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = _Cell(value_158)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_159)
                                                        if value_160:
                                                            with _roots.heap.statement_context:
                                                                value_161 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_161)
                                                                value_162 = _Cell(True)
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_161, value_162)
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = _Cell(value_163)
                                                                _stmt_stack[-1].append(value_164)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_165 = "Unrecognized key: \""
                                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                                                        _stmt_stack[-1].append(value_166)
                                                                        value_167 = _Cell(value_166)
                                                                        _stmt_stack[-1].append(value_167)
                                                                        value_168 = _Cell("String")
                                                                        _stmt_stack[-1].append(value_168)
                                                                        value_169 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_168, value_169)
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = _Cell(value_172)
                                                                        _stmt_stack[-1].append(value_173)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_174 = local_t2p_l506_edb8dfdf9f_101
                                                                                value_175 = _Cell(value_174)
                                                                                value_176 = _Vector([value_175], 1)
                                                                                local_t2p_l512_06d1e42187_176 = _roots.bind(_Cell(value_176))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_178 = _roots.keep(local_t2p_l512_06d1e42187_176)
                                                                            value_179 = value_178
                                                                        value_180 = _Cell(value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = _Cell("String")
                                                                        _stmt_stack[-1].append(value_181)
                                                                        value_182 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_182)
                                                                        value_183 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_171, value_173, value_180, value_181, value_182)
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = _Cell(value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_184)
                                                                        _stmt_stack[-1].append(value_185)
                                                                        value_186 = _Cell(value_185)
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = "\""
                                                                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                                                                        _stmt_stack[-1].append(value_188)
                                                                        value_189 = _Cell(value_188)
                                                                        _stmt_stack[-1].append(value_189)
                                                                        value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_186, value_189)
                                                                        _stmt_stack[-1].append(value_190)
                                                                        value_191 = _Cell(value_190)
                                                                        _stmt_stack[-1].append(value_191)
                                                                        value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_167, value_191)
                                                                        _stmt_stack[-1].append(value_192)
                                                                        value_193 = _Cell(value_192)
                                                                        _stmt_stack[-1].append(value_193)
                                                                        value_194 = _roots.keep(_Vector([value_193], 1))
                                                                        local_t2p_l513_e75f8ec5d5_194 = _roots.bind(_Cell(value_194))
                                                                    value_196 = _roots.keep(local_t2p_l513_e75f8ec5d5_194)
                                                                    value_197 = value_196
                                                                value_198 = _Cell(value_197)
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_164, value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_199, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_200 = local_t2p_l495_67f356c5ec_4.get()
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = local_t2p_l506_edb8dfdf9f_101
                                                        value_203 = _Cell(value_202)
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_201, value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                                                        if value_206:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_207 = local_t2p_l497_ae6655a79d_12.get()
                                                                        _stmt_stack[-1].append(value_207)
                                                                        value_208 = _Cell(value_207)
                                                                        _stmt_stack[-1].append(value_208)
                                                                        value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                                                        _stmt_stack[-1].append(value_209)
                                                                        local_t2p_l514_a1b60fd3d9_209 = value_209
                                                                        _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_209)
                                                                    with _roots.heap.statement_context:
                                                                        value_211 = local_t2p_l514_a1b60fd3d9_209
                                                                        value_212 = _Cell(value_211)
                                                                        _stmt_stack[-1].append(value_212)
                                                                        value_213 = "push"
                                                                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                                                                        _stmt_stack[-1].append(value_214)
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_212, value_215)
                                                                        _stmt_stack[-1].append(value_216)
                                                                        local_t2p_l515_5a7553e71f_216 = value_216
                                                                        _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_216)
                                                                    with _roots.heap.statement_context:
                                                                        value_218 = local_t2p_l514_a1b60fd3d9_209
                                                                        value_219 = _Cell(value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        value_220 = local_t2p_l515_5a7553e71f_216
                                                                        value_221 = _Cell(value_220)
                                                                        _stmt_stack[-1].append(value_221)
                                                                        value_222 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_219, value_221)
                                                                        _stmt_stack[-1].append(value_222)
                                                                        local_t2p_l516_ae30b01bc5_222 = value_222
                                                                        _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_222)
                                                                    value_224 = local_t2p_l516_ae30b01bc5_222
                                                                    value_225 = _Cell(value_224)
                                                                    _stmt_stack[-1].append(value_225)
                                                                    value_226 = local_t2p_l514_a1b60fd3d9_209
                                                                    value_227 = _Cell(value_226)
                                                                    _stmt_stack[-1].append(value_227)
                                                                    value_228 = local_t2p_l515_5a7553e71f_216
                                                                    value_229 = _Cell(value_228)
                                                                    _stmt_stack[-1].append(value_229)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_230 = local_t2p_l506_edb8dfdf9f_101
                                                                            value_231 = _Cell(value_230)
                                                                            value_232 = _Vector([value_231], 1)
                                                                            local_t2p_l517_0d317d136f_232 = _roots.bind(_Cell(value_232))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_234 = _roots.keep(local_t2p_l517_0d317d136f_232)
                                                                        value_235 = value_234
                                                                    value_236 = _Cell(value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_225, value_227, value_229, value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    value_238 = value_237
                                                        else:
                                                            pass
                                            value_96()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_239():
                                                nonlocal local_t2p_l505_c54c4e8bce_89
                                                _stmt_stack.append([])
                                                try:
                                                    value_240 = local_t2p_l504_6040cb87d3_84.get()
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = _Cell(value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = local_t2p_l505_c54c4e8bce_89
                                                    value_243 = value_242 + 1.0
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_241, value_244)
                                                    local_t2p_l505_c54c4e8bce_89 = value_245
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_239()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_92:
                                if value_92.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l518_0660c091ee_245 = _roots.bind(_Cell(value_92.value))
                                        with _roots.heap.statement_context:
                                            value_247 = None
                                            try:
                                                try:
                                                    def value_249():
                                                        nonlocal local_t2p_l505_c54c4e8bce_89
                                                        with _roots.heap.statement_context:
                                                            value_250 = local_t2p_l504_6040cb87d3_84.get()
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = _Cell(value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_251)
                                                    value_249()
                                                except _Thrown as value_248:
                                                    if value_248.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l519_8cffd8b1b1_252 = _roots.bind(_Cell(value_248.value))
                                                    else:
                                                        raise
                                            except BaseException as value_248:
                                                value_247 = value_248
                                            if not isinstance(value_247, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_247):
                                                        pass
                                                except BaseException as value_248:
                                                    value_247 = value_248
                                            if value_247 is not None:
                                                raise value_247
                                        _stmt_stack.append([])
                                        try:
                                            value_254 = local_t2p_l518_0660c091ee_245.get()
                                            _stmt_stack[-1].append(value_254)
                                            raise _Thrown("_exception_e18b50ad06c684", value_254, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_92:
                            value_91 = value_92
                        if not isinstance(value_91, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_91):
                                    _stmt_stack.append([])
                                    try:
                                        value_255 = local_t2p_l504_6040cb87d3_84.get()
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = _Cell(value_255)
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_256)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_92:
                                value_91 = value_92
                        if value_91 is not None:
                            raise value_91
            _stmt_stack.append([])
            try:
                value_258 = local_t2p_l497_ae6655a79d_12.get()
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                _stmt_stack[-1].append(value_260)
                raise _Return(value_260)
            except (_Return, _Thrown) as _stmt_error:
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
                value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_261)
                raise _Return(value_261)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e(state, local_t2p_l905_9650a0a178_0, local_t2p_l906_90092b2cc7_1, local_t2p_l907_a3437a993c_2, local_t2p_l908_7db36b2428_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e = True
    with state._heap.frame(state, (local_t2p_l905_9650a0a178_0, local_t2p_l906_90092b2cc7_1, local_t2p_l907_a3437a993c_2, local_t2p_l908_7db36b2428_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("iss")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l909_909fbe256a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l909_909fbe256a_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("input")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l910_a5cac83124_11 = value_11
                _roots.scopes[-1].append(local_t2p_l910_a5cac83124_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = _Cell("inst")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l911_219720eed0_15 = value_15
                _roots.scopes[-1].append(local_t2p_l911_219720eed0_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l908_7db36b2428_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l912_0f23a44815_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l909_909fbe256a_7
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l913_fad8ad5d81_22 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_24 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l912_0f23a44815_19.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l913_fad8ad5d81_22.value = value_29
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_25:
                                if value_25.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l914_cc39e8f058_29 = _roots.bind(_Cell(value_25.value))
                                        with _roots.heap.statement_context:
                                            value_31 = None
                                            try:
                                                try:
                                                    def value_33():
                                                        with _roots.heap.statement_context:
                                                            value_34 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_36 = local_t2p_l912_0f23a44815_19.get()
                                                                        _stmt_stack[-1].append(value_36)
                                                                        value_37 = _Cell(value_36)
                                                                        _stmt_stack[-1].append(value_37)
                                                                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_37)
                                                                except _Thrown as value_35:
                                                                    if value_35.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l915_8f4ac80bf9_38 = _roots.bind(_Cell(value_35.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_35:
                                                                value_34 = value_35
                                                            if not isinstance(value_34, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_34):
                                                                        pass
                                                                except BaseException as value_35:
                                                                    value_34 = value_35
                                                            if value_34 is not None:
                                                                raise value_34
                                                    value_33()
                                                except _Thrown as value_32:
                                                    if value_32.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l916_39a91f0ae6_39 = _roots.bind(_Cell(value_32.value))
                                                    else:
                                                        raise
                                            except BaseException as value_32:
                                                value_31 = value_32
                                            if not isinstance(value_31, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_31):
                                                        pass
                                                except BaseException as value_32:
                                                    value_31 = value_32
                                            if value_31 is not None:
                                                raise value_31
                                        _stmt_stack.append([])
                                        try:
                                            value_41 = local_t2p_l914_cc39e8f058_29.get()
                                            _stmt_stack[-1].append(value_41)
                                            raise _Thrown("_exception_e18b50ad06c684", value_41, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_25:
                            value_24 = value_25
                        if not isinstance(value_24, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_24):
                                    pass
                            except BaseException as value_25:
                                value_24 = value_25
                        if value_24 is not None:
                            raise value_24
                    value_42 = local_t2p_l913_fad8ad5d81_22.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l910_a5cac83124_11
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l917_2f1829726b_47 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_49 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l912_0f23a44815_19.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l917_2f1829726b_47.value = value_54
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_50:
                                if value_50.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l918_0317907e44_54 = _roots.bind(_Cell(value_50.value))
                                        with _roots.heap.statement_context:
                                            value_56 = None
                                            try:
                                                try:
                                                    def value_58():
                                                        with _roots.heap.statement_context:
                                                            value_59 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_61 = local_t2p_l912_0f23a44815_19.get()
                                                                        _stmt_stack[-1].append(value_61)
                                                                        value_62 = _Cell(value_61)
                                                                        _stmt_stack[-1].append(value_62)
                                                                        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_62)
                                                                except _Thrown as value_60:
                                                                    if value_60.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l919_656cf0cafa_63 = _roots.bind(_Cell(value_60.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_60:
                                                                value_59 = value_60
                                                            if not isinstance(value_59, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_59):
                                                                        pass
                                                                except BaseException as value_60:
                                                                    value_59 = value_60
                                                            if value_59 is not None:
                                                                raise value_59
                                                    value_58()
                                                except _Thrown as value_57:
                                                    if value_57.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l920_69fd72e8f7_64 = _roots.bind(_Cell(value_57.value))
                                                    else:
                                                        raise
                                            except BaseException as value_57:
                                                value_56 = value_57
                                            if not isinstance(value_56, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_56):
                                                        pass
                                                except BaseException as value_57:
                                                    value_56 = value_57
                                            if value_56 is not None:
                                                raise value_56
                                        _stmt_stack.append([])
                                        try:
                                            value_66 = local_t2p_l918_0317907e44_54.get()
                                            _stmt_stack[-1].append(value_66)
                                            raise _Thrown("_exception_e18b50ad06c684", value_66, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_50:
                            value_49 = value_50
                        if not isinstance(value_49, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_49):
                                    pass
                            except BaseException as value_50:
                                value_49 = value_50
                        if value_49 is not None:
                            raise value_49
                    value_67 = local_t2p_l917_2f1829726b_47.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_69)
            with _roots.heap.statement_context:
                value_71 = local_t2p_l911_219720eed0_15
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l921_7b8cf40a5a_72 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_74 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l912_0f23a44815_19.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l921_7b8cf40a5a_72.value = value_79
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_75:
                                if value_75.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l922_ec6882db8b_79 = _roots.bind(_Cell(value_75.value))
                                        with _roots.heap.statement_context:
                                            value_81 = None
                                            try:
                                                try:
                                                    def value_83():
                                                        with _roots.heap.statement_context:
                                                            value_84 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_86 = local_t2p_l912_0f23a44815_19.get()
                                                                        _stmt_stack[-1].append(value_86)
                                                                        value_87 = _Cell(value_86)
                                                                        _stmt_stack[-1].append(value_87)
                                                                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_87)
                                                                except _Thrown as value_85:
                                                                    if value_85.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l923_8eaca52f49_88 = _roots.bind(_Cell(value_85.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_85:
                                                                value_84 = value_85
                                                            if not isinstance(value_84, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_84):
                                                                        pass
                                                                except BaseException as value_85:
                                                                    value_84 = value_85
                                                            if value_84 is not None:
                                                                raise value_84
                                                    value_83()
                                                except _Thrown as value_82:
                                                    if value_82.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l924_90476d8159_89 = _roots.bind(_Cell(value_82.value))
                                                    else:
                                                        raise
                                            except BaseException as value_82:
                                                value_81 = value_82
                                            if not isinstance(value_81, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_81):
                                                        pass
                                                except BaseException as value_82:
                                                    value_81 = value_82
                                            if value_81 is not None:
                                                raise value_81
                                        _stmt_stack.append([])
                                        try:
                                            value_91 = local_t2p_l922_ec6882db8b_79.get()
                                            _stmt_stack[-1].append(value_91)
                                            raise _Thrown("_exception_e18b50ad06c684", value_91, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_75:
                            value_74 = value_75
                        if not isinstance(value_74, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_74):
                                    pass
                            except BaseException as value_75:
                                value_74 = value_75
                        if value_74 is not None:
                            raise value_74
                    value_92 = local_t2p_l921_7b8cf40a5a_72.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_94)
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l912_0f23a44815_19.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(3.0)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_97, value_98)
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l909_909fbe256a_7
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_103)
                value_105 = value_104
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = "string"
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_107, value_110)
                value_112 = value_111
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_112,))
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                if value_115:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_116)
                                local_t2p_l925_62f5dd8f2e_116 = value_116
                                _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_116)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_118 = local_t2p_l925_62f5dd8f2e_116
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell("message")
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l909_909fbe256a_7
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_119, value_120, value_124)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_126 = local_t2p_l925_62f5dd8f2e_116
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell("code")
                                _stmt_stack[-1].append(value_128)
                                value_129 = "custom"
                                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_127, value_128, value_131)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_133 = local_t2p_l925_62f5dd8f2e_116
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("input")
                                _stmt_stack[-1].append(value_135)
                                value_136 = local_t2p_l910_a5cac83124_11
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_134, value_135, value_139)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_141 = local_t2p_l925_62f5dd8f2e_116
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell("inst")
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l911_219720eed0_15
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_142, value_143, value_147)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_149 = local_t2p_l925_62f5dd8f2e_116
                            value_150 = value_149
                        raise _Return(value_150)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_151 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l926_b296909323_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_151)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_153 = local_t2p_l926_b296909323_151
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l909_909fbe256a_7
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_154, value_158)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = local_t2p_l926_b296909323_151
                    value_161 = value_160
                raise _Return(value_161)
            except (_Return, _Thrown) as _stmt_error:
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
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_162)
                raise _Return(value_162)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405(state, local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, local_t2p_l1753_86c471d44f_2, local_t2p_l1754_c6fa8987d4_3, local_t2p_l1755_fd2098fd46_4, local_t2p_l1756_25fbec2ec3_5, local_t2p_l1757_1d9acc1885_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405 = True
    with state._heap.frame(state, (local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, local_t2p_l1753_86c471d44f_2, local_t2p_l1754_c6fa8987d4_3, local_t2p_l1755_fd2098fd46_4, local_t2p_l1756_25fbec2ec3_5, local_t2p_l1757_1d9acc1885_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1752_a379a55461_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1758_fe53652931_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1758_fe53652931_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l1758_fe53652931_10
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                    if value_14:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l1752_a379a55461_1.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l1759_d77ab98d2b_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l1759_d77ab98d2b_18)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_20 = local_t2p_l1759_d77ab98d2b_18
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = "has"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l1760_a56754c5c5_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l1760_a56754c5c5_25)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_27 = local_t2p_l1759_d77ab98d2b_18
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l1760_a56754c5c5_25
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l1761_226bbb179e_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l1761_226bbb179e_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = local_t2p_l1761_226bbb179e_31
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1759_d77ab98d2b_18
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l1760_a56754c5c5_25
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = local_t2p_l1757_1d9acc1885_6.get()
                                    value_40 = _Cell(value_39)
                                    value_41 = _Vector([value_40], 1)
                                    local_t2p_l1762_7b5c061821_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l1762_7b5c061821_41)
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                        value_50 = not (value_49)
                        value_51 = value_50
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_15 = value_52
                    else:
                        value_53 = local_t2p_l1758_fe53652931_10
                        value_15 = value_53
                    value_54 = _roots.keep(value_15)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    value_58 = local_t2p_l1756_25fbec2ec3_5.get()
                    _stmt_stack[-1].append(value_58)
                    value_57 = value_58
                else:
                    value_59 = local_t2p_l1751_5e65aafe8c_0.get()
                    _stmt_stack[-1].append(value_59)
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l1763_196a0fa073_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l1763_196a0fa073_61)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_63 = local_t2p_l1763_196a0fa073_61
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("type")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = "nonoptional"
                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_68)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_70 = local_t2p_l1763_196a0fa073_61
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("innerType")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l1756_25fbec2ec3_5.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_76 = local_t2p_l1763_196a0fa073_61
                                value_77 = value_76
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _roots.keep(_Vector([value_78], 1))
                            local_t2p_l1764_761977bbe0_79 = _roots.bind(_Cell(value_79))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l1764_761977bbe0_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_60, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_57 = value_84
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd(state, local_t2p_l1976_c970d5e38d_0, local_t2p_l1977_65456ad143_1, local_t2p_l1978_833417d2ba_2, local_t2p_l1979_35e71cff7b_3, local_t2p_l1980_83959ea4b5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd, unit_c5fed1039dd5, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd = True
    with state._heap.frame(state, (local_t2p_l1976_c970d5e38d_0, local_t2p_l1977_65456ad143_1, local_t2p_l1978_833417d2ba_2, local_t2p_l1979_35e71cff7b_3, local_t2p_l1980_83959ea4b5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1976_c970d5e38d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1980_83959ea4b5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1977_65456ad143_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1978_833417d2ba_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1979_35e71cff7b_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1980_83959ea4b5_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d = False
def fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d, unit_377699ecef4b, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20050")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("prefixIssues")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function prefixIssues(path, issues) {\n    return issues.map((iss) => {\n        var _a;\n        (_a = iss).path ?? (_a.path = []);\n        iss.path.unshift(path);\n        return iss;\n    });\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_12025114ee(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_12025114ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee, unit_62b9d80a1bba, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20779")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("sizeCaps")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function sizeCaps(defChecks) {\n    const caps = [];\n    for (const ch of defChecks ?? []) {\n        const d = ch._zod.def;\n        // a later check may rewrite the value\n        if (!/_(length|size)$|_equals$/.test(d.check))\n            break;\n        const max = d.maximum ?? d.length ?? d.size;\n        if (max >= 0)\n            caps.push([max, ch]);\n    }\n    return caps;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bba147a601(state, local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bba147a601"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601, unit_c5fed1039dd5, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601 = True
    with state._heap.frame(state, (local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2193_ac1846a32d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2192_5d1ef80db9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e61567be26(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e61567be26"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26, unit_62b9d80a1bba, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25617")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("uint8ArrayToBase64")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function uint8ArrayToBase64(bytes) {\n    let binaryString = \"\";\n    for (let i = 0; i < bytes.length; i++) {\n        binaryString += String.fromCharCode(bytes[i]);\n    }\n    return btoa(binaryString);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd = False
def fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd(state, local_t2p_l2252_a76c7c5586_0, local_t2p_l2253_3096a5c0b8_1, local_t2p_l2254_daef655804_2, local_t2p_l2255_f5ea7e0899_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd, unit_ad57b99a2732, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd = True
    with state._heap.frame(state, (local_t2p_l2252_a76c7c5586_0, local_t2p_l2253_3096a5c0b8_1, local_t2p_l2254_daef655804_2, local_t2p_l2255_f5ea7e0899_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2253_3096a5c0b8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2255_f5ea7e0899_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2252_a76c7c5586_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2255_f5ea7e0899_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2255_f5ea7e0899_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2255_f5ea7e0899_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2255_f5ea7e0899_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e(state, local_t2p_l2256_ff1c995bc5_0, local_t2p_l2257_6d9a03741a_1, local_t2p_l2258_4d645b49bd_2, local_t2p_l2259_01420724b8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e, unit_ad57b99a2732, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e = True
    with state._heap.frame(state, (local_t2p_l2256_ff1c995bc5_0, local_t2p_l2257_6d9a03741a_1, local_t2p_l2258_4d645b49bd_2, local_t2p_l2259_01420724b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2257_6d9a03741a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2259_01420724b8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2256_ff1c995bc5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2259_01420724b8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb(state, value_6, value_8, value_10, value_15)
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
