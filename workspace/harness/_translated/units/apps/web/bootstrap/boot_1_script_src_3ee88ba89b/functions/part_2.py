# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_1_script_src_mjs_t2p_call_9376____fdc018185f = False
def fn_boot_1_script_src_mjs_t2p_call_9376____fdc018185f(state, local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, local_t2p_l451_be64301109_2, local_t2p_l452_bb5b1c697e_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_9376____fdc018185f"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_9376____fdc018185f, unit_969820d42421, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_9376____fdc018185f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_9376____fdc018185f = True
    with state._heap.frame(state, (local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, local_t2p_l451_be64301109_2, local_t2p_l452_bb5b1c697e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l452_bb5b1c697e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l449_a4336b834a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l450_ac16e4845a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l451_be64301109_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l452_bb5b1c697e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l452_bb5b1c697e_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_969820d42421.fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_9477____1df7bfd819 = False
def fn_boot_1_script_src_mjs_t2p_fn_9477____1df7bfd819(state, local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, local_t2p_l456_b9221b7e47_3, local_t2p_l457_5c93c63624_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_9477____1df7bfd819"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_9477____1df7bfd819, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_9477____1df7bfd819:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_9477____1df7bfd819 = True
    with state._heap.frame(state, (local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, local_t2p_l456_b9221b7e47_3, local_t2p_l457_5c93c63624_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l457_5c93c63624_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = 0.0
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    value_19 = "none"
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = _Cell("JSON")
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l458_738c2d6f83_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = local_t2p_l458_738c2d6f83_23
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = "stringify"
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                            _stmt_stack[-1].append(value_30)
                            local_t2p_l459_f025a8fe43_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l458_738c2d6f83_23
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l459_f025a8fe43_30
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                            _stmt_stack[-1].append(value_36)
                            local_t2p_l460_9b507ad7c4_36 = value_36
                            _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = local_t2p_l460_9b507ad7c4_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l458_738c2d6f83_23
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l459_f025a8fe43_30
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = local_t2p_l457_5c93c63624_4.get()
                                value_45 = _Cell(value_44)
                                value_46 = _Vector([value_45], 1)
                                local_t2p_l461_2459c399db_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l461_2459c399db_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = value_51
                    value_18 = value_52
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
            try:
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40 = False
def fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, local_t2p_l585_ac66cdd81c_3, local_t2p_l586_d888c7611e_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40 = True
    with state._heap.frame(state, (local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2, local_t2p_l585_ac66cdd81c_3, local_t2p_l586_d888c7611e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l586_d888c7611e_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("Error")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_7, value_11)
                        value_13 = value_12
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l587_ef53ba7415_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l587_ef53ba7415_14
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                    if value_18:
                        value_20 = local_t2p_l586_d888c7611e_4.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("name")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = "Error"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_27)
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_19 = value_30
                    else:
                        value_31 = local_t2p_l587_ef53ba7415_14
                        value_19 = value_31
                    value_32 = _roots.keep(value_19)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    value_36 = local_t2p_l586_d888c7611e_4.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell("message")
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_35 = value_39
                else:
                    value_40 = _Cell("String")
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(True)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        try:
                            value_46 = local_t2p_l586_d888c7611e_4.get()
                            value_47 = _Cell(value_46)
                            value_48 = _Vector([value_47], 1)
                            local_t2p_l588_bc059e6636_48 = _roots.bind(_Cell(value_48))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_50 = _roots.keep(local_t2p_l588_bc059e6636_48)
                        value_51 = value_50
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell("String")
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(True)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_43, value_45, value_52, value_53, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_35 = value_55
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_21856____76d6b58d44 = False
def fn_boot_1_script_src_mjs_t2p_fn_21856____76d6b58d44(state, local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2, local_t2p_l734_5594816b35_3, local_t2p_l735_f2e3b34d93_4, local_t2p_l736_ceda6febf0_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_21856____76d6b58d44"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_21856____76d6b58d44, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_21856____76d6b58d44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_21856____76d6b58d44 = True
    with state._heap.frame(state, (local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2, local_t2p_l734_5594816b35_3, local_t2p_l735_f2e3b34d93_4, local_t2p_l736_ceda6febf0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("fileName")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l737_ae3796d40f_9 = value_9
                _roots.scopes[-1].append(local_t2p_l737_ae3796d40f_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l737_ae3796d40f_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l736_ceda6febf0_5.get()
                        local_t2p_l738_fd51c84d26_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l738_fd51c84d26_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l738_fd51c84d26_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "slice"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l739_4aee615c49_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l739_4aee615c49_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l738_fd51c84d26_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l739_4aee615c49_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l740_230f100a43_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l740_230f100a43_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l740_230f100a43_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l738_fd51c84d26_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l739_4aee615c49_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = 2.0
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l741_e8080ec6eb_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l741_e8080ec6eb_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        with _roots.heap.scope_context:
                            try:
                                value_46 = local_t2p_l736_ceda6febf0_5.get()
                                local_t2p_l742_10aee942ea_46 = value_46
                                _roots.scopes[-1].append(local_t2p_l742_10aee942ea_46)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l742_10aee942ea_46
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = "startsWith"
                                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l743_aba8945b7f_53 = value_53
                                _roots.scopes[-1].append(local_t2p_l743_aba8945b7f_53)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l742_10aee942ea_46
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l743_aba8945b7f_53
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                                _stmt_stack[-1].append(value_59)
                                local_t2p_l744_2ee26dfba0_59 = value_59
                                _roots.scopes[-1].append(local_t2p_l744_2ee26dfba0_59)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = local_t2p_l744_2ee26dfba0_59
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l742_10aee942ea_46
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l743_aba8945b7f_53
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            with _roots.heap.scope_context:
                                try:
                                    value_67 = "./"
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                    value_69 = _Cell(value_68)
                                    value_70 = _Vector([value_69], 1)
                                    local_t2p_l745_f8b0d923a9_70 = _roots.bind(_Cell(value_70))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_72 = _roots.keep(local_t2p_l745_f8b0d923a9_70)
                                value_73 = value_72
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = value_75
                        local_t2p_l746_59fb67cb5d_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l746_59fb67cb5d_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = local_t2p_l746_59fb67cb5d_76
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                    if value_80:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_82 = local_t2p_l731_e461b371ea_0.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l747_6887dac200_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l747_6887dac200_84)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l747_6887dac200_84
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = "test"
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_87, value_90)
                                _stmt_stack[-1].append(value_91)
                                local_t2p_l748_c69dc87999_91 = value_91
                                _roots.scopes[-1].append(local_t2p_l748_c69dc87999_91)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_93 = local_t2p_l747_6887dac200_84
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l748_c69dc87999_91
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_94, value_96)
                                _stmt_stack[-1].append(value_97)
                                local_t2p_l749_43b5bcfde9_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l749_43b5bcfde9_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_99 = local_t2p_l749_43b5bcfde9_97
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l747_6887dac200_84
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l748_c69dc87999_91
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l737_ae3796d40f_9
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _roots.keep(_Vector([value_108], 1))
                                    local_t2p_l750_a99328a5cb_109 = _roots.bind(_Cell(value_109))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_111 = _roots.keep(local_t2p_l750_a99328a5cb_109)
                                value_112 = value_111
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_100, value_102, value_104, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = value_114
                        value_81 = value_115
                    else:
                        value_116 = local_t2p_l746_59fb67cb5d_76
                        value_81 = value_116
                    value_117 = _roots.keep(value_81)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                if value_119:
                    value_121 = local_t2p_l737_ae3796d40f_9
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                    _stmt_stack[-1].append(value_123)
                    value_120 = value_123
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_124 = 0.0
                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_126)
                        value_127 = value_126
                    value_120 = value_127
                _roots.operands[0].append(value_120)
                return value_120
            except (_Return, _Thrown) as _stmt_error:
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
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_128)
                return value_128
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_c0751388e4 = False
def fn_boot_1_script_src_mjs_t2p_async_22277_22_c0751388e4(state, local_t2p_l796_5bc983b448_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22277_22_c0751388e4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_c0751388e4, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_c0751388e4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_c0751388e4 = True
    with state._heap.frame(state, (local_t2p_l796_5bc983b448_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l796_5bc983b448_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("result_22304")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l796_5bc983b448_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l796_5bc983b448_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_22277_22_7958b4eb0f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_22277_22_7958b4eb0f, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_22277_22_7958b4eb0f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55 = False
def fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55(state, local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55 = True
    with state._heap.frame(state, (local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = ""
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l818_9c61db4393_4.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_9, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = "/"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l819_ac1b72ef0e_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = ""
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_18, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_15, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_40065____67a606b320 = False
def fn_boot_1_script_src_mjs_t2p_fn_40065____67a606b320(state, local_t2p_l903_d57d2019b6_0, local_t2p_l904_e7b9d7ae21_1, local_t2p_l905_9650a0a178_2, local_t2p_l906_90092b2cc7_3, local_t2p_l907_a3437a993c_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_40065____67a606b320"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_40065____67a606b320, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_969820d42421, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_40065____67a606b320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_40065____67a606b320 = True
    with state._heap.frame(state, (local_t2p_l903_d57d2019b6_0, local_t2p_l904_e7b9d7ae21_1, local_t2p_l905_9650a0a178_2, local_t2p_l906_90092b2cc7_3, local_t2p_l907_a3437a993c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("modules")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l908_7db36b2428_8 = value_8
                _roots.scopes[-1].append(local_t2p_l908_7db36b2428_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l908_7db36b2428_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l907_a3437a993c_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("loader")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("internal")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_21 = local_t2p_l908_7db36b2428_8
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l909_909fbe256a_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l909_909fbe256a_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l909_909fbe256a_23
                    value_26 = value_25.tag
                    value_27 = value_26 == 0
                    value_28 = value_27
                    if not value_27:
                        value_29 = local_t2p_l909_909fbe256a_23
                        value_30 = value_29.tag
                        value_31 = value_30 == 1
                        value_28 = value_31
                    if value_28:
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_33)
                        value_32 = value_33
                    else:
                        value_34 = local_t2p_l909_909fbe256a_23
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("version")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_32 = value_37
                    value_38 = _roots.keep(value_32)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = "client"
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_39, value_42)
                value_44 = not (value_43)
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = _Cell("Error")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(True)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        with _roots.heap.scope_context:
                            try:
                                value_53 = "client-modules: the Loader has no client module system"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                value_55 = _Cell(value_54)
                                value_56 = _Vector([value_55], 1)
                                local_t2p_l910_a5cac83124_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l910_a5cac83124_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_52, value_60)
                        _stmt_stack[-1].append(value_61)
                        raise _Thrown("_exception_e18b50ad06c684", value_61, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l907_a3437a993c_4.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("reflect")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l911_219720eed0_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l911_219720eed0_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l911_219720eed0_65
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = "provide"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l912_0f23a44815_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l912_0f23a44815_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l911_219720eed0_65
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l912_0f23a44815_72
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_75, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l913_fad8ad5d81_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l913_fad8ad5d81_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = local_t2p_l913_fad8ad5d81_78
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l911_219720eed0_65
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l912_0f23a44815_72
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = "modules"
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l908_7db36b2428_8
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _roots.keep(_Vector([value_88, value_92], 2))
                            local_t2p_l914_cc39e8f058_93 = _roots.bind(_Cell(value_93))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l914_cc39e8f058_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_81, value_83, value_85, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_100 = local_t2p_l907_a3437a993c_4.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("reflect")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l915_8f4ac80bf9_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l915_8f4ac80bf9_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l915_8f4ac80bf9_103
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = "provide"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_106, value_109)
                        _stmt_stack[-1].append(value_110)
                        local_t2p_l916_39a91f0ae6_110 = value_110
                        _roots.scopes[-1].append(local_t2p_l916_39a91f0ae6_110)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l915_8f4ac80bf9_103
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l916_39a91f0ae6_110
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_113, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l917_2f1829726b_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l917_2f1829726b_116)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_118 = local_t2p_l917_2f1829726b_116
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = local_t2p_l915_8f4ac80bf9_103
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = local_t2p_l916_39a91f0ae6_110
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_124 = "config"
                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_127)
                                    local_t2p_l918_0317907e44_127 = value_127
                                    _roots.scopes[-1].append(local_t2p_l918_0317907e44_127)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_129 = local_t2p_l918_0317907e44_127
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell("resolveConfigByPackage")
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("resolveConfigByPackage")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("packageName=>modules.entries.resolveConfigByPackage(packageName)")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(False)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(True)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l908_7db36b2428_8
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    def value_139(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_140 = capture0.get()
                                            value_141 = _Cell(value_140)
                                            return value_139(value_141)
                                        return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9), (state, capture0,))
                                    value_142 = _roots.keep(value_139(value_138))
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_132, value_133, value_134, value_135, value_136, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_130, value_131, value_145)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_147 = local_t2p_l918_0317907e44_127
                                value_148 = value_147
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _roots.keep(_Vector([value_126, value_149], 2))
                            local_t2p_l919_656cf0cafa_150 = _roots.bind(_Cell(value_150))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_152 = _roots.keep(local_t2p_l919_656cf0cafa_150)
                        value_153 = value_152
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_119, value_121, value_123, value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = value_155
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_157)
                raise _Return(value_157)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_9f62d25e75 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_751_9f62d25e75(state, local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_751_9f62d25e75"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_9f62d25e75, unit_35b2ee1751ba, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_9f62d25e75:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_9f62d25e75 = True
    with state._heap.frame(state, (local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1069_35e641afb9_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = "id"
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1069_35e641afb9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1067_c3e4b71e2a_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1068_9c6f4a6a20_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_7410_751_0b2eb70660(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_7410_751_0b2eb70660, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_7410_751_0b2eb70660), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_743_fc7aa8d275 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_743_fc7aa8d275(state, local_t2p_l1086_57a3be4a1d_0, local_t2p_l1087_3316335c97_1, local_t2p_l1088_6ec90a5108_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_743_fc7aa8d275"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_743_fc7aa8d275, unit_2f7e39581062, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_743_fc7aa8d275:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_743_fc7aa8d275 = True
    with state._heap.frame(state, (local_t2p_l1086_57a3be4a1d_0, local_t2p_l1087_3316335c97_1, local_t2p_l1088_6ec90a5108_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1088_6ec90a5108_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1088_6ec90a5108_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("closed")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1088_6ec90a5108_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1086_57a3be4a1d_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1087_3316335c97_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1):
                    def invoke(argument2):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_7410_742_d191d43a65(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_20(value_22, value_24)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_7410_742_d191d43a65, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_7410_742_d191d43a65), (state, capture0, capture1,))
                value_25 = _roots.keep(value_20(value_17, value_19))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_26)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7896_799_f64d640ed7 = False
def fn_boot_1_script_src_mjs_t2p_async_7896_799_f64d640ed7(state, local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, local_t2p_l1116_2736728410_2, local_t2p_l1117_af23be2dfd_3) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7896_799_f64d640ed7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7896_799_f64d640ed7, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7896_799_f64d640ed7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7896_799_f64d640ed7 = True
    with state._heap.frame(state, (local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, local_t2p_l1116_2736728410_2, local_t2p_l1117_af23be2dfd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1117_af23be2dfd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1117_af23be2dfd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56 = False
def fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56(state, local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3, local_t2p_l1166_b1b476dc6f_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56, unit_06e791b0c2d8, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56 = True
    with state._heap.frame(state, (local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3, local_t2p_l1166_b1b476dc6f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1162_e6a8369cc0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1166_b1b476dc6f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1167_fd2efa5cf4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1167_fd2efa5cf4_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1167_fd2efa5cf4_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:7902:7907:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1166_b1b476dc6f_4.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, value_16, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l1167_fd2efa5cf4_10
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("realm_7902")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("realm")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, value_25, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l1167_fd2efa5cf4_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1162_e6a8369cc0_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1163_0385e4fdb4_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1164_4b9bf41520_2.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_7896_790_224d39399c(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                    value_40 = _Cell(value_39)
                                    value_41 = capture1.get()
                                    value_42 = _Cell(value_41)
                                    value_43 = capture2.get()
                                    value_44 = _Cell(value_43)
                                    return value_37(value_40, value_42, value_44)
                                return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_7896_790_224d39399c, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_7896_790_224d39399c), (state, capture0, capture1, capture2,))
                            value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_30, value_46)
                            _stmt_stack[-1].append(value_47)
                            raise _Return(value_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1168_3f78e27409_47 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l1167_fd2efa5cf4_10
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l1168_3f78e27409_47.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_50, value_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l1167_fd2efa5cf4_10
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    raise _Return(value_56)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8 = False
def fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8(state, local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1, local_t2p_l1204_5d71d4aaad_2, local_t2p_l1205_51ff5ca962_3, local_t2p_l1206_497353d60a_4, local_t2p_l1207_58134b0d4f_5, local_t2p_l1208_bb5100fe78_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8, unit_757fa30fdc3a
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        _linked_fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8 = True
    with state._heap.frame(state, (local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1, local_t2p_l1204_5d71d4aaad_2, local_t2p_l1205_51ff5ca962_3, local_t2p_l1206_497353d60a_4, local_t2p_l1207_58134b0d4f_5, local_t2p_l1208_bb5100fe78_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1202_1dbed34ea7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1203_39f90e2dc3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1204_5d71d4aaad_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1208_bb5100fe78_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1205_51ff5ca962_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1206_497353d60a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_fn_8196____220f3a02e1(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6 = False
def fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6(state, local_t2p_l1251_5e5d7c8318_0, local_t2p_l1252_ccf57baf2e_1, local_t2p_l1253_e44fae6421_2, local_t2p_l1254_322aa9bc6c_3, local_t2p_l1255_7c2e749da2_4, local_t2p_l1256_db7b8302ba_5, local_t2p_l1257_e4bec27cc2_6, local_t2p_l1258_ee2b8dadb8_7, local_t2p_l1259_a8d27df13c_8):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6 = True
    with state._heap.frame(state, (local_t2p_l1251_5e5d7c8318_0, local_t2p_l1252_ccf57baf2e_1, local_t2p_l1253_e44fae6421_2, local_t2p_l1254_322aa9bc6c_3, local_t2p_l1255_7c2e749da2_4, local_t2p_l1256_db7b8302ba_5, local_t2p_l1257_e4bec27cc2_6, local_t2p_l1258_ee2b8dadb8_7, local_t2p_l1259_a8d27df13c_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1251_5e5d7c8318_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1252_ccf57baf2e_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1253_e44fae6421_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1254_322aa9bc6c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1255_7c2e749da2_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1259_a8d27df13c_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1256_db7b8302ba_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1257_e4bec27cc2_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc = False
def fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc(state, local_t2p_l1316_94b83c0777_0, local_t2p_l1317_65ba9e4b78_1, local_t2p_l1318_7602cd944c_2, local_t2p_l1319_8e6c12d567_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc, unit_4546ae49b926, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc = True
    with state._heap.frame(state, (local_t2p_l1316_94b83c0777_0, local_t2p_l1317_65ba9e4b78_1, local_t2p_l1318_7602cd944c_2, local_t2p_l1319_8e6c12d567_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1316_94b83c0777_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1317_65ba9e4b78_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1318_7602cd944c_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1319_8e6c12d567_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f(state, value_6, value_8, value_10, value_15)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8488_871_7abf99e998 = False
def fn_boot_1_script_src_mjs_t2p_async_8488_871_7abf99e998(state, local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8488_871_7abf99e998"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8488_871_7abf99e998, unit_2f7e39581062, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8488_871_7abf99e998:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_8488_871_7abf99e998 = True
    with state._heap.frame(state, (local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1331_4485f46601_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1331_4485f46601_2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("registry_8510")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1332_d3a753b02b_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1332_d3a753b02b_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1332_d3a753b02b_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "create"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1333_9295fcca58_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1333_9295fcca58_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1332_d3a753b02b_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1333_9295fcca58_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1334_c303ee934b_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1334_c303ee934b_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l1334_c303ee934b_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1332_d3a753b02b_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1333_9295fcca58_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = "iframe"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1331_4485f46601_2.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("options_8495")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_32, value_37], 2))
                            local_t2p_l1335_3202cb875a_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l1335_3202cb875a_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l1331_4485f46601_2.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1329_27b9b079a7_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1330_c9453930cf_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0, capture1):
                    def invoke(argument2):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_8488_870_ee4c1a1076(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _Cell(value_56)
                        return value_53(value_55, value_57)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_8488_870_ee4c1a1076, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_8488_870_ee4c1a1076), (state, capture0, capture1,))
                value_58 = _roots.keep(value_53(value_50, value_52))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8488_851_380744f598 = False
def fn_boot_1_script_src_mjs_t2p_async_8488_851_380744f598(state, local_t2p_l1353_bd557e7b70_0, local_t2p_l1354_a2d2b0bb8e_1, local_t2p_l1355_cc238665f7_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8488_851_380744f598"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8488_851_380744f598, unit_8312887ac02f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8488_851_380744f598:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8488_851_380744f598 = True
    with state._heap.frame(state, (local_t2p_l1353_bd557e7b70_0, local_t2p_l1354_a2d2b0bb8e_1, local_t2p_l1355_cc238665f7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1355_cc238665f7_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("registry_8510")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1355_cc238665f7_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1355_cc238665f7_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1353_bd557e7b70_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1354_a2d2b0bb8e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_8488_853_906c289d23), (state, capture0, capture1,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb = False
def fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb(state, local_t2p_l1368_9f37d3b063_0, local_t2p_l1369_e6ab000651_1, local_t2p_l1370_e51ccdc48c_2, local_t2p_l1371_3aa010e72e_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb, unit_72981a21d3ff, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb = True
    with state._heap.frame(state, (local_t2p_l1368_9f37d3b063_0, local_t2p_l1369_e6ab000651_1, local_t2p_l1370_e51ccdc48c_2, local_t2p_l1371_3aa010e72e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1370_e51ccdc48c_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1371_3aa010e72e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1372_b4130465be_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1372_b4130465be_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1372_b4130465be_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("@t2:async:8495:8502:parameterInput")
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1371_3aa010e72e_3.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, value_15, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1372_b4130465be_9
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("options_8495")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("options")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l1372_b4130465be_9
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1368_9f37d3b063_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l1369_e6ab000651_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            def value_34(capture0, capture1):
                                def invoke(argument2):
                                    return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_35 = capture0.get()
                                    value_36 = _Cell(value_35)
                                    value_37 = capture1.get()
                                    value_38 = _Cell(value_37)
                                    return value_34(value_36, value_38)
                                return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e), (state, capture0, capture1,))
                            value_39 = _roots.keep(value_34(value_31, value_33))
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_29, value_40)
                            _stmt_stack[-1].append(value_41)
                            raise _Return(value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1373_3dd7f02064_41 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l1372_b4130465be_9
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1373_3dd7f02064_41.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_44, value_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1372_b4130465be_9
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    raise _Return(value_50)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_3d3a72eeaf = False
def fn_boot_1_script_src_mjs_t2p_async_8859_900_3d3a72eeaf(state, local_t2p_l1427_6d872f23b1_0, local_t2p_l1428_22cf8ad1d7_1, local_t2p_l1429_2adeb15a29_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_900_3d3a72eeaf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_3d3a72eeaf, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_3d3a72eeaf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_3d3a72eeaf = True
    with state._heap.frame(state, (local_t2p_l1427_6d872f23b1_0, local_t2p_l1428_22cf8ad1d7_1, local_t2p_l1429_2adeb15a29_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1429_2adeb15a29_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("result_9019")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("result")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1429_2adeb15a29_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1427_6d872f23b1_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1428_22cf8ad1d7_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_8859_901_4d640c3417(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_8859_901_4d640c3417, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_8859_901_4d640c3417), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a = False
def fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a(state, local_t2p_l1439_1cd52adf1f_0, local_t2p_l1440_c582685831_1, local_t2p_l1441_1104785d51_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_900_06e683341a = True
    with state._heap.frame(state, (local_t2p_l1439_1cd52adf1f_0, local_t2p_l1440_c582685831_1, local_t2p_l1441_1104785d51_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1441_1104785d51_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("result_9019")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("result")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1441_1104785d51_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1439_1cd52adf1f_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1440_c582685831_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_8859_902_6c626b79b1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_8859_902_6c626b79b1, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_8859_902_6c626b79b1), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55 = False
def fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55(state, local_t2p_l1558_54aa10e485_0, local_t2p_l1559_4bd30f882e_1, local_t2p_l1560_43509ccb20_2, local_t2p_l1561_edcb7472f4_3, local_t2p_l1562_371ed14b4b_4, local_t2p_l1563_0b31a137e5_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55, unit_4d89f1d7a209, unit_969820d42421, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55 = True
    with state._heap.frame(state, (local_t2p_l1558_54aa10e485_0, local_t2p_l1559_4bd30f882e_1, local_t2p_l1560_43509ccb20_2, local_t2p_l1561_edcb7472f4_3, local_t2p_l1562_371ed14b4b_4, local_t2p_l1563_0b31a137e5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1559_4bd30f882e_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("listeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1564_e5776ec7dd_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1564_e5776ec7dd_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1564_e5776ec7dd_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "add"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1565_1c867710b4_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1565_1c867710b4_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1564_e5776ec7dd_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1565_1c867710b4_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1566_95039040d1_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1566_95039040d1_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l1566_95039040d1_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1564_e5776ec7dd_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1565_1c867710b4_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l1563_0b31a137e5_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l1567_78e24b75a8_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l1567_78e24b75a8_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(0.0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("()=>{this.listeners.delete(listener)}")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1558_54aa10e485_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1559_4bd30f882e_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1563_0b31a137e5_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                        value_56 = _Cell(value_55)
                        value_57 = capture2.get()
                        value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                        value_59 = _Cell(value_58)
                        return value_51(value_53, value_56, value_59)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15), (state, capture0, capture1, capture2,))
                value_60 = _roots.keep(value_51(value_46, value_48, value_50))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_40, value_41, value_42, value_43, value_44, value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69 = False
def fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69(state, local_t2p_l1568_1f96886123_0, local_t2p_l1569_796877d639_1, local_t2p_l1570_7c3e50e5c3_2, local_t2p_l1571_b53a56d587_3, local_t2p_l1572_4daf635c62_4, local_t2p_l1573_d074ebd4a5_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69 = True
    with state._heap.frame(state, (local_t2p_l1568_1f96886123_0, local_t2p_l1569_796877d639_1, local_t2p_l1570_7c3e50e5c3_2, local_t2p_l1571_b53a56d587_3, local_t2p_l1572_4daf635c62_4, local_t2p_l1573_d074ebd4a5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1568_1f96886123_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1569_796877d639_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1573_d074ebd4a5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1570_7c3e50e5c3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1571_b53a56d587_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1573_d074ebd4a5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_boot_1_script_src_mjs_t2p_fn_9647____7287d83c55(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_10382____db54b4b60c = False
def fn_boot_1_script_src_mjs_t2p_call_10382____db54b4b60c(state, local_t2p_l1635_2082b84d04_0, local_t2p_l1636_4c9d6a5726_1, local_t2p_l1637_e0c92e45a2_2, local_t2p_l1638_d4f7f28a68_3, local_t2p_l1639_87f990c5d2_4, local_t2p_l1640_8725a5edfe_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_10382____db54b4b60c"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_10382____db54b4b60c, unit_8312887ac02f
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_10382____db54b4b60c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        _linked_fn_boot_1_script_src_mjs_t2p_call_10382____db54b4b60c = True
    with state._heap.frame(state, (local_t2p_l1635_2082b84d04_0, local_t2p_l1636_4c9d6a5726_1, local_t2p_l1637_e0c92e45a2_2, local_t2p_l1638_d4f7f28a68_3, local_t2p_l1639_87f990c5d2_4, local_t2p_l1640_8725a5edfe_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1635_2082b84d04_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1636_4c9d6a5726_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1637_e0c92e45a2_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1638_d4f7f28a68_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1639_87f990c5d2_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_method_10382___ecca5c2944(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_11039____c2235d3f1c = False
def fn_boot_1_script_src_mjs_t2p_fn_11039____c2235d3f1c(state, local_t2p_l1686_fc54688f4c_0, local_t2p_l1687_333aa36c35_1, local_t2p_l1688_0a5879c86c_2, local_t2p_l1689_c3f853fbdd_3, local_t2p_l1690_235914cbbd_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_11039____c2235d3f1c"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_11039____c2235d3f1c, unit_82fe66313db2
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_11039____c2235d3f1c:
        from pcc_js.runtime.units.runtime_source import private_fields_6e200e0c66 as unit_82fe66313db2
        _linked_fn_boot_1_script_src_mjs_t2p_fn_11039____c2235d3f1c = True
    with state._heap.frame(state, (local_t2p_l1686_fc54688f4c_0, local_t2p_l1687_333aa36c35_1, local_t2p_l1688_0a5879c86c_2, local_t2p_l1689_c3f853fbdd_3, local_t2p_l1690_235914cbbd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1687_333aa36c35_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1686_fc54688f4c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("#value")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_jsPrivateFieldG_f74b7f2b8c(state, value_7, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193 = False
def fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193(state, local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3, local_t2p_l1811_fc8bc43709_4, local_t2p_l1812_08ddfd15f3_5, local_t2p_l1813_869e7240c7_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193 = True
    with state._heap.frame(state, (local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3, local_t2p_l1811_fc8bc43709_4, local_t2p_l1812_08ddfd15f3_5, local_t2p_l1813_869e7240c7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("port")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1814_a6b4e07565_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1814_a6b4e07565_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1814_a6b4e07565_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1808_8d3b704df6_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("ports")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1815_54b1aa7ace_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1815_54b1aa7ace_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "get"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1816_4de8ee08d1_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1816_4de8ee08d1_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1815_54b1aa7ace_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l1816_4de8ee08d1_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l1817_f1d8fe27b6_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l1817_f1d8fe27b6_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l1817_f1d8fe27b6_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1815_54b1aa7ace_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l1816_4de8ee08d1_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        try:
                            value_38 = local_t2p_l1813_869e7240c7_6.get()
                            value_39 = _Cell(value_38)
                            value_40 = _Vector([value_39], 1)
                            local_t2p_l1818_e739cb0fcb_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l1818_e739cb0fcb_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1814_a6b4e07565_10
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = 0.0
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_52, value_57)
                value_59 = value_58
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                if value_62:
                    with _roots.heap.scope_context:
                        try:
                            value_64 = _Vector([], 0)
                            local_t2p_l1819_a9f6c5765b_64 = _roots.bind(_Cell(value_64))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l1819_a9f6c5765b_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_63 = value_69
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l1820_ade621eb4f_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l1820_ade621eb4f_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l1820_ade621eb4f_70
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("port")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l1814_a6b4e07565_10
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_73, value_74, value_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l1820_ade621eb4f_70
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell("value")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l1809_c7c1522d57_2.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l1813_869e7240c7_6.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_84, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_81, value_82, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l1820_ade621eb4f_70
                                value_91 = value_90
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _roots.keep(_Vector([value_92], 1))
                            local_t2p_l1821_0790a6e4dc_93 = _roots.bind(_Cell(value_93))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l1821_0790a6e4dc_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_63 = value_98
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_99)
                return value_99
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_12013____74fb0ba520 = False
def fn_boot_1_script_src_mjs_t2p_fn_12013____74fb0ba520(state, local_t2p_l1968_aa7fe8e065_0, local_t2p_l1969_f58017f353_1, local_t2p_l1970_b71adb3bff_2, local_t2p_l1971_717629dd55_3, local_t2p_l1972_777f13de07_4, local_t2p_l1973_2f094d1985_5, local_t2p_l1974_d7cbbe605a_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_12013____74fb0ba520"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_12013____74fb0ba520, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_12013____74fb0ba520:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_12013____74fb0ba520 = True
    with state._heap.frame(state, (local_t2p_l1968_aa7fe8e065_0, local_t2p_l1969_f58017f353_1, local_t2p_l1970_b71adb3bff_2, local_t2p_l1971_717629dd55_3, local_t2p_l1972_777f13de07_4, local_t2p_l1973_2f094d1985_5, local_t2p_l1974_d7cbbe605a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1974_d7cbbe605a_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_9)
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "string"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_13, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1975_bfdb10d27a_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1975_bfdb10d27a_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l1975_bfdb10d27a_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                    if value_23:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_25 = _Cell("Object")
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(True)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l1976_c970d5e38d_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l1976_c970d5e38d_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l1976_c970d5e38d_27
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = "hasOwn"
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l1977_65456ad143_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l1977_65456ad143_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l1976_c970d5e38d_27
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l1977_65456ad143_34
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                                _stmt_stack[-1].append(value_40)
                                local_t2p_l1978_833417d2ba_40 = value_40
                                _roots.scopes[-1].append(local_t2p_l1978_833417d2ba_40)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_42 = local_t2p_l1978_833417d2ba_40
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l1976_c970d5e38d_27
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l1977_65456ad143_34
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l1969_f58017f353_1.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("values")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l1974_d7cbbe605a_6.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _roots.keep(_Vector([value_52, value_54], 2))
                                    local_t2p_l1979_35e71cff7b_55 = _roots.bind(_Cell(value_55))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l1979_35e71cff7b_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        value_24 = value_61
                    else:
                        value_62 = local_t2p_l1975_bfdb10d27a_19
                        value_24 = value_62
                    value_63 = _roots.keep(value_24)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352 = False
def fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352(state, local_t2p_l2076_9111a9729a_0, local_t2p_l2077_098d73c45b_1, local_t2p_l2078_8b5896a18e_2, local_t2p_l2079_8512047026_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352 = True
    with state._heap.frame(state, (local_t2p_l2076_9111a9729a_0, local_t2p_l2077_098d73c45b_1, local_t2p_l2078_8b5896a18e_2, local_t2p_l2079_8512047026_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l2079_8512047026_3.get()
                        local_t2p_l2080_34b6c3a29c_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l2080_34b6c3a29c_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = "current"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l2081_91e746e817_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l2081_91e746e817_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l2078_8b5896a18e_2.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l2079_8512047026_3.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell("values")
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _roots.keep(_Vector([value_18], 1))
                                    local_t2p_l2082_b133ec412f_19 = _roots.bind(_Cell(value_19))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_21 = _roots.keep(local_t2p_l2082_b133ec412f_19)
                                value_22 = value_21
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_13, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l2083_eb28528119_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l2083_eb28528119_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l2080_34b6c3a29c_5
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l2081_91e746e817_8
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l2083_eb28528119_24
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(True)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_27, value_29, value_31, value_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = local_t2p_l2083_eb28528119_24
                        value_35 = value_34
                    value_36 = _roots.keep(value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l2079_8512047026_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("current")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("config")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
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

_linked_fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e = False
def fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e(state, local_t2p_l2104_b1b175acc2_0, local_t2p_l2105_801448df85_1, local_t2p_l2106_051697abad_2, local_t2p_l2107_a0cbf44aea_3, local_t2p_l2108_9e66f3446d_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e, unit_232313f05355, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e = True
    with state._heap.frame(state, (local_t2p_l2104_b1b175acc2_0, local_t2p_l2105_801448df85_1, local_t2p_l2106_051697abad_2, local_t2p_l2107_a0cbf44aea_3, local_t2p_l2108_9e66f3446d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2107_a0cbf44aea_3.get()
                        local_t2p_l2109_5d405c40ec_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2109_5d405c40ec_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "values"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l2110_cc7109ba0f_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2110_cc7109ba0f_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2105_801448df85_1.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_17 = _Cell("structuredClone")
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(True)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_17, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_23 = local_t2p_l2108_9e66f3446d_4.get()
                                            value_24 = _Cell(value_23)
                                            value_25 = _Vector([value_24], 1)
                                            local_t2p_l2111_6ade49251f_25 = _roots.bind(_Cell(value_25))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_27 = _roots.keep(local_t2p_l2111_6ade49251f_25)
                                        value_28 = value_27
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("structuredClone")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_20, value_22, value_29, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _roots.keep(_Vector([value_33], 1))
                                    local_t2p_l2112_efb6af0976_34 = _roots.bind(_Cell(value_34))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = _roots.keep(local_t2p_l2112_efb6af0976_34)
                                value_37 = value_36
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("freeze")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_38, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l2113_72e716c4eb_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l2113_72e716c4eb_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l2109_5d405c40ec_6
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l2110_cc7109ba0f_9
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l2113_72e716c4eb_41
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_44, value_46, value_48, value_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = local_t2p_l2113_72e716c4eb_41
                        value_52 = value_51
                    value_53 = _roots.keep(value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_54 = local_t2p_l2107_a0cbf44aea_3.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("current")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l2114_3c49b0c4ba_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l2114_3c49b0c4ba_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l2114_3c49b0c4ba_57
                    value_60 = value_59.tag
                    value_61 = value_60 == 0
                    value_62 = value_61
                    if not value_61:
                        value_63 = local_t2p_l2114_3c49b0c4ba_57
                        value_64 = value_63.tag
                        value_65 = value_64 == 1
                        value_62 = value_65
                    if value_62:
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_67)
                        value_66 = value_67
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_68 = local_t2p_l2114_3c49b0c4ba_57
                                local_t2p_l2115_20f3613a15_68 = value_68
                                _roots.scopes[-1].append(local_t2p_l2115_20f3613a15_68)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l2115_20f3613a15_68
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = "write"
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                                _stmt_stack[-1].append(value_75)
                                local_t2p_l2116_a66c5806b9_75 = value_75
                                _roots.scopes[-1].append(local_t2p_l2116_a66c5806b9_75)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l2115_20f3613a15_68
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l2116_a66c5806b9_75
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l2117_42f2b061dc_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l2117_42f2b061dc_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = local_t2p_l2117_42f2b061dc_81
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l2115_20f3613a15_68
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l2116_a66c5806b9_75
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l2107_a0cbf44aea_3.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("values")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _roots.keep(_Vector([value_93], 1))
                                    local_t2p_l2118_3a811a72ad_94 = _roots.bind(_Cell(value_94))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l2118_3a811a72ad_94)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = value_99
                        value_66 = value_100
                    value_101 = _roots.keep(value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa = False
def fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa(state, local_t2p_l2135_a8c0a85d66_0, local_t2p_l2136_a5b7911545_1, local_t2p_l2137_bb41b57ae8_2, local_t2p_l2138_70ba8f31e4_3, local_t2p_l2139_af7692fc3a_4, local_t2p_l2140_a332380b36_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa"
    global _linked_fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa, unit_72981a21d3ff, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa = True
    with state._heap.frame(state, (local_t2p_l2135_a8c0a85d66_0, local_t2p_l2136_a5b7911545_1, local_t2p_l2137_bb41b57ae8_2, local_t2p_l2138_70ba8f31e4_3, local_t2p_l2139_af7692fc3a_4, local_t2p_l2140_a332380b36_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2135_a8c0a85d66_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2136_a5b7911545_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2137_bb41b57ae8_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2138_70ba8f31e4_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2139_af7692fc3a_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2140_a332380b36_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a(state, value_8, value_10, value_12, value_14, value_19, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_class_expressi_2b44cd3402 = False
def fn_boot_1_script_src_mjs_t2p_class_expressi_2b44cd3402(state, local_t2p_l2141_f343ed8047_0, local_t2p_l2142_9ddc4df635_1):
    "Generated function: fn_boot_1_script_src_mjs_t2p_class_expressi_2b44cd3402"
    global _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_2b44cd3402, unit_2f7e39581062, unit_35b2ee1751ba, unit_7b3fe7ddb961, unit_969820d42421, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eded15fa1b8d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_2b44cd3402:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_2b44cd3402 = True
    with state._heap.frame(state, (local_t2p_l2141_f343ed8047_0, local_t2p_l2142_9ddc4df635_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("SyncedConfigEntry")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l2143_af3c324277_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l2143_af3c324277_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2144_a848b50348_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2144_a848b50348_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("SyncedConfigEntry")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l2143_af3c324277_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2141_f343ed8047_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2142_9ddc4df635_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5):
                                return fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_construct_1294_00dcfde0aa), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l2144_a848b50348_7
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_9, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l2145_586903718d_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l2145_586903718d_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2145_586903718d_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("prototype")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l2146_336636d9f4_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l2146_336636d9f4_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2146_336636d9f4_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("empty")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("")
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2143_af3c324277_5
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l2141_f343ed8047_0.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l2142_9ddc4df635_1.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        def value_44(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_13031____4736e9cf36(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_45 = capture0.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture1.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture2.get()
                                value_50 = _Cell(value_49)
                                return value_44(value_46, value_48, value_50)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_13031____4736e9cf36, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_13031____4736e9cf36), (state, capture0, capture1, capture2,))
                        value_51 = _roots.keep(value_44(value_39, value_41, value_43))
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_37, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(False)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_35, value_36, value_54, value_56, value_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l2146_336636d9f4_32
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("config")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("")
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l2143_af3c324277_5
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l2141_f343ed8047_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l2142_9ddc4df635_1.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        def value_69(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_70 = capture0.get()
                                value_71 = _Cell(value_70)
                                value_72 = capture1.get()
                                value_73 = _Cell(value_72)
                                value_74 = capture2.get()
                                value_75 = _Cell(value_74)
                                return value_69(value_71, value_73, value_75)
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2), (state, capture0, capture1, capture2,))
                        value_76 = _roots.keep(value_69(value_64, value_66, value_68))
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_62, value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_60, value_61, value_79, value_81, value_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l2146_336636d9f4_32
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("activate")
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("activate")
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(0.0)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l2143_af3c324277_5
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l2141_f343ed8047_0.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l2142_9ddc4df635_1.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        def value_95(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_13127____880643964a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _Cell(value_96)
                                value_98 = capture1.get()
                                value_99 = _Cell(value_98)
                                value_100 = capture2.get()
                                value_101 = _Cell(value_100)
                                return value_95(value_97, value_99, value_101)
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_13127____880643964a, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_13127____880643964a), (state, capture0, capture1, capture2,))
                        value_102 = _roots.keep(value_95(value_90, value_92, value_94))
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_87, value_88, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_85, value_86, value_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l2146_336636d9f4_32
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("release")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("release")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(1.0)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l2143_af3c324277_5
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l2141_f343ed8047_0.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l2142_9ddc4df635_1.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        def value_118(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_13218____42a7ec1600(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_119 = capture0.get()
                                value_120 = _Cell(value_119)
                                value_121 = capture1.get()
                                value_122 = _Cell(value_121)
                                value_123 = capture2.get()
                                value_124 = _Cell(value_123)
                                return value_118(value_120, value_122, value_124)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_13218____42a7ec1600, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_13218____42a7ec1600), (state, capture0, capture1, capture2,))
                        value_125 = _roots.keep(value_118(value_113, value_115, value_117))
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_110, value_111, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_108, value_109, value_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l2146_336636d9f4_32
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell("update")
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("update")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(1.0)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l2143_af3c324277_5
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l2141_f343ed8047_0.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l2142_9ddc4df635_1.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        def value_141(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_13304____ded0a32e46(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_142 = capture0.get()
                                value_143 = _Cell(value_142)
                                value_144 = capture1.get()
                                value_145 = _Cell(value_144)
                                value_146 = capture2.get()
                                value_147 = _Cell(value_146)
                                return value_141(value_143, value_145, value_147)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_13304____ded0a32e46, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_13304____ded0a32e46), (state, capture0, capture1, capture2,))
                        value_148 = _roots.keep(value_141(value_136, value_138, value_140))
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_133, value_134, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_131, value_132, value_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l2143_af3c324277_5
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l2145_586903718d_27
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_156)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_158 = local_t2p_l2145_586903718d_27
                    value_159 = value_158
                _roots.operands[0].append(value_159)
                return value_159
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_14164____f34d3657c5 = False
def fn_boot_1_script_src_mjs_t2p_call_14164____f34d3657c5(state, local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1, local_t2p_l2206_50b2a06aa9_2, local_t2p_l2207_7e6b794f58_3, local_t2p_l2208_2e513eded3_4, local_t2p_l2209_153e489c1a_5, local_t2p_l2210_b4a30a906c_6, local_t2p_l2211_88f19e068a_7, local_t2p_l2212_cbd54913f3_8, local_t2p_l2213_3f617efb4d_9, local_t2p_l2214_f5d40c78d1_10, local_t2p_l2215_cc92003ec6_11, local_t2p_l2216_a79b808d12_12, local_t2p_l2217_917c6f84b1_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_14164____f34d3657c5"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_14164____f34d3657c5, unit_37e901b13eb8
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_14164____f34d3657c5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        _linked_fn_boot_1_script_src_mjs_t2p_call_14164____f34d3657c5 = True
    with state._heap.frame(state, (local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1, local_t2p_l2206_50b2a06aa9_2, local_t2p_l2207_7e6b794f58_3, local_t2p_l2208_2e513eded3_4, local_t2p_l2209_153e489c1a_5, local_t2p_l2210_b4a30a906c_6, local_t2p_l2211_88f19e068a_7, local_t2p_l2212_cbd54913f3_8, local_t2p_l2213_3f617efb4d_9, local_t2p_l2214_f5d40c78d1_10, local_t2p_l2215_cc92003ec6_11, local_t2p_l2216_a79b808d12_12, local_t2p_l2217_917c6f84b1_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2204_b1cee2ea92_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2205_6b8e7f2aa9_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2206_50b2a06aa9_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2207_7e6b794f58_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2208_2e513eded3_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2209_153e489c1a_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2210_b4a30a906c_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2211_88f19e068a_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2212_cbd54913f3_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2213_3f617efb4d_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l2214_f5d40c78d1_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l2215_cc92003ec6_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2216_a79b808d12_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_method_14164___bdf0246111(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_5280f0286d = False
def fn_boot_1_script_src_mjs_t2p_async_15275_15_5280f0286d(state, local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15275_15_5280f0286d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_5280f0286d, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_5280f0286d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_5280f0286d = True
    with state._heap.frame(state, (local_t2p_l2364_b0aa43fb22_0, local_t2p_l2365_28709fb8c6_1, local_t2p_l2366_fa80a698da_2, local_t2p_l2367_4ccd34bbf2_3, local_t2p_l2368_391cf6e2d5_4, local_t2p_l2369_25b630f2fa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2369_25b630f2fa_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("row_15688")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("row")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, value_9, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2369_25b630f2fa_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2364_b0aa43fb22_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2365_28709fb8c6_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2366_fa80a698da_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2367_4ccd34bbf2_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2368_391cf6e2d5_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_15275_15_da2c52e7b7(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        return value_25(value_28, value_30, value_33, value_36, value_38)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_15275_15_da2c52e7b7, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_15275_15_da2c52e7b7), (state, capture0, capture1, capture2, capture3, capture4,))
                value_39 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_40)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_15414____11359370a2 = False
def fn_boot_1_script_src_mjs_t2p_fn_15414____11359370a2(state, local_t2p_l2518_949e473cf3_0, local_t2p_l2519_b42d282cda_1, local_t2p_l2520_16dbdfcc6a_2, local_t2p_l2521_f60809a409_3, local_t2p_l2522_df9b567791_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_15414____11359370a2"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_15414____11359370a2, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_15414____11359370a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_fn_15414____11359370a2 = True
    with state._heap.frame(state, (local_t2p_l2518_949e473cf3_0, local_t2p_l2519_b42d282cda_1, local_t2p_l2520_16dbdfcc6a_2, local_t2p_l2521_f60809a409_3, local_t2p_l2522_df9b567791_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2522_df9b567791_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isolation")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("script")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_384cd74ca6 = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_384cd74ca6(state, local_t2p_l2969_b7268b6272_0, local_t2p_l2970_da61af7284_1, local_t2p_l2971_c8a9e9d2c3_2, local_t2p_l2972_0f3ca9c1b4_3, local_t2p_l2973_800e7dcfd4_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_384cd74ca6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_384cd74ca6, unit_232313f05355, unit_35b2ee1751ba, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_384cd74ca6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_384cd74ca6 = True
    with state._heap.frame(state, (local_t2p_l2969_b7268b6272_0, local_t2p_l2970_da61af7284_1, local_t2p_l2971_c8a9e9d2c3_2, local_t2p_l2972_0f3ca9c1b4_3, local_t2p_l2973_800e7dcfd4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2973_800e7dcfd4_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2973_800e7dcfd4_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("stopped")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2974_b2c5e57c59_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2974_b2c5e57c59_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l2974_b2c5e57c59_13
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    if value_17:
                        value_19 = local_t2p_l2974_b2c5e57c59_13
                        value_18 = value_19
                    else:
                        value_20 = local_t2p_l2973_800e7dcfd4_4.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("desired_16410")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = 0.0
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_27)
                            value_28 = value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_18 = value_32
                    value_33 = _roots.keep(value_18)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l2973_800e7dcfd4_4.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l2969_b7268b6272_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l2970_da61af7284_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2971_c8a9e9d2c3_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2972_0f3ca9c1b4_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_16394_16_5d8fa35873(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture3.get()
                        value_57 = _Cell(value_56)
                        return value_46(value_49, value_52, value_55, value_57)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_16394_16_5d8fa35873, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_16394_16_5d8fa35873), (state, capture0, capture1, capture2, capture3,))
                value_58 = _roots.keep(value_46(value_39, value_41, value_43, value_45))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453 = False
def fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453(state, local_t2p_l3014_68ab9c2383_0, local_t2p_l3015_81ef16eec8_1, local_t2p_l3016_aaf11c3d60_2, local_t2p_l3017_f952c3169c_3, local_t2p_l3018_a7e44a007d_4, local_t2p_l3019_6d383f1730_5, local_t2p_l3020_c46e945e50_6, local_t2p_l3021_769c770f1d_7, local_t2p_l3022_f46c52d41d_8, local_t2p_l3023_338e3cc57d_9, local_t2p_l3024_1beeabeac6_10, local_t2p_l3025_5a66676681_11, local_t2p_l3026_e39d08cf0f_12, local_t2p_l3027_adbab67ac9_13, local_t2p_l3028_59a09373aa_14):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453, unit_35b2ee1751ba, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a1c2deaa9dde, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453 = True
    with state._heap.frame(state, (local_t2p_l3014_68ab9c2383_0, local_t2p_l3015_81ef16eec8_1, local_t2p_l3016_aaf11c3d60_2, local_t2p_l3017_f952c3169c_3, local_t2p_l3018_a7e44a007d_4, local_t2p_l3019_6d383f1730_5, local_t2p_l3020_c46e945e50_6, local_t2p_l3021_769c770f1d_7, local_t2p_l3022_f46c52d41d_8, local_t2p_l3023_338e3cc57d_9, local_t2p_l3024_1beeabeac6_10, local_t2p_l3025_5a66676681_11, local_t2p_l3026_e39d08cf0f_12, local_t2p_l3027_adbab67ac9_13, local_t2p_l3028_59a09373aa_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3026_e39d08cf0f_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("release")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("matches")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                value_25 = not (value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_30 = _Cell("Promise")
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(True)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l3029_6d57fe5591_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l3029_6d57fe5591_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l3029_6d57fe5591_32
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = "resolve"
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l3030_d0d8ab9b7d_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l3030_d0d8ab9b7d_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l3029_6d57fe5591_32
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l3030_d0d8ab9b7d_39
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l3031_e3ebc8b0f0_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l3031_e3ebc8b0f0_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = local_t2p_l3031_e3ebc8b0f0_45
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l3029_6d57fe5591_32
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l3030_d0d8ab9b7d_39
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = _Vector([], 0)
                                    local_t2p_l3032_3e7ef5a2b5_53 = _roots.bind(_Cell(value_53))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_55 = _roots.keep(local_t2p_l3032_3e7ef5a2b5_53)
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = value_58
                        _roots.operands[0].append(value_59)
                        return value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_60 = local_t2p_l3026_e39d08cf0f_12.get()
                        local_t2p_l3033_914104506e_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3033_914104506e_60)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_62 = "desired"
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                        local_t2p_l3034_9f4bb6f805_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l3034_9f4bb6f805_63)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l3035_32874fe6b3_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l3035_32874fe6b3_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l3035_32874fe6b3_65
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l3026_e39d08cf0f_12.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("desired")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_68, value_73)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_75 = local_t2p_l3035_32874fe6b3_65
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("modules")
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_78 = local_t2p_l3026_e39d08cf0f_12.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell("desired")
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell("modules")
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_82, value_83)
                                            _stmt_stack[-1].append(value_84)
                                            local_t2p_l3036_ba51f21126_84 = value_84
                                            _roots.scopes[-1].append(local_t2p_l3036_ba51f21126_84)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_86 = local_t2p_l3036_ba51f21126_84
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = "map"
                                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_87, value_90)
                                            _stmt_stack[-1].append(value_91)
                                            local_t2p_l3037_3ccd2fb82a_91 = value_91
                                            _roots.scopes[-1].append(local_t2p_l3037_3ccd2fb82a_91)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_93 = local_t2p_l3036_ba51f21126_84
                                            value_94 = _Cell(value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = local_t2p_l3037_3ccd2fb82a_91
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_94, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l3038_c15ea71d55_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l3038_c15ea71d55_97)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_99 = local_t2p_l3038_c15ea71d55_97
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = local_t2p_l3036_ba51f21126_84
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = local_t2p_l3037_3ccd2fb82a_91
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        def value_105():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_106 = _Cell("")
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell("row=>row.id===id?{...row,rev}:row")
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(False)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(True)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = local_t2p_l3014_68ab9c2383_0.get()
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = local_t2p_l3027_adbab67ac9_13.get()
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell(value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = local_t2p_l3028_59a09373aa_14.get()
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    def value_117(capture0, capture1, capture2):
                                                        def invoke(argument3, argument4, argument5, argument6):
                                                            return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_16338____2f9938fe42(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                        def clone():
                                                            value_118 = capture0.get()
                                                            value_119 = _Cell(value_118)
                                                            value_120 = capture1.get()
                                                            value_121 = _storage._copy_e18b50ad06c684(value_120, True)
                                                            value_122 = _Cell(value_121)
                                                            value_123 = capture2.get()
                                                            value_124 = _storage._copy_e18b50ad06c684(value_123, True)
                                                            value_125 = _Cell(value_124)
                                                            return value_117(value_119, value_122, value_125)
                                                        return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_16338____2f9938fe42, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_16338____2f9938fe42), (state, capture0, capture1, capture2,))
                                                    value_126 = _roots.keep(value_117(value_112, value_114, value_116))
                                                    value_127 = _Cell(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_106, value_107, value_108, value_109, value_110, value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = _Cell(value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = _roots.keep(_Vector([value_129], 1))
                                                    local_t2p_l3039_8ad486381d_130 = _roots.bind(_Cell(value_130))
                                                value_132 = _roots.keep(local_t2p_l3039_8ad486381d_130)
                                                value_133 = value_132
                                            return value_133
                                        value_134 = _roots.keep(value_105())
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_100, value_102, value_104, value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = value_136
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_76, value_77, value_138)
                                value_140 = local_t2p_l3035_32874fe6b3_65
                                value_141 = value_140
                            local_t2p_l3040_8d4f556b85_141 = value_141
                            _roots.scopes[-1].append(local_t2p_l3040_8d4f556b85_141)
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l3033_914104506e_60
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l3034_9f4bb6f805_63
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l3040_8d4f556b85_141
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_144, value_146, value_148, value_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = local_t2p_l3040_8d4f556b85_141
                        value_152 = value_151
                    value_153 = _roots.keep(value_152)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_154 = local_t2p_l3026_e39d08cf0f_12.get()
                        local_t2p_l3041_22d1556d89_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l3041_22d1556d89_154)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l3041_22d1556d89_154
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = "enqueue"
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l3042_efd38612e3_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l3042_efd38612e3_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l3041_22d1556d89_154
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l3042_efd38612e3_161
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l3043_9c24a53cc0_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l3043_9c24a53cc0_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = local_t2p_l3043_9c24a53cc0_167
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l3041_22d1556d89_154
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l3042_efd38612e3_161
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_175 = _Cell("")
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(0.0)
                            _stmt_stack[-1].append(value_176)
                            value_177 = local_t2p_l3026_e39d08cf0f_12.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l3027_adbab67ac9_13.get()
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l3028_59a09373aa_14.get()
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l3014_68ab9c2383_0.get()
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            def value_185(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5):
                                    return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_arrow_16_c2b1acda2a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_186 = capture0.get()
                                    value_187 = _storage._copy_e18b50ad06c684(value_186, True)
                                    value_188 = _Cell(value_187)
                                    value_189 = capture1.get()
                                    value_190 = _storage._copy_e18b50ad06c684(value_189, True)
                                    value_191 = _Cell(value_190)
                                    value_192 = capture2.get()
                                    value_193 = _storage._copy_e18b50ad06c684(value_192, True)
                                    value_194 = _Cell(value_193)
                                    value_195 = capture3.get()
                                    value_196 = _Cell(value_195)
                                    return value_185(value_188, value_191, value_194, value_196)
                                return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_arrow_16_c2b1acda2a, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_arrow_16_c2b1acda2a), (state, capture0, capture1, capture2, capture3,))
                            value_197 = _roots.keep(value_185(value_178, value_180, value_182, value_184))
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_175, value_176, value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = local_t2p_l3027_adbab67ac9_13.get()
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _roots.keep(_Vector([value_200, value_202], 2))
                            local_t2p_l3044_c0e9b8c411_203 = _roots.bind(_Cell(value_203))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_205 = _roots.keep(local_t2p_l3044_c0e9b8c411_203)
                        value_206 = value_205
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_207)
                    _stmt_stack[-1].append(value_208)
                    value_209 = value_208
                _roots.operands[0].append(value_209)
                return value_209
            except (_Return, _Thrown) as _stmt_error:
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
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_210)
                return value_210
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_13cd79e420 = False
def fn_boot_1_script_src_mjs_t2p_async_17669_17_13cd79e420(state, local_t2p_l3392_6f6c32a0a2_0, local_t2p_l3393_5dce145151_1, local_t2p_l3394_baffc59724_2, local_t2p_l3395_8038c18e66_3, local_t2p_l3396_14d7c2dad8_4, local_t2p_l3397_1473bcac19_5, local_t2p_l3398_792d8bd1de_6, local_t2p_l3399_1233cb1172_7, local_t2p_l3400_32e76cf25c_8, local_t2p_l3401_8f31919b13_9, local_t2p_l3402_2ace61ff1a_10, local_t2p_l3403_788eb3bf76_11, local_t2p_l3404_2dad1aeb62_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17669_17_13cd79e420"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_13cd79e420, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_13cd79e420:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_13cd79e420 = True
    with state._heap.frame(state, (local_t2p_l3392_6f6c32a0a2_0, local_t2p_l3393_5dce145151_1, local_t2p_l3394_baffc59724_2, local_t2p_l3395_8038c18e66_3, local_t2p_l3396_14d7c2dad8_4, local_t2p_l3397_1473bcac19_5, local_t2p_l3398_792d8bd1de_6, local_t2p_l3399_1233cb1172_7, local_t2p_l3400_32e76cf25c_8, local_t2p_l3401_8f31919b13_9, local_t2p_l3402_2ace61ff1a_10, local_t2p_l3403_788eb3bf76_11, local_t2p_l3404_2dad1aeb62_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3404_2dad1aeb62_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3392_6f6c32a0a2_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3393_5dce145151_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3394_baffc59724_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3395_8038c18e66_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3396_14d7c2dad8_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3397_1473bcac19_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3398_792d8bd1de_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3399_1233cb1172_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3400_32e76cf25c_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3401_8f31919b13_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3402_2ace61ff1a_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3403_788eb3bf76_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17669_17_3fa8579ab9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture4.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture5.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture6.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture7.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture8.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture9.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture10.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture11.get()
                        value_64 = _Cell(value_63)
                        return value_40(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17669_17_3fa8579ab9, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17669_17_3fa8579ab9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_65 = _roots.keep(value_40(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_66)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_85772f2fa0 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_18_85772f2fa0(state, local_t2p_l3642_382eb4bc2c_0, local_t2p_l3643_507f0858b8_1, local_t2p_l3644_6c97c1463e_2, local_t2p_l3645_6f77e07672_3, local_t2p_l3646_44624b2281_4, local_t2p_l3647_1bed75e947_5, local_t2p_l3648_a174e131e7_6, local_t2p_l3649_ec9a710ef4_7, local_t2p_l3650_c51fcd0a87_8, local_t2p_l3651_f4f1aec9b2_9, local_t2p_l3652_5680101a34_10, local_t2p_l3653_2b8f7e346e_11, local_t2p_l3654_2f1269a62e_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_18_85772f2fa0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_85772f2fa0, unit_3d0c4d3b503e, unit_757fa30fdc3a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_85772f2fa0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_85772f2fa0 = True
    with state._heap.frame(state, (local_t2p_l3642_382eb4bc2c_0, local_t2p_l3643_507f0858b8_1, local_t2p_l3644_6c97c1463e_2, local_t2p_l3645_6f77e07672_3, local_t2p_l3646_44624b2281_4, local_t2p_l3647_1bed75e947_5, local_t2p_l3648_a174e131e7_6, local_t2p_l3649_ec9a710ef4_7, local_t2p_l3650_c51fcd0a87_8, local_t2p_l3651_f4f1aec9b2_9, local_t2p_l3652_5680101a34_10, local_t2p_l3653_2b8f7e346e_11, local_t2p_l3654_2f1269a62e_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3654_2f1269a62e_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Error")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = "client-modules: "
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l3654_2f1269a62e_12.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("id_17857")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = " import failed (see console)"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_22, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _roots.keep(_Vector([value_36], 1))
                        local_t2p_l3655_68ca2845a2_37 = _roots.bind(_Cell(value_37))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l3655_68ca2845a2_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_19, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l3654_2f1269a62e_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l3642_382eb4bc2c_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l3643_507f0858b8_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l3644_6c97c1463e_2.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l3645_6f77e07672_3.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l3646_44624b2281_4.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l3647_1bed75e947_5.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3648_a174e131e7_6.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l3649_ec9a710ef4_7.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l3650_c51fcd0a87_8.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3651_f4f1aec9b2_9.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3652_5680101a34_10.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3653_2b8f7e346e_11.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17843_18_47d950ef1e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture1.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture2.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture3.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture4.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture5.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture6.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture7.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture8.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture9.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture10.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture11.get()
                        value_95 = _Cell(value_94)
                        return value_71(value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17843_18_47d950ef1e, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17843_18_47d950ef1e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_96 = _roots.keep(value_71(value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_cdf6edee07 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_18_cdf6edee07(state, local_t2p_l3669_28d9a25999_0, local_t2p_l3670_662bef432c_1, local_t2p_l3671_de64281709_2, local_t2p_l3672_feb43a1c7b_3, local_t2p_l3673_2db817e351_4, local_t2p_l3674_1a2dc82137_5, local_t2p_l3675_fade0ef370_6, local_t2p_l3676_b0de08b962_7, local_t2p_l3677_cc2af31005_8, local_t2p_l3678_ef54f503e0_9, local_t2p_l3679_fe9c90829c_10, local_t2p_l3680_bf2fc2cf3b_11, local_t2p_l3681_bc52da312e_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_18_cdf6edee07"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_cdf6edee07, unit_232313f05355, unit_2a1fc5025fbf, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_cdf6edee07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_cdf6edee07 = True
    with state._heap.frame(state, (local_t2p_l3669_28d9a25999_0, local_t2p_l3670_662bef432c_1, local_t2p_l3671_de64281709_2, local_t2p_l3672_feb43a1c7b_3, local_t2p_l3673_2db817e351_4, local_t2p_l3674_1a2dc82137_5, local_t2p_l3675_fade0ef370_6, local_t2p_l3676_b0de08b962_7, local_t2p_l3677_cc2af31005_8, local_t2p_l3678_ef54f503e0_9, local_t2p_l3679_fe9c90829c_10, local_t2p_l3680_bf2fc2cf3b_11, local_t2p_l3681_bc52da312e_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3681_bc52da312e_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3681_bc52da312e_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("entry_17851")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("fiber")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = 0.0
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_26)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_23, value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l3681_bc52da312e_12.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3669_28d9a25999_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3670_662bef432c_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3671_de64281709_2.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3672_feb43a1c7b_3.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3673_2db817e351_4.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3674_1a2dc82137_5.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l3675_fade0ef370_6.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l3676_b0de08b962_7.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l3677_cc2af31005_8.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l3678_ef54f503e0_9.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l3679_fe9c90829c_10.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l3680_bf2fc2cf3b_11.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17843_18_3664c25521(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture2.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture3.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture4.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture5.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture6.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture7.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture8.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture9.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture10.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture11.get()
                        value_84 = _Cell(value_83)
                        return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17843_18_3664c25521, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17843_18_3664c25521), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_85 = _roots.keep(value_60(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_86)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_36541d182a = False
def fn_boot_1_script_src_mjs_t2p_async_17843_17_36541d182a(state, local_t2p_l3947_3bdba7f0fb_0, local_t2p_l3948_6ebfd61db1_1, local_t2p_l3949_d2d2cf3860_2, local_t2p_l3950_97c0fce270_3, local_t2p_l3951_5c02dfc732_4, local_t2p_l3952_1bfecdb59d_5, local_t2p_l3953_56a970fccb_6, local_t2p_l3954_edf888695b_7, local_t2p_l3955_8a8e7a6926_8, local_t2p_l3956_267d56f0a1_9, local_t2p_l3957_33d20604dc_10, local_t2p_l3958_6094eb2180_11, local_t2p_l3959_19b7942f9d_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_17_36541d182a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_36541d182a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_dc70437d8a30, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_36541d182a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_36541d182a = True
    with state._heap.frame(state, (local_t2p_l3947_3bdba7f0fb_0, local_t2p_l3948_6ebfd61db1_1, local_t2p_l3949_d2d2cf3860_2, local_t2p_l3950_97c0fce270_3, local_t2p_l3951_5c02dfc732_4, local_t2p_l3952_1bfecdb59d_5, local_t2p_l3953_56a970fccb_6, local_t2p_l3954_edf888695b_7, local_t2p_l3955_8a8e7a6926_8, local_t2p_l3956_267d56f0a1_9, local_t2p_l3957_33d20604dc_10, local_t2p_l3958_6094eb2180_11, local_t2p_l3959_19b7942f9d_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3959_19b7942f9d_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l3959_19b7942f9d_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3960_972edace4e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3960_972edace4e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l3960_972edace4e_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "current"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3961_f2dc350e73_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3961_f2dc350e73_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3960_972edace4e_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3961_f2dc350e73_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l3962_492dc2e43c_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l3962_492dc2e43c_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l3962_492dc2e43c_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l3960_972edace4e_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l3961_f2dc350e73_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l3959_19b7942f9d_12.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("generation_17864")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l3963_092daa4553_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l3963_092daa4553_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                value_53 = not (value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l3959_19b7942f9d_12.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l3947_3bdba7f0fb_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l3948_6ebfd61db1_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l3949_d2d2cf3860_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l3950_97c0fce270_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l3951_5c02dfc732_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l3952_1bfecdb59d_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l3953_56a970fccb_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l3954_edf888695b_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l3955_8a8e7a6926_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l3956_267d56f0a1_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l3957_33d20604dc_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l3958_6094eb2180_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17843_17_a6fa09396a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture1.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture2.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture3.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture4.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture5.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture6.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture7.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture8.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture9.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture10.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture11.get()
                        value_108 = _Cell(value_107)
                        return value_84(value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17843_17_a6fa09396a, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17843_17_a6fa09396a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_109 = _roots.keep(value_84(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_110)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4(state, local_t2p_l4387_a1246c13e4_0, local_t2p_l4388_72065f51d2_1, local_t2p_l4389_9358db11ee_2, local_t2p_l4390_a44832fefc_3, local_t2p_l4391_4cd8ebd8c6_4, local_t2p_l4392_eac7993259_5, local_t2p_l4393_24c99acb13_6, local_t2p_l4394_59d64e4a19_7, local_t2p_l4395_dfd8ef36df_8, local_t2p_l4396_912d7539aa_9, local_t2p_l4397_fa1a301610_10, local_t2p_l4398_d58d484934_11, local_t2p_l4399_5040843cd2_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4, unit_2f7e39581062, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4 = True
    with state._heap.frame(state, (local_t2p_l4387_a1246c13e4_0, local_t2p_l4388_72065f51d2_1, local_t2p_l4389_9358db11ee_2, local_t2p_l4390_a44832fefc_3, local_t2p_l4391_4cd8ebd8c6_4, local_t2p_l4392_eac7993259_5, local_t2p_l4393_24c99acb13_6, local_t2p_l4394_59d64e4a19_7, local_t2p_l4395_dfd8ef36df_8, local_t2p_l4396_912d7539aa_9, local_t2p_l4397_fa1a301610_10, local_t2p_l4398_d58d484934_11, local_t2p_l4399_5040843cd2_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4399_5040843cd2_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4399_5040843cd2_12.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l4387_a1246c13e4_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l4388_72065f51d2_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l4389_9358db11ee_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l4390_a44832fefc_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l4391_4cd8ebd8c6_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l4392_eac7993259_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l4393_24c99acb13_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l4394_59d64e4a19_7.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l4395_dfd8ef36df_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l4396_912d7539aa_9.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l4397_fa1a301610_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l4398_d58d484934_11.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18357_19_58a5020351(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture3.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture4.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture5.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture6.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture7.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture8.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture9.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture10.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture11.get()
                                value_69 = _Cell(value_68)
                                return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18357_19_58a5020351, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18357_19_58a5020351), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_70 = _roots.keep(value_45(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l4399_5040843cd2_12.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l4387_a1246c13e4_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l4388_72065f51d2_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l4389_9358db11ee_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l4390_a44832fefc_3.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l4391_4cd8ebd8c6_4.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l4392_eac7993259_5.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l4393_24c99acb13_6.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l4394_59d64e4a19_7.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l4395_dfd8ef36df_8.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l4396_912d7539aa_9.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l4397_fa1a301610_10.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l4398_d58d484934_11.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_583d8778f0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _Cell(value_102)
                                value_104 = capture2.get()
                                value_105 = _Cell(value_104)
                                value_106 = capture3.get()
                                value_107 = _Cell(value_106)
                                value_108 = capture4.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture5.get()
                                value_111 = _Cell(value_110)
                                value_112 = capture6.get()
                                value_113 = _Cell(value_112)
                                value_114 = capture7.get()
                                value_115 = _Cell(value_114)
                                value_116 = capture8.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture9.get()
                                value_119 = _Cell(value_118)
                                value_120 = capture10.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture11.get()
                                value_123 = _Cell(value_122)
                                return value_99(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_583d8778f0, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_583d8778f0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_124 = _roots.keep(value_99(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_74, value_125)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_250efb316d = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_250efb316d(state, local_t2p_l4703_66d62d2c65_0, local_t2p_l4704_45787fd018_1, local_t2p_l4705_25659c8af0_2, local_t2p_l4706_d26c4d80d5_3, local_t2p_l4707_7b5755b1f8_4, local_t2p_l4708_4888775b1f_5, local_t2p_l4709_03d0440eea_6, local_t2p_l4710_fa9a7e8de7_7, local_t2p_l4711_05f245f3ff_8, local_t2p_l4712_e52cbd9c50_9, local_t2p_l4713_ac9138a00d_10, local_t2p_l4714_118e3aa40c_11, local_t2p_l4715_7f044388d8_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_250efb316d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_250efb316d, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_250efb316d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_250efb316d = True
    with state._heap.frame(state, (local_t2p_l4703_66d62d2c65_0, local_t2p_l4704_45787fd018_1, local_t2p_l4705_25659c8af0_2, local_t2p_l4706_d26c4d80d5_3, local_t2p_l4707_7b5755b1f8_4, local_t2p_l4708_4888775b1f_5, local_t2p_l4709_03d0440eea_6, local_t2p_l4710_fa9a7e8de7_7, local_t2p_l4711_05f245f3ff_8, local_t2p_l4712_e52cbd9c50_9, local_t2p_l4713_ac9138a00d_10, local_t2p_l4714_118e3aa40c_11, local_t2p_l4715_7f044388d8_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4715_7f044388d8_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4715_7f044388d8_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4703_66d62d2c65_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4704_45787fd018_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4705_25659c8af0_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4706_d26c4d80d5_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4707_7b5755b1f8_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4708_4888775b1f_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4709_03d0440eea_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4710_fa9a7e8de7_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4711_05f245f3ff_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4712_e52cbd9c50_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4713_ac9138a00d_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4714_118e3aa40c_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_9108f8a276(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture9.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture10.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_9108f8a276, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_9108f8a276), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cdb491f1a9 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_cdb491f1a9(state, local_t2p_l5041_c2e912a596_0, local_t2p_l5042_c6fa46c8cc_1, local_t2p_l5043_ee0e7f8d26_2, local_t2p_l5044_bbc23d999e_3, local_t2p_l5045_074f275d3f_4, local_t2p_l5046_022bff1df2_5, local_t2p_l5047_9d5dd1035d_6, local_t2p_l5048_21cd978113_7, local_t2p_l5049_454e55d01d_8, local_t2p_l5050_1b1cd98dec_9, local_t2p_l5051_f4c33507dc_10, local_t2p_l5052_d84e772844_11, local_t2p_l5053_ea8ae35086_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_cdb491f1a9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cdb491f1a9, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cdb491f1a9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cdb491f1a9 = True
    with state._heap.frame(state, (local_t2p_l5041_c2e912a596_0, local_t2p_l5042_c6fa46c8cc_1, local_t2p_l5043_ee0e7f8d26_2, local_t2p_l5044_bbc23d999e_3, local_t2p_l5045_074f275d3f_4, local_t2p_l5046_022bff1df2_5, local_t2p_l5047_9d5dd1035d_6, local_t2p_l5048_21cd978113_7, local_t2p_l5049_454e55d01d_8, local_t2p_l5050_1b1cd98dec_9, local_t2p_l5051_f4c33507dc_10, local_t2p_l5052_d84e772844_11, local_t2p_l5053_ea8ae35086_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5053_ea8ae35086_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5053_ea8ae35086_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5041_c2e912a596_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5042_c6fa46c8cc_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5043_ee0e7f8d26_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5044_bbc23d999e_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5045_074f275d3f_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5046_022bff1df2_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5047_9d5dd1035d_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5048_21cd978113_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5049_454e55d01d_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5050_1b1cd98dec_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5051_f4c33507dc_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5052_d84e772844_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture9.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture10.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cddfc981f8 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_cddfc981f8(state, local_t2p_l5114_ab114b2219_0, local_t2p_l5115_5a6b861f4d_1, local_t2p_l5116_5f7f03c124_2, local_t2p_l5117_2a07da5e21_3, local_t2p_l5118_dd1d7919ea_4, local_t2p_l5119_2489c7a614_5, local_t2p_l5120_13718f2fa0_6, local_t2p_l5121_b1fec94539_7, local_t2p_l5122_a4baffda4e_8, local_t2p_l5123_15171601e6_9, local_t2p_l5124_177bda7da7_10, local_t2p_l5125_dd178df534_11, local_t2p_l5126_347077fd7e_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_cddfc981f8"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cddfc981f8, unit_232313f05355, unit_757fa30fdc3a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cddfc981f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_cddfc981f8 = True
    with state._heap.frame(state, (local_t2p_l5114_ab114b2219_0, local_t2p_l5115_5a6b861f4d_1, local_t2p_l5116_5f7f03c124_2, local_t2p_l5117_2a07da5e21_3, local_t2p_l5118_dd1d7919ea_4, local_t2p_l5119_2489c7a614_5, local_t2p_l5120_13718f2fa0_6, local_t2p_l5121_b1fec94539_7, local_t2p_l5122_a4baffda4e_8, local_t2p_l5123_15171601e6_9, local_t2p_l5124_177bda7da7_10, local_t2p_l5125_dd178df534_11, local_t2p_l5126_347077fd7e_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5126_347077fd7e_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5126_347077fd7e_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("entry_19024")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("fiber")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("state")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5124_177bda7da7_10.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l5126_347077fd7e_12.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5114_ab114b2219_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5115_5a6b861f4d_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5116_5f7f03c124_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5117_2a07da5e21_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5118_dd1d7919ea_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l5119_2489c7a614_5.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l5120_13718f2fa0_6.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l5121_b1fec94539_7.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l5122_a4baffda4e_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l5123_15171601e6_9.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l5124_177bda7da7_10.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5125_dd178df534_11.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                def value_62(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18357_19_46d60f1b85(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_63 = capture0.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture1.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture3.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture4.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture5.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture6.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture7.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture8.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture9.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture10.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture11.get()
                        value_86 = _Cell(value_85)
                        return value_62(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18357_19_46d60f1b85, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18357_19_46d60f1b85), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_87 = _roots.keep(value_62(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61))
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_88)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dbf1055887 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_dbf1055887(state, local_t2p_l5183_cda5a57b8d_0, local_t2p_l5184_68b45f0c4e_1, local_t2p_l5185_9d802cc9cc_2, local_t2p_l5186_dd601defa0_3, local_t2p_l5187_4c43c2e9f6_4, local_t2p_l5188_b5522cb2a4_5, local_t2p_l5189_b7c0a8377b_6, local_t2p_l5190_75ced579d7_7, local_t2p_l5191_45c51287ae_8, local_t2p_l5192_2265e7dc08_9, local_t2p_l5193_097f94a213_10, local_t2p_l5194_04c2813cac_11, local_t2p_l5195_52fcca51ff_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_dbf1055887"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dbf1055887, unit_06e791b0c2d8, unit_58ae29564c0d, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dbf1055887:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dbf1055887 = True
    with state._heap.frame(state, (local_t2p_l5183_cda5a57b8d_0, local_t2p_l5184_68b45f0c4e_1, local_t2p_l5185_9d802cc9cc_2, local_t2p_l5186_dd601defa0_3, local_t2p_l5187_4c43c2e9f6_4, local_t2p_l5188_b5522cb2a4_5, local_t2p_l5189_b7c0a8377b_6, local_t2p_l5190_75ced579d7_7, local_t2p_l5191_45c51287ae_8, local_t2p_l5192_2265e7dc08_9, local_t2p_l5193_097f94a213_10, local_t2p_l5194_04c2813cac_11, local_t2p_l5195_52fcca51ff_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5195_52fcca51ff_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5195_52fcca51ff_12.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5183_cda5a57b8d_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5184_68b45f0c4e_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l5185_9d802cc9cc_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l5186_dd601defa0_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5187_4c43c2e9f6_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l5188_b5522cb2a4_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5189_b7c0a8377b_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l5190_75ced579d7_7.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l5191_45c51287ae_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l5192_2265e7dc08_9.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l5193_097f94a213_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5194_04c2813cac_11.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_0fb51187ec(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture3.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture4.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture5.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture6.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture7.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture8.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture9.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture10.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture11.get()
                                value_69 = _Cell(value_68)
                                return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_0fb51187ec, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_0fb51187ec), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_70 = _roots.keep(value_45(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l5195_52fcca51ff_12.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l5183_cda5a57b8d_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l5184_68b45f0c4e_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l5185_9d802cc9cc_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l5186_dd601defa0_3.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l5187_4c43c2e9f6_4.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l5188_b5522cb2a4_5.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l5189_b7c0a8377b_6.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l5190_75ced579d7_7.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l5191_45c51287ae_8.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l5192_2265e7dc08_9.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l5193_097f94a213_10.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l5194_04c2813cac_11.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_18357_19_18bdfb7e21(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _Cell(value_102)
                                value_104 = capture2.get()
                                value_105 = _Cell(value_104)
                                value_106 = capture3.get()
                                value_107 = _Cell(value_106)
                                value_108 = capture4.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture5.get()
                                value_111 = _Cell(value_110)
                                value_112 = capture6.get()
                                value_113 = _Cell(value_112)
                                value_114 = capture7.get()
                                value_115 = _Cell(value_114)
                                value_116 = capture8.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture9.get()
                                value_119 = _Cell(value_118)
                                value_120 = capture10.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture11.get()
                                value_123 = _Cell(value_122)
                                return value_99(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123)
                            return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_18357_19_18bdfb7e21, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_18357_19_18bdfb7e21), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_124 = _roots.keep(value_99(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_74, value_125)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22(state, local_t2p_l5278_658de29572_0, local_t2p_l5279_8a30aedec1_1, local_t2p_l5280_d3a5c9bd4f_2, local_t2p_l5281_529975b304_3, local_t2p_l5282_e87ef29460_4, local_t2p_l5283_4d58a8b4d8_5, local_t2p_l5284_1143a88f1b_6, local_t2p_l5285_0e08195aa3_7, local_t2p_l5286_b876ed0145_8, local_t2p_l5287_7142f895bb_9, local_t2p_l5288_5b93ed2f57_10, local_t2p_l5289_3bcd90db5d_11, local_t2p_l5290_6ee865f4fc_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22, unit_8312887ac02f, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22 = True
    with state._heap.frame(state, (local_t2p_l5278_658de29572_0, local_t2p_l5279_8a30aedec1_1, local_t2p_l5280_d3a5c9bd4f_2, local_t2p_l5281_529975b304_3, local_t2p_l5282_e87ef29460_4, local_t2p_l5283_4d58a8b4d8_5, local_t2p_l5284_1143a88f1b_6, local_t2p_l5285_0e08195aa3_7, local_t2p_l5286_b876ed0145_8, local_t2p_l5287_7142f895bb_9, local_t2p_l5288_5b93ed2f57_10, local_t2p_l5289_3bcd90db5d_11, local_t2p_l5290_6ee865f4fc_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5290_6ee865f4fc_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5290_6ee865f4fc_12.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5278_658de29572_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5279_8a30aedec1_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l5280_d3a5c9bd4f_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l5281_529975b304_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5282_e87ef29460_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l5283_4d58a8b4d8_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5284_1143a88f1b_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l5285_0e08195aa3_7.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l5286_b876ed0145_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l5287_7142f895bb_9.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l5288_5b93ed2f57_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5289_3bcd90db5d_11.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_761517b357(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture3.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture4.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture5.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture6.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture7.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture8.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture9.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture10.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture11.get()
                                value_69 = _Cell(value_68)
                                return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                            return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_761517b357, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_761517b357), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_70 = _roots.keep(value_45(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l5290_6ee865f4fc_12.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l5278_658de29572_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l5279_8a30aedec1_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l5280_d3a5c9bd4f_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l5281_529975b304_3.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l5282_e87ef29460_4.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l5283_4d58a8b4d8_5.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l5284_1143a88f1b_6.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l5285_0e08195aa3_7.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l5286_b876ed0145_8.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l5287_7142f895bb_9.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l5288_5b93ed2f57_10.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l5289_3bcd90db5d_11.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_2ce1001e5a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _Cell(value_102)
                                value_104 = capture2.get()
                                value_105 = _Cell(value_104)
                                value_106 = capture3.get()
                                value_107 = _Cell(value_106)
                                value_108 = capture4.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture5.get()
                                value_111 = _Cell(value_110)
                                value_112 = capture6.get()
                                value_113 = _Cell(value_112)
                                value_114 = capture7.get()
                                value_115 = _Cell(value_114)
                                value_116 = capture8.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture9.get()
                                value_119 = _Cell(value_118)
                                value_120 = capture10.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture11.get()
                                value_123 = _Cell(value_122)
                                return value_99(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_2ce1001e5a, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_2ce1001e5a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_124 = _roots.keep(value_99(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_74, value_125)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_1b706fda41 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_1b706fda41(state, local_t2p_l5347_dd817ad968_0, local_t2p_l5348_7156c1bea7_1, local_t2p_l5349_83377689f0_2, local_t2p_l5350_4a07e22c8c_3, local_t2p_l5351_a676dfa5e4_4, local_t2p_l5352_5ca7c58104_5, local_t2p_l5353_d39918aefa_6, local_t2p_l5354_0211d10576_7, local_t2p_l5355_532a5712cb_8, local_t2p_l5356_fb27fe4469_9, local_t2p_l5357_fd85f1ecdc_10, local_t2p_l5358_869f1b07d6_11, local_t2p_l5359_4e81b7e6ae_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_1b706fda41"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_1b706fda41, unit_06e791b0c2d8, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_1b706fda41:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_1b706fda41 = True
    with state._heap.frame(state, (local_t2p_l5347_dd817ad968_0, local_t2p_l5348_7156c1bea7_1, local_t2p_l5349_83377689f0_2, local_t2p_l5350_4a07e22c8c_3, local_t2p_l5351_a676dfa5e4_4, local_t2p_l5352_5ca7c58104_5, local_t2p_l5353_d39918aefa_6, local_t2p_l5354_0211d10576_7, local_t2p_l5355_532a5712cb_8, local_t2p_l5356_fb27fe4469_9, local_t2p_l5357_fd85f1ecdc_10, local_t2p_l5358_869f1b07d6_11, local_t2p_l5359_4e81b7e6ae_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5359_4e81b7e6ae_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l5359_4e81b7e6ae_12.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l5347_dd817ad968_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5348_7156c1bea7_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5349_83377689f0_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l5350_4a07e22c8c_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l5351_a676dfa5e4_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5352_5ca7c58104_5.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l5353_d39918aefa_6.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5354_0211d10576_7.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l5355_532a5712cb_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l5356_fb27fe4469_9.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l5357_fd85f1ecdc_10.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l5358_869f1b07d6_11.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_18_354b6d6cc7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_44 = capture0.get()
                                value_45 = _Cell(value_44)
                                value_46 = capture1.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture2.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture3.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture4.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture5.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture6.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture7.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture8.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture9.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture10.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture11.get()
                                value_67 = _Cell(value_66)
                                return value_43(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_18_354b6d6cc7, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_18_354b6d6cc7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_68 = _roots.keep(value_43(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_71 = local_t2p_l5359_4e81b7e6ae_12.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l5347_dd817ad968_0.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l5348_7156c1bea7_1.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l5349_83377689f0_2.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l5350_4a07e22c8c_3.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l5351_a676dfa5e4_4.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l5352_5ca7c58104_5.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l5353_d39918aefa_6.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l5354_0211d10576_7.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l5355_532a5712cb_8.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l5356_fb27fe4469_9.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l5357_fd85f1ecdc_10.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l5358_869f1b07d6_11.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_770b9f02fb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_98 = capture0.get()
                                value_99 = _Cell(value_98)
                                value_100 = capture1.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture2.get()
                                value_103 = _Cell(value_102)
                                value_104 = capture3.get()
                                value_105 = _Cell(value_104)
                                value_106 = capture4.get()
                                value_107 = _Cell(value_106)
                                value_108 = capture5.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture6.get()
                                value_111 = _Cell(value_110)
                                value_112 = capture7.get()
                                value_113 = _Cell(value_112)
                                value_114 = capture8.get()
                                value_115 = _Cell(value_114)
                                value_116 = capture9.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture10.get()
                                value_119 = _Cell(value_118)
                                value_120 = capture11.get()
                                value_121 = _Cell(value_120)
                                return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_770b9f02fb, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18357_19_770b9f02fb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_122 = _roots.keep(value_97(value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_72, value_123)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7c180e859f = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_7c180e859f(state, local_t2p_l5439_1dc6849a33_0, local_t2p_l5440_c195c7552d_1, local_t2p_l5441_75a18290ed_2, local_t2p_l5442_6c87799489_3, local_t2p_l5443_191b47f0f7_4, local_t2p_l5444_6ffce4990d_5, local_t2p_l5445_558274d95e_6, local_t2p_l5446_1eb4c98a24_7, local_t2p_l5447_97bca7c699_8, local_t2p_l5448_f498791492_9, local_t2p_l5449_1726031b55_10, local_t2p_l5450_680113e721_11, local_t2p_l5451_84553ad5b6_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_7c180e859f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7c180e859f, unit_8312887ac02f, unit_969820d42421, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7c180e859f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7c180e859f = True
    with state._heap.frame(state, (local_t2p_l5439_1dc6849a33_0, local_t2p_l5440_c195c7552d_1, local_t2p_l5441_75a18290ed_2, local_t2p_l5442_6c87799489_3, local_t2p_l5443_191b47f0f7_4, local_t2p_l5444_6ffce4990d_5, local_t2p_l5445_558274d95e_6, local_t2p_l5446_1eb4c98a24_7, local_t2p_l5447_97bca7c699_8, local_t2p_l5448_f498791492_9, local_t2p_l5449_1726031b55_10, local_t2p_l5450_680113e721_11, local_t2p_l5451_84553ad5b6_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5451_84553ad5b6_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5451_84553ad5b6_12.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5439_1dc6849a33_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5440_c195c7552d_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l5441_75a18290ed_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l5442_6c87799489_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5443_191b47f0f7_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l5444_6ffce4990d_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5445_558274d95e_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l5446_1eb4c98a24_7.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l5447_97bca7c699_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l5448_f498791492_9.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l5449_1726031b55_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5450_680113e721_11.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                value_52 = capture3.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture4.get()
                                value_55 = _Cell(value_54)
                                value_56 = capture5.get()
                                value_57 = _Cell(value_56)
                                value_58 = capture6.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture7.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture8.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture9.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture10.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture11.get()
                                value_69 = _Cell(value_68)
                                return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_70 = _roots.keep(value_45(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l5451_84553ad5b6_12.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l5439_1dc6849a33_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l5440_c195c7552d_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l5441_75a18290ed_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l5442_6c87799489_3.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l5443_191b47f0f7_4.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l5444_6ffce4990d_5.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l5445_558274d95e_6.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l5446_1eb4c98a24_7.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l5447_97bca7c699_8.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l5448_f498791492_9.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l5449_1726031b55_10.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l5450_680113e721_11.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_691ca072ec(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _Cell(value_102)
                                value_104 = capture2.get()
                                value_105 = _Cell(value_104)
                                value_106 = capture3.get()
                                value_107 = _Cell(value_106)
                                value_108 = capture4.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture5.get()
                                value_111 = _Cell(value_110)
                                value_112 = capture6.get()
                                value_113 = _Cell(value_112)
                                value_114 = capture7.get()
                                value_115 = _Cell(value_114)
                                value_116 = capture8.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture9.get()
                                value_119 = _Cell(value_118)
                                value_120 = capture10.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture11.get()
                                value_123 = _Cell(value_122)
                                return value_99(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123)
                            return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_691ca072ec, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_691ca072ec), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_124 = _roots.keep(value_99(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_74, value_125)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_cbb316dec5 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_cbb316dec5(state, local_t2p_l5602_69bafbb84b_0, local_t2p_l5603_f731619a85_1, local_t2p_l5604_c6f9d2153c_2, local_t2p_l5605_b5b9f2ee9f_3, local_t2p_l5606_b038060257_4, local_t2p_l5607_d7b0874072_5, local_t2p_l5608_d1fc79620a_6, local_t2p_l5609_ea6ae5abbb_7, local_t2p_l5610_5272bb3c2c_8, local_t2p_l5611_49a5b0dda6_9, local_t2p_l5612_38795a7568_10, local_t2p_l5613_db2f3245c6_11, local_t2p_l5614_1ccedaedf0_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_cbb316dec5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_cbb316dec5, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_cbb316dec5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_cbb316dec5 = True
    with state._heap.frame(state, (local_t2p_l5602_69bafbb84b_0, local_t2p_l5603_f731619a85_1, local_t2p_l5604_c6f9d2153c_2, local_t2p_l5605_b5b9f2ee9f_3, local_t2p_l5606_b038060257_4, local_t2p_l5607_d7b0874072_5, local_t2p_l5608_d1fc79620a_6, local_t2p_l5609_ea6ae5abbb_7, local_t2p_l5610_5272bb3c2c_8, local_t2p_l5611_49a5b0dda6_9, local_t2p_l5612_38795a7568_10, local_t2p_l5613_db2f3245c6_11, local_t2p_l5614_1ccedaedf0_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5614_1ccedaedf0_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("entry_18723")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5614_1ccedaedf0_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l5614_1ccedaedf0_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5602_69bafbb84b_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5603_f731619a85_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5604_c6f9d2153c_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5605_b5b9f2ee9f_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5606_b038060257_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5607_d7b0874072_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5608_d1fc79620a_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5609_ea6ae5abbb_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5610_5272bb3c2c_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5611_49a5b0dda6_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5612_38795a7568_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5613_db2f3245c6_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_18_920e91c04e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_18_920e91c04e, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_18357_18_920e91c04e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_24b185a888 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_24b185a888(state, local_t2p_l5641_1a07891e72_0, local_t2p_l5642_ea8c25e16b_1, local_t2p_l5643_77f4449ff5_2, local_t2p_l5644_67d3088e0f_3, local_t2p_l5645_717da20079_4, local_t2p_l5646_c5da6a2028_5, local_t2p_l5647_d4e8049003_6, local_t2p_l5648_1a3bf7e755_7, local_t2p_l5649_c8b5628372_8, local_t2p_l5650_f1c59628fc_9, local_t2p_l5651_629d56bf67_10, local_t2p_l5652_7d43ce5351_11, local_t2p_l5653_dc5ecb313b_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_24b185a888"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_24b185a888, unit_75a536f41d06, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_24b185a888:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_24b185a888 = True
    with state._heap.frame(state, (local_t2p_l5641_1a07891e72_0, local_t2p_l5642_ea8c25e16b_1, local_t2p_l5643_77f4449ff5_2, local_t2p_l5644_67d3088e0f_3, local_t2p_l5645_717da20079_4, local_t2p_l5646_c5da6a2028_5, local_t2p_l5647_d4e8049003_6, local_t2p_l5648_1a3bf7e755_7, local_t2p_l5649_c8b5628372_8, local_t2p_l5650_f1c59628fc_9, local_t2p_l5651_629d56bf67_10, local_t2p_l5652_7d43ce5351_11, local_t2p_l5653_dc5ecb313b_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5653_dc5ecb313b_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5653_dc5ecb313b_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("@t2:async:18719:18729:arrayPattern")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5653_dc5ecb313b_12.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5641_1a07891e72_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5642_ea8c25e16b_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5643_77f4449ff5_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5644_67d3088e0f_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5645_717da20079_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5646_c5da6a2028_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5647_d4e8049003_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5648_1a3bf7e755_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5649_c8b5628372_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l5650_f1c59628fc_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5651_629d56bf67_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l5652_7d43ce5351_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_d493a37c9d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture3.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture4.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture5.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture6.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture7.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture8.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture9.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture10.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture11.get()
                        value_75 = _Cell(value_74)
                        return value_51(value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_d493a37c9d, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_d493a37c9d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_76 = _roots.keep(value_51(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_fb6176cf11 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_fb6176cf11(state, local_t2p_l5732_ecdcf36550_0, local_t2p_l5733_9beea4ab5b_1, local_t2p_l5734_93e510f37d_2, local_t2p_l5735_7ddc4ccea6_3, local_t2p_l5736_b6c8b1404e_4, local_t2p_l5737_0a57306929_5, local_t2p_l5738_f0dcab4d95_6, local_t2p_l5739_51adb641c6_7, local_t2p_l5740_f5dbb64aad_8, local_t2p_l5741_0337e70838_9, local_t2p_l5742_3f504e3ccd_10, local_t2p_l5743_a9cd2ae16d_11, local_t2p_l5744_ecfc73103d_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_fb6176cf11"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_fb6176cf11, unit_a1c2deaa9dde, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_fb6176cf11:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_fb6176cf11 = True
    with state._heap.frame(state, (local_t2p_l5732_ecdcf36550_0, local_t2p_l5733_9beea4ab5b_1, local_t2p_l5734_93e510f37d_2, local_t2p_l5735_7ddc4ccea6_3, local_t2p_l5736_b6c8b1404e_4, local_t2p_l5737_0a57306929_5, local_t2p_l5738_f0dcab4d95_6, local_t2p_l5739_51adb641c6_7, local_t2p_l5740_f5dbb64aad_8, local_t2p_l5741_0337e70838_9, local_t2p_l5742_3f504e3ccd_10, local_t2p_l5743_a9cd2ae16d_11, local_t2p_l5744_ecfc73103d_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5744_ecfc73103d_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5744_ecfc73103d_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("managed")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l5744_ecfc73103d_12.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5732_ecdcf36550_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5733_9beea4ab5b_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5734_93e510f37d_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5735_7ddc4ccea6_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5736_b6c8b1404e_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5737_0a57306929_5.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5738_f0dcab4d95_6.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5739_51adb641c6_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5740_f5dbb64aad_8.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5741_0337e70838_9.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5742_3f504e3ccd_10.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l5743_a9cd2ae16d_11.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_1f3f188bfa(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture3.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture4.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture5.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture6.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture7.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture8.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture9.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture10.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture11.get()
                        value_74 = _Cell(value_73)
                        return value_50(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_1f3f188bfa, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_1f3f188bfa), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_75 = _roots.keep(value_50(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49))
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_76)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_18b9072b8a = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_18b9072b8a(state, local_t2p_l5905_fbb4c8c3cf_0, local_t2p_l5906_7367b76b3d_1, local_t2p_l5907_cb42007970_2, local_t2p_l5908_b4f55f0cb3_3, local_t2p_l5909_e185e422af_4, local_t2p_l5910_ec468dd215_5, local_t2p_l5911_98d63a2d5f_6, local_t2p_l5912_944805674e_7, local_t2p_l5913_4580442697_8, local_t2p_l5914_ee19b846a3_9, local_t2p_l5915_525e8a1b77_10, local_t2p_l5916_0972da2804_11, local_t2p_l5917_399470c916_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_18b9072b8a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_18b9072b8a, unit_969820d42421, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_18b9072b8a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_18b9072b8a = True
    with state._heap.frame(state, (local_t2p_l5905_fbb4c8c3cf_0, local_t2p_l5906_7367b76b3d_1, local_t2p_l5907_cb42007970_2, local_t2p_l5908_b4f55f0cb3_3, local_t2p_l5909_e185e422af_4, local_t2p_l5910_ec468dd215_5, local_t2p_l5911_98d63a2d5f_6, local_t2p_l5912_944805674e_7, local_t2p_l5913_4580442697_8, local_t2p_l5914_ee19b846a3_9, local_t2p_l5915_525e8a1b77_10, local_t2p_l5916_0972da2804_11, local_t2p_l5917_399470c916_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5917_399470c916_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Error")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = "client-modules: entries have not started"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_22], 1)
                        local_t2p_l5918_66da9bc703_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l5918_66da9bc703_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_19, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l5917_399470c916_12.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5905_fbb4c8c3cf_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5906_7367b76b3d_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5907_cb42007970_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5908_b4f55f0cb3_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5909_e185e422af_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5910_ec468dd215_5.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l5911_98d63a2d5f_6.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5912_944805674e_7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l5913_4580442697_8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l5914_ee19b846a3_9.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l5915_525e8a1b77_10.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l5916_0972da2804_11.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture2.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture3.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture4.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture5.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture6.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture7.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture8.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture9.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture10.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture11.get()
                        value_81 = _Cell(value_80)
                        return value_57(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_82 = _roots.keep(value_57(value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_83)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b(state, local_t2p_l6027_215d7b55d4_0, local_t2p_l6028_e91cc4b31b_1, local_t2p_l6029_0ad33225ae_2, local_t2p_l6030_af92ac0fac_3, local_t2p_l6031_f937c749e4_4, local_t2p_l6032_392143a743_5, local_t2p_l6033_d3d4feccfe_6, local_t2p_l6034_8a60659975_7, local_t2p_l6035_2f5a8918e3_8, local_t2p_l6036_fe3e1793cf_9, local_t2p_l6037_31f25d20f3_10, local_t2p_l6038_b1aa795170_11, local_t2p_l6039_2b0d17b5c0_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b = True
    with state._heap.frame(state, (local_t2p_l6027_215d7b55d4_0, local_t2p_l6028_e91cc4b31b_1, local_t2p_l6029_0ad33225ae_2, local_t2p_l6030_af92ac0fac_3, local_t2p_l6031_f937c749e4_4, local_t2p_l6032_392143a743_5, local_t2p_l6033_d3d4feccfe_6, local_t2p_l6034_8a60659975_7, local_t2p_l6035_2f5a8918e3_8, local_t2p_l6036_fe3e1793cf_9, local_t2p_l6037_31f25d20f3_10, local_t2p_l6038_b1aa795170_11, local_t2p_l6039_2b0d17b5c0_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l6039_2b0d17b5c0_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("generation_18367")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6039_2b0d17b5c0_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l6039_2b0d17b5c0_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6027_215d7b55d4_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6028_e91cc4b31b_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l6029_0ad33225ae_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l6030_af92ac0fac_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l6031_f937c749e4_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l6032_392143a743_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l6033_d3d4feccfe_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l6034_8a60659975_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l6035_2f5a8918e3_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l6036_fe3e1793cf_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l6037_31f25d20f3_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l6038_b1aa795170_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_4285665126(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_4285665126, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_4285665126), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb(state, local_t2p_l6596_6e1da24ad8_0, local_t2p_l6597_bb15a0688e_1, local_t2p_l6598_7f24c9b15b_2, local_t2p_l6599_315fffee87_3, local_t2p_l6600_c3925d6da4_4, local_t2p_l6601_11b1616e90_5, local_t2p_l6602_7d6cf6ec0c_6, local_t2p_l6603_6a3c30d62e_7, local_t2p_l6604_535c4ad1ca_8, local_t2p_l6605_5e0f8fdbf0_9, local_t2p_l6606_aa83c08f5a_10, local_t2p_l6607_193a618702_11, local_t2p_l6608_19dc96d70e_12, local_t2p_l6609_caeaa03b76_13, local_t2p_l6610_9a07cbf52f_14, local_t2p_l6611_e902162309_15, local_t2p_l6612_588c408449_16, local_t2p_l6613_2aa09bbf27_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb = True
    with state._heap.frame(state, (local_t2p_l6596_6e1da24ad8_0, local_t2p_l6597_bb15a0688e_1, local_t2p_l6598_7f24c9b15b_2, local_t2p_l6599_315fffee87_3, local_t2p_l6600_c3925d6da4_4, local_t2p_l6601_11b1616e90_5, local_t2p_l6602_7d6cf6ec0c_6, local_t2p_l6603_6a3c30d62e_7, local_t2p_l6604_535c4ad1ca_8, local_t2p_l6605_5e0f8fdbf0_9, local_t2p_l6606_aa83c08f5a_10, local_t2p_l6607_193a618702_11, local_t2p_l6608_19dc96d70e_12, local_t2p_l6609_caeaa03b76_13, local_t2p_l6610_9a07cbf52f_14, local_t2p_l6611_e902162309_15, local_t2p_l6612_588c408449_16, local_t2p_l6613_2aa09bbf27_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6613_2aa09bbf27_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6596_6e1da24ad8_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6597_bb15a0688e_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6598_7f24c9b15b_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6599_315fffee87_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6600_c3925d6da4_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6601_11b1616e90_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6602_7d6cf6ec0c_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6603_6a3c30d62e_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6604_535c4ad1ca_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6605_5e0f8fdbf0_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6606_aa83c08f5a_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6607_193a618702_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6608_19dc96d70e_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6609_caeaa03b76_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6610_9a07cbf52f_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6611_e902162309_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6612_588c408449_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_genmethod_2507_68cac1f5d9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture7.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture8.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture9.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture10.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture11.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture12.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture13.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture14.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture15.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture16.get()
                        value_89 = _Cell(value_88)
                        return value_55(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_genmethod_2507_68cac1f5d9, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_genmethod_2507_68cac1f5d9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_91)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0(state, local_t2p_l6745_cbaf797fd2_0, local_t2p_l6746_6b84bc6a2c_1, local_t2p_l6747_e852400081_2, local_t2p_l6748_0351210bed_3, local_t2p_l6749_b253dce07e_4, local_t2p_l6750_6bb96d2c2e_5, local_t2p_l6751_1a5c157016_6, local_t2p_l6752_1051302985_7, local_t2p_l6753_6f8e0d3010_8, local_t2p_l6754_af8fa73282_9, local_t2p_l6755_87a33d382b_10, local_t2p_l6756_399261f4da_11, local_t2p_l6757_16540a0489_12, local_t2p_l6758_40b1ca6a92_13, local_t2p_l6759_350185bcb7_14, local_t2p_l6760_c6cb547553_15, local_t2p_l6761_541eeaee07_16, local_t2p_l6762_8059187218_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0, unit_2f7e39581062, unit_75a536f41d06, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0 = True
    with state._heap.frame(state, (local_t2p_l6745_cbaf797fd2_0, local_t2p_l6746_6b84bc6a2c_1, local_t2p_l6747_e852400081_2, local_t2p_l6748_0351210bed_3, local_t2p_l6749_b253dce07e_4, local_t2p_l6750_6bb96d2c2e_5, local_t2p_l6751_1a5c157016_6, local_t2p_l6752_1051302985_7, local_t2p_l6753_6f8e0d3010_8, local_t2p_l6754_af8fa73282_9, local_t2p_l6755_87a33d382b_10, local_t2p_l6756_399261f4da_11, local_t2p_l6757_16540a0489_12, local_t2p_l6758_40b1ca6a92_13, local_t2p_l6759_350185bcb7_14, local_t2p_l6760_c6cb547553_15, local_t2p_l6761_541eeaee07_16, local_t2p_l6762_8059187218_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6762_8059187218_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l6762_8059187218_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l6745_cbaf797fd2_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l6746_6b84bc6a2c_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6747_e852400081_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l6748_0351210bed_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l6749_b253dce07e_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l6750_6bb96d2c2e_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l6751_1a5c157016_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l6752_1051302985_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l6753_6f8e0d3010_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l6754_af8fa73282_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l6755_87a33d382b_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l6756_399261f4da_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l6757_16540a0489_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l6758_40b1ca6a92_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6759_350185bcb7_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l6760_c6cb547553_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l6761_541eeaee07_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25247_25_496d408491(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25247_25_496d408491, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25247_25_496d408491), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l6762_8059187218_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l6745_cbaf797fd2_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l6746_6b84bc6a2c_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l6747_e852400081_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l6748_0351210bed_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l6749_b253dce07e_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l6750_6bb96d2c2e_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l6751_1a5c157016_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l6752_1051302985_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l6753_6f8e0d3010_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l6754_af8fa73282_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l6755_87a33d382b_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l6756_399261f4da_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l6757_16540a0489_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l6758_40b1ca6a92_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l6759_350185bcb7_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l6760_c6cb547553_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l6761_541eeaee07_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_25247_25_4336f31408(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_25247_25_4336f31408, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_25247_25_4336f31408), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_08348929b3 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_08348929b3(state, local_t2p_l6763_dcf42ce335_0, local_t2p_l6764_3a1f07900f_1, local_t2p_l6765_aaa1a3e27d_2, local_t2p_l6766_d26d83382d_3, local_t2p_l6767_a7a73ef31f_4, local_t2p_l6768_5df949002c_5, local_t2p_l6769_604e24fbb3_6, local_t2p_l6770_7d66fa8583_7, local_t2p_l6771_e94a55f86d_8, local_t2p_l6772_306abe0742_9, local_t2p_l6773_ccdbe55ef7_10, local_t2p_l6774_7ebf8592ae_11, local_t2p_l6775_eb6e064cd6_12, local_t2p_l6776_2b77fe933d_13, local_t2p_l6777_3badb8e59a_14, local_t2p_l6778_25e1d81948_15, local_t2p_l6779_9fb235af55_16, local_t2p_l6780_64ce5467a3_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_08348929b3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_08348929b3, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_08348929b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_08348929b3 = True
    with state._heap.frame(state, (local_t2p_l6763_dcf42ce335_0, local_t2p_l6764_3a1f07900f_1, local_t2p_l6765_aaa1a3e27d_2, local_t2p_l6766_d26d83382d_3, local_t2p_l6767_a7a73ef31f_4, local_t2p_l6768_5df949002c_5, local_t2p_l6769_604e24fbb3_6, local_t2p_l6770_7d66fa8583_7, local_t2p_l6771_e94a55f86d_8, local_t2p_l6772_306abe0742_9, local_t2p_l6773_ccdbe55ef7_10, local_t2p_l6774_7ebf8592ae_11, local_t2p_l6775_eb6e064cd6_12, local_t2p_l6776_2b77fe933d_13, local_t2p_l6777_3badb8e59a_14, local_t2p_l6778_25e1d81948_15, local_t2p_l6779_9fb235af55_16, local_t2p_l6780_64ce5467a3_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6780_64ce5467a3_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6780_64ce5467a3_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("result_25402")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("status")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = "rejected"
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_28, value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l6780_64ce5467a3_17.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6763_dcf42ce335_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6764_3a1f07900f_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6765_aaa1a3e27d_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6766_d26d83382d_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6767_a7a73ef31f_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6768_5df949002c_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6769_604e24fbb3_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6770_7d66fa8583_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6771_e94a55f86d_8.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6772_306abe0742_9.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6773_ccdbe55ef7_10.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l6774_7ebf8592ae_11.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l6775_eb6e064cd6_12.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l6776_2b77fe933d_13.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l6777_3badb8e59a_14.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l6778_25e1d81948_15.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l6779_9fb235af55_16.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture2.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture3.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture4.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture5.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture6.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture7.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture8.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture9.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture10.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture11.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture12.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture13.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture14.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture15.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture16.get()
                        value_107 = _Cell(value_106)
                        return value_73(value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_25247_25_3c9facd4c0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_108 = _roots.keep(value_73(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72))
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_109)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_2_5e85c5b3c0 = False
def fn_boot_1_script_src_mjs_t2p_async_method_2_5e85c5b3c0(state, local_t2p_l7911_e39a7e2409_0, local_t2p_l7912_2fdc8c6461_1, local_t2p_l7913_f6d1d7e8ef_2, local_t2p_l7914_8819eec232_3, local_t2p_l7915_cc51c1e4b1_4, local_t2p_l7916_57c5b37271_5, local_t2p_l7917_cee87fd5d2_6, local_t2p_l7918_81b08305a5_7, local_t2p_l7919_40e920aac2_8, local_t2p_l7920_643fccc307_9, local_t2p_l7921_360c23b92b_10, local_t2p_l7922_c3181cb4d7_11, local_t2p_l7923_ca83d715b7_12, local_t2p_l7924_deac328816_13, local_t2p_l7925_ba6dc60d32_14, local_t2p_l7926_c447479ab6_15, local_t2p_l7927_5d12ddc9be_16, local_t2p_l7928_a4df47cb94_17, local_t2p_l7929_359696d6cb_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_2_5e85c5b3c0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_2_5e85c5b3c0, unit_37e901b13eb8, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_2_5e85c5b3c0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_2_5e85c5b3c0 = True
    with state._heap.frame(state, (local_t2p_l7911_e39a7e2409_0, local_t2p_l7912_2fdc8c6461_1, local_t2p_l7913_f6d1d7e8ef_2, local_t2p_l7914_8819eec232_3, local_t2p_l7915_cc51c1e4b1_4, local_t2p_l7916_57c5b37271_5, local_t2p_l7917_cee87fd5d2_6, local_t2p_l7918_81b08305a5_7, local_t2p_l7919_40e920aac2_8, local_t2p_l7920_643fccc307_9, local_t2p_l7921_360c23b92b_10, local_t2p_l7922_c3181cb4d7_11, local_t2p_l7923_ca83d715b7_12, local_t2p_l7924_deac328816_13, local_t2p_l7925_ba6dc60d32_14, local_t2p_l7926_c447479ab6_15, local_t2p_l7927_5d12ddc9be_16, local_t2p_l7928_a4df47cb94_17, local_t2p_l7929_359696d6cb_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7928_a4df47cb94_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7929_359696d6cb_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l7930_ab8a9dd858_24 = value_24
                _roots.scopes[-1].append(local_t2p_l7930_ab8a9dd858_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l7930_ab8a9dd858_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:28511:28514:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l7929_359696d6cb_18.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_29, value_30, value_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l7930_ab8a9dd858_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("row_28511")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("row")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_38, value_39, value_40, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l7930_ab8a9dd858_24
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l7911_e39a7e2409_0.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l7912_2fdc8c6461_1.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l7913_f6d1d7e8ef_2.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l7914_8819eec232_3.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l7915_cc51c1e4b1_4.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l7916_57c5b37271_5.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l7917_cee87fd5d2_6.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l7918_81b08305a5_7.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l7919_40e920aac2_8.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l7920_643fccc307_9.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l7921_360c23b92b_10.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l7922_c3181cb4d7_11.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l7923_ca83d715b7_12.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l7924_deac328816_13.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l7925_ba6dc60d32_14.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l7926_c447479ab6_15.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l7927_5d12ddc9be_16.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                                def clone():
                                    value_80 = capture0.get()
                                    value_81 = _Cell(value_80)
                                    value_82 = capture1.get()
                                    value_83 = _Cell(value_82)
                                    value_84 = capture2.get()
                                    value_85 = _Cell(value_84)
                                    value_86 = capture3.get()
                                    value_87 = _Cell(value_86)
                                    value_88 = capture4.get()
                                    value_89 = _Cell(value_88)
                                    value_90 = capture5.get()
                                    value_91 = _Cell(value_90)
                                    value_92 = capture6.get()
                                    value_93 = _Cell(value_92)
                                    value_94 = capture7.get()
                                    value_95 = _Cell(value_94)
                                    value_96 = capture8.get()
                                    value_97 = _Cell(value_96)
                                    value_98 = capture9.get()
                                    value_99 = _Cell(value_98)
                                    value_100 = capture10.get()
                                    value_101 = _Cell(value_100)
                                    value_102 = capture11.get()
                                    value_103 = _Cell(value_102)
                                    value_104 = capture12.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = capture13.get()
                                    value_107 = _Cell(value_106)
                                    value_108 = capture14.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = capture15.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = capture16.get()
                                    value_113 = _Cell(value_112)
                                    return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                                return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28504_28_2c9b6c2c56), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                            value_114 = _roots.keep(value_79(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_44, value_115)
                            _stmt_stack[-1].append(value_116)
                            raise _Return(value_116)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_27:
                        if value_27.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l7931_773f5dd822_116 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l7930_ab8a9dd858_24
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l7931_773f5dd822_116.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_119, value_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l7930_ab8a9dd858_24
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    raise _Return(value_125)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_27:
                    value_26 = value_27
                if not isinstance(value_26, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_26):
                            pass
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c = False
def fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c(state, local_t2p_l8161_e50a86ef0a_0, local_t2p_l8162_14ea660a1e_1, local_t2p_l8163_feb70e7cd7_2, local_t2p_l8164_6d1a8b9a1a_3, local_t2p_l8165_eb4362d9ac_4, local_t2p_l8166_b4a675747c_5, local_t2p_l8167_d5fe5dd530_6, local_t2p_l8168_3fcd1cf3f4_7, local_t2p_l8169_51aa225b64_8, local_t2p_l8170_c118b531de_9, local_t2p_l8171_71fcab0047_10, local_t2p_l8172_51413ed529_11, local_t2p_l8173_06491d5f19_12, local_t2p_l8174_938fcfe8f0_13, local_t2p_l8175_7588f7623b_14, local_t2p_l8176_8ff7ece96d_15, local_t2p_l8177_9adf056f4b_16, local_t2p_l8178_5e815b8438_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c, unit_232313f05355, unit_8312887ac02f, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_5f20537c0c = True
    with state._heap.frame(state, (local_t2p_l8161_e50a86ef0a_0, local_t2p_l8162_14ea660a1e_1, local_t2p_l8163_feb70e7cd7_2, local_t2p_l8164_6d1a8b9a1a_3, local_t2p_l8165_eb4362d9ac_4, local_t2p_l8166_b4a675747c_5, local_t2p_l8167_d5fe5dd530_6, local_t2p_l8168_3fcd1cf3f4_7, local_t2p_l8169_51aa225b64_8, local_t2p_l8170_c118b531de_9, local_t2p_l8171_71fcab0047_10, local_t2p_l8172_51413ed529_11, local_t2p_l8173_06491d5f19_12, local_t2p_l8174_938fcfe8f0_13, local_t2p_l8175_7588f7623b_14, local_t2p_l8176_8ff7ece96d_15, local_t2p_l8177_9adf056f4b_16, local_t2p_l8178_5e815b8438_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8178_5e815b8438_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8178_5e815b8438_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("outcome_29574")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "registered"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_28)
                        value_30 = not (value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l8179_2e339cbd8d_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l8179_2e339cbd8d_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l8179_2e339cbd8d_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                    if value_36:
                        value_38 = local_t2p_l8178_5e815b8438_17.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("fallback_29175")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        with _roots.heap.scope_context:
                            try:
                                value_43 = 0.0
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_45)
                            value_46 = value_45
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_47)
                        value_49 = not (value_48)
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_37 = value_51
                    else:
                        value_52 = local_t2p_l8179_2e339cbd8d_32
                        value_37 = value_52
                    value_53 = _roots.keep(value_37)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l8178_5e815b8438_17.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l8161_e50a86ef0a_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l8162_14ea660a1e_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l8163_feb70e7cd7_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l8164_6d1a8b9a1a_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l8165_eb4362d9ac_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l8166_b4a675747c_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l8167_d5fe5dd530_6.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l8168_3fcd1cf3f4_7.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l8169_51aa225b64_8.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l8170_c118b531de_9.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8171_71fcab0047_10.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l8172_51413ed529_11.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l8173_06491d5f19_12.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l8174_938fcfe8f0_13.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l8175_7588f7623b_14.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l8176_8ff7ece96d_15.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l8177_9adf056f4b_16.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_28846_30_f36aae6b6f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture1.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture3.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture4.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture5.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture6.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture7.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture8.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture9.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture10.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture11.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture12.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture13.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture14.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture15.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture16.get()
                        value_126 = _Cell(value_125)
                        return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_28846_30_f36aae6b6f, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_28846_30_f36aae6b6f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_127 = _roots.keep(value_92(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_128)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_4346f855c1 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_30_4346f855c1(state, local_t2p_l8379_ded0de934d_0, local_t2p_l8380_ca2d90a2a3_1, local_t2p_l8381_b9bb0d1dd1_2, local_t2p_l8382_859bb20f4e_3, local_t2p_l8383_b5767193aa_4, local_t2p_l8384_cbbedd5755_5, local_t2p_l8385_97d4f7a1a0_6, local_t2p_l8386_06de23aa21_7, local_t2p_l8387_76a899c2bb_8, local_t2p_l8388_f738b01682_9, local_t2p_l8389_16bcf5d55d_10, local_t2p_l8390_2d85e9ca42_11, local_t2p_l8391_0a439cb3e1_12, local_t2p_l8392_4045286c77_13, local_t2p_l8393_7c48009fe9_14, local_t2p_l8394_0553b0854d_15, local_t2p_l8395_a499a1c8a5_16, local_t2p_l8396_70242267e0_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_30_4346f855c1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_4346f855c1, unit_232313f05355, unit_58ae29564c0d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_4346f855c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_4346f855c1 = True
    with state._heap.frame(state, (local_t2p_l8379_ded0de934d_0, local_t2p_l8380_ca2d90a2a3_1, local_t2p_l8381_b9bb0d1dd1_2, local_t2p_l8382_859bb20f4e_3, local_t2p_l8383_b5767193aa_4, local_t2p_l8384_cbbedd5755_5, local_t2p_l8385_97d4f7a1a0_6, local_t2p_l8386_06de23aa21_7, local_t2p_l8387_76a899c2bb_8, local_t2p_l8388_f738b01682_9, local_t2p_l8389_16bcf5d55d_10, local_t2p_l8390_2d85e9ca42_11, local_t2p_l8391_0a439cb3e1_12, local_t2p_l8392_4045286c77_13, local_t2p_l8393_7c48009fe9_14, local_t2p_l8394_0553b0854d_15, local_t2p_l8395_a499a1c8a5_16, local_t2p_l8396_70242267e0_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8396_70242267e0_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8396_70242267e0_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("attempt_29260")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l8396_70242267e0_17.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("preferred_29131")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _roots.keep(_Vector([value_32], 1))
                        local_t2p_l8397_c2db23f11c_33 = _roots.bind(_Cell(value_33))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l8397_c2db23f11c_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("attempt")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l8396_70242267e0_17.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8379_ded0de934d_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8380_ca2d90a2a3_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8381_b9bb0d1dd1_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8382_859bb20f4e_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8383_b5767193aa_4.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8384_cbbedd5755_5.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8385_97d4f7a1a0_6.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8386_06de23aa21_7.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8387_76a899c2bb_8.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8388_f738b01682_9.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8389_16bcf5d55d_10.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l8390_2d85e9ca42_11.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l8391_0a439cb3e1_12.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l8392_4045286c77_13.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l8393_7c48009fe9_14.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l8394_0553b0854d_15.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l8395_a499a1c8a5_16.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28846_30_05f4ea7fd0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_80 = capture0.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture1.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture2.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture3.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture4.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture5.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture6.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture7.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture8.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture9.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture10.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture11.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture12.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture13.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture14.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture15.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture16.get()
                        value_113 = _Cell(value_112)
                        return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28846_30_05f4ea7fd0, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28846_30_05f4ea7fd0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_114 = _roots.keep(value_79(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_115)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712(state, local_t2p_l8526_d1b257e8cf_0, local_t2p_l8527_a31d3d5c56_1, local_t2p_l8528_e1ec2b8bc4_2, local_t2p_l8529_592c5d5770_3, local_t2p_l8530_fdd5bf1bba_4, local_t2p_l8531_d4bf2c92f6_5, local_t2p_l8532_cb25bd3552_6, local_t2p_l8533_398584875b_7, local_t2p_l8534_4e021badc9_8, local_t2p_l8535_d87360946a_9, local_t2p_l8536_934b69e37e_10, local_t2p_l8537_3d3a7acf51_11, local_t2p_l8538_37de640bc0_12, local_t2p_l8539_9b22c7a542_13, local_t2p_l8540_1ca609cbf3_14, local_t2p_l8541_8ae9e60167_15, local_t2p_l8542_54f35f6e6c_16, local_t2p_l8543_2d45bc8b64_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712, unit_232313f05355, unit_35b2ee1751ba, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712 = True
    with state._heap.frame(state, (local_t2p_l8526_d1b257e8cf_0, local_t2p_l8527_a31d3d5c56_1, local_t2p_l8528_e1ec2b8bc4_2, local_t2p_l8529_592c5d5770_3, local_t2p_l8530_fdd5bf1bba_4, local_t2p_l8531_d4bf2c92f6_5, local_t2p_l8532_cb25bd3552_6, local_t2p_l8533_398584875b_7, local_t2p_l8534_4e021badc9_8, local_t2p_l8535_d87360946a_9, local_t2p_l8536_934b69e37e_10, local_t2p_l8537_3d3a7acf51_11, local_t2p_l8538_37de640bc0_12, local_t2p_l8539_9b22c7a542_13, local_t2p_l8540_1ca609cbf3_14, local_t2p_l8541_8ae9e60167_15, local_t2p_l8542_54f35f6e6c_16, local_t2p_l8543_2d45bc8b64_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8543_2d45bc8b64_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8543_2d45bc8b64_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("fallback_29175")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = 0.0
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_28)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_30)
                        value_32 = not (value_31)
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l8544_87c517df1c_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l8544_87c517df1c_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l8544_87c517df1c_34
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                    if value_38:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l8543_2d45bc8b64_17.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("executedBundleUrls")
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l8545_201e447824_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l8545_201e447824_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l8545_201e447824_45
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = "has"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l8546_d21a5049cb_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l8546_d21a5049cb_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l8545_201e447824_45
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l8546_d21a5049cb_52
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                                _stmt_stack[-1].append(value_58)
                                local_t2p_l8547_e62251bdf6_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l8547_e62251bdf6_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = local_t2p_l8547_e62251bdf6_58
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l8545_201e447824_45
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l8546_d21a5049cb_52
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l8543_2d45bc8b64_17.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("preferred_29131")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_67, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _roots.keep(_Vector([value_70], 1))
                                    local_t2p_l8548_43a19f3b16_71 = _roots.bind(_Cell(value_71))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = _roots.keep(local_t2p_l8548_43a19f3b16_71)
                                value_74 = value_73
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = value_76
                        value_39 = value_77
                    else:
                        value_78 = local_t2p_l8544_87c517df1c_34
                        value_39 = value_78
                    value_79 = _roots.keep(value_39)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l8543_2d45bc8b64_17.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l8526_d1b257e8cf_0.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l8527_a31d3d5c56_1.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l8528_e1ec2b8bc4_2.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l8529_592c5d5770_3.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l8530_fdd5bf1bba_4.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l8531_d4bf2c92f6_5.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l8532_cb25bd3552_6.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l8533_398584875b_7.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l8534_4e021badc9_8.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l8535_d87360946a_9.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l8536_934b69e37e_10.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l8537_3d3a7acf51_11.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l8538_37de640bc0_12.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l8539_9b22c7a542_13.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l8540_1ca609cbf3_14.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l8541_8ae9e60167_15.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l8542_54f35f6e6c_16.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                def value_118(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_a27615d359(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_119 = capture0.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture1.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture2.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture3.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture4.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture5.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture6.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture7.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture8.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture9.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture10.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture11.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture12.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture13.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture14.get()
                        value_148 = _Cell(value_147)
                        value_149 = capture15.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture16.get()
                        value_152 = _Cell(value_151)
                        return value_118(value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_a27615d359, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_a27615d359), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_153 = _roots.keep(value_118(value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117))
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_83, value_154)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_88b7c08130 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_88b7c08130(state, local_t2p_l8567_1acd070a8d_0, local_t2p_l8568_5ea1dd7375_1, local_t2p_l8569_06b65a6fb8_2, local_t2p_l8570_d899d3d216_3, local_t2p_l8571_0ab84e22be_4, local_t2p_l8572_12fd8b0181_5, local_t2p_l8573_9f113afee8_6, local_t2p_l8574_b7e8d0b0f3_7, local_t2p_l8575_6549bf6a3b_8, local_t2p_l8576_2e15d309eb_9, local_t2p_l8577_86896d1c9b_10, local_t2p_l8578_1d4b41ec78_11, local_t2p_l8579_de76df8132_12, local_t2p_l8580_659ca0e88f_13, local_t2p_l8581_604b42e346_14, local_t2p_l8582_5842b41c45_15, local_t2p_l8583_999922dea6_16, local_t2p_l8584_a19a86a1b9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_88b7c08130"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_88b7c08130, unit_969820d42421, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_88b7c08130:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_88b7c08130 = True
    with state._heap.frame(state, (local_t2p_l8567_1acd070a8d_0, local_t2p_l8568_5ea1dd7375_1, local_t2p_l8569_06b65a6fb8_2, local_t2p_l8570_d899d3d216_3, local_t2p_l8571_0ab84e22be_4, local_t2p_l8572_12fd8b0181_5, local_t2p_l8573_9f113afee8_6, local_t2p_l8574_b7e8d0b0f3_7, local_t2p_l8575_6549bf6a3b_8, local_t2p_l8576_2e15d309eb_9, local_t2p_l8577_86896d1c9b_10, local_t2p_l8578_1d4b41ec78_11, local_t2p_l8579_de76df8132_12, local_t2p_l8580_659ca0e88f_13, local_t2p_l8581_604b42e346_14, local_t2p_l8582_5842b41c45_15, local_t2p_l8583_999922dea6_16, local_t2p_l8584_a19a86a1b9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8584_a19a86a1b9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8584_a19a86a1b9_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("failedBundleUrls")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l8585_d37e97d9f9_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l8585_d37e97d9f9_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l8585_d37e97d9f9_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l8586_a7e12d099b_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l8586_a7e12d099b_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l8585_d37e97d9f9_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l8586_a7e12d099b_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l8587_17c6ce4f2d_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l8587_17c6ce4f2d_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l8587_17c6ce4f2d_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l8585_d37e97d9f9_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l8586_a7e12d099b_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l8584_a19a86a1b9_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("preferred_29131")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l8588_590c5f3718_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l8588_590c5f3718_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l8584_a19a86a1b9_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8567_1acd070a8d_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8568_5ea1dd7375_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l8569_06b65a6fb8_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l8570_d899d3d216_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l8571_0ab84e22be_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l8572_12fd8b0181_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l8573_9f113afee8_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l8574_b7e8d0b0f3_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l8575_6549bf6a3b_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l8576_2e15d309eb_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l8577_86896d1c9b_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l8578_1d4b41ec78_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l8579_de76df8132_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l8580_659ca0e88f_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l8581_604b42e346_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l8582_5842b41c45_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l8583_999922dea6_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_30e05f8c21 = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_30e05f8c21(state, local_t2p_l8747_1559ea37e8_0, local_t2p_l8748_253cfdd8d5_1, local_t2p_l8749_e485fa4e72_2, local_t2p_l8750_05a98f7005_3, local_t2p_l8751_e0ae23d8f0_4, local_t2p_l8752_18c6dd821a_5, local_t2p_l8753_5775f67800_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_30e05f8c21"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_30e05f8c21, unit_72981a21d3ff, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_30e05f8c21:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_30e05f8c21 = True
    with state._heap.frame(state, (local_t2p_l8747_1559ea37e8_0, local_t2p_l8748_253cfdd8d5_1, local_t2p_l8749_e485fa4e72_2, local_t2p_l8750_05a98f7005_3, local_t2p_l8751_e0ae23d8f0_4, local_t2p_l8752_18c6dd821a_5, local_t2p_l8753_5775f67800_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8753_5775f67800_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("error_29341")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8753_5775f67800_6.get()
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
                value_16 = local_t2p_l8753_5775f67800_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8747_1559ea37e8_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8748_253cfdd8d5_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8749_e485fa4e72_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8750_05a98f7005_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8751_e0ae23d8f0_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l8752_18c6dd821a_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture4.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture5.get()
                        value_43 = _Cell(value_42)
                        return value_30(value_33, value_35, value_37, value_39, value_41, value_43)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_44 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_28_0512554152 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_28_0512554152(state, local_t2p_l9086_6f5596cc24_0, local_t2p_l9087_ec677f0f77_1, local_t2p_l9088_419e889a83_2, local_t2p_l9089_b71b7424f3_3, local_t2p_l9090_4671bc6eab_4, local_t2p_l9091_abf3f3c501_5, local_t2p_l9092_a0f922d325_6, local_t2p_l9093_905030b0e9_7, local_t2p_l9094_0b6ee00181_8, local_t2p_l9095_9b13dc759f_9, local_t2p_l9096_83e4ba2f26_10, local_t2p_l9097_33055544ff_11, local_t2p_l9098_a1be7ea301_12, local_t2p_l9099_00278250c4_13, local_t2p_l9100_b646fbb3ca_14, local_t2p_l9101_943a69f000_15, local_t2p_l9102_0890a41184_16, local_t2p_l9103_122851c6bd_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_28_0512554152"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_28_0512554152, unit_3d0c4d3b503e, unit_58ae29564c0d, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_28_0512554152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_28_0512554152 = True
    with state._heap.frame(state, (local_t2p_l9086_6f5596cc24_0, local_t2p_l9087_ec677f0f77_1, local_t2p_l9088_419e889a83_2, local_t2p_l9089_b71b7424f3_3, local_t2p_l9090_4671bc6eab_4, local_t2p_l9091_abf3f3c501_5, local_t2p_l9092_a0f922d325_6, local_t2p_l9093_905030b0e9_7, local_t2p_l9094_0b6ee00181_8, local_t2p_l9095_9b13dc759f_9, local_t2p_l9096_83e4ba2f26_10, local_t2p_l9097_33055544ff_11, local_t2p_l9098_a1be7ea301_12, local_t2p_l9099_00278250c4_13, local_t2p_l9100_b646fbb3ca_14, local_t2p_l9101_943a69f000_15, local_t2p_l9102_0890a41184_16, local_t2p_l9103_122851c6bd_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9103_122851c6bd_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("Error")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_25 = "client-modules: \""
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l9103_122851c6bd_17.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("id_28870")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = "\" is loaded by the page shell and cannot isolate its scripts"
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_27, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_41], 1))
                        local_t2p_l9104_96c1219560_42 = _roots.bind(_Cell(value_42))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l9104_96c1219560_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_24, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l9103_122851c6bd_17.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l9086_6f5596cc24_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l9087_ec677f0f77_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l9088_419e889a83_2.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l9089_b71b7424f3_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l9090_4671bc6eab_4.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l9091_abf3f3c501_5.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l9092_a0f922d325_6.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l9093_905030b0e9_7.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l9094_0b6ee00181_8.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l9095_9b13dc759f_9.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l9096_83e4ba2f26_10.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l9097_33055544ff_11.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l9098_a1be7ea301_12.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l9099_00278250c4_13.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l9100_b646fbb3ca_14.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l9101_943a69f000_15.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l9102_0890a41184_16.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28846_28_22ef06ef97(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture1.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture2.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture3.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture4.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture5.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture6.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture7.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture8.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture9.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture10.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture11.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture12.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture13.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture14.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture15.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture16.get()
                        value_120 = _Cell(value_119)
                        return value_86(value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28846_28_22ef06ef97, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28846_28_22ef06ef97), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_121 = _roots.keep(value_86(value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85))
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_122)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_bd76b0eede = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_bd76b0eede(state, local_t2p_l9415_941cea1292_0, local_t2p_l9416_a0f3d36e7f_1, local_t2p_l9417_7f1d301d55_2, local_t2p_l9418_dc3901990f_3, local_t2p_l9419_429da80dea_4, local_t2p_l9420_e341f6906d_5, local_t2p_l9421_77537bba49_6, local_t2p_l9422_51df74631d_7, local_t2p_l9423_a41db1db8a_8, local_t2p_l9424_ccaced7025_9, local_t2p_l9425_c9f090a6b3_10, local_t2p_l9426_309ce28906_11, local_t2p_l9427_e95af8c87a_12, local_t2p_l9428_467a5685fd_13, local_t2p_l9429_d3fe0a2a07_14, local_t2p_l9430_0c6f4c71c1_15, local_t2p_l9431_8f6bd57582_16, local_t2p_l9432_7e84fb70c5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_bd76b0eede"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_bd76b0eede, unit_2a1fc5025fbf, unit_978244ecfe9e, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_bd76b0eede:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_bd76b0eede = True
    with state._heap.frame(state, (local_t2p_l9415_941cea1292_0, local_t2p_l9416_a0f3d36e7f_1, local_t2p_l9417_7f1d301d55_2, local_t2p_l9418_dc3901990f_3, local_t2p_l9419_429da80dea_4, local_t2p_l9420_e341f6906d_5, local_t2p_l9421_77537bba49_6, local_t2p_l9422_51df74631d_7, local_t2p_l9423_a41db1db8a_8, local_t2p_l9424_ccaced7025_9, local_t2p_l9425_c9f090a6b3_10, local_t2p_l9426_309ce28906_11, local_t2p_l9427_e95af8c87a_12, local_t2p_l9428_467a5685fd_13, local_t2p_l9429_d3fe0a2a07_14, local_t2p_l9430_0c6f4c71c1_15, local_t2p_l9431_8f6bd57582_16, local_t2p_l9432_7e84fb70c5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9432_7e84fb70c5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l9432_7e84fb70c5_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l9415_941cea1292_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l9416_a0f3d36e7f_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l9417_7f1d301d55_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l9418_dc3901990f_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l9419_429da80dea_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l9420_e341f6906d_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l9421_77537bba49_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l9422_51df74631d_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l9423_a41db1db8a_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l9424_ccaced7025_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l9425_c9f090a6b3_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l9426_309ce28906_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l9427_e95af8c87a_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l9428_467a5685fd_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l9429_d3fe0a2a07_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l9430_0c6f4c71c1_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l9431_8f6bd57582_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_31_b0e72a0ae1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_31_b0e72a0ae1, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_31_b0e72a0ae1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l9432_7e84fb70c5_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l9415_941cea1292_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l9416_a0f3d36e7f_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l9417_7f1d301d55_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l9418_dc3901990f_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l9419_429da80dea_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l9420_e341f6906d_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l9421_77537bba49_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l9422_51df74631d_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l9423_a41db1db8a_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l9424_ccaced7025_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l9425_c9f090a6b3_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l9426_309ce28906_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l9427_e95af8c87a_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l9428_467a5685fd_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l9429_d3fe0a2a07_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l9430_0c6f4c71c1_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l9431_8f6bd57582_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_990e9152d9 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_990e9152d9(state, local_t2p_l9451_1031c45195_0, local_t2p_l9452_ce072a826d_1, local_t2p_l9453_4ba4b76a84_2, local_t2p_l9454_656fcbbe8d_3, local_t2p_l9455_c0366804c0_4, local_t2p_l9456_8b215d408c_5, local_t2p_l9457_f3ed07d2a3_6, local_t2p_l9458_61a6f83ac8_7, local_t2p_l9459_b8e381ecb3_8, local_t2p_l9460_bc6a0f3163_9, local_t2p_l9461_1de0301d0e_10, local_t2p_l9462_8788436e64_11, local_t2p_l9463_2eae7aa1c2_12, local_t2p_l9464_2e18119709_13, local_t2p_l9465_57943725ee_14, local_t2p_l9466_5980928689_15, local_t2p_l9467_bf97c7c8e6_16, local_t2p_l9468_c1b6093ec3_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_990e9152d9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_990e9152d9, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_990e9152d9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_990e9152d9 = True
    with state._heap.frame(state, (local_t2p_l9451_1031c45195_0, local_t2p_l9452_ce072a826d_1, local_t2p_l9453_4ba4b76a84_2, local_t2p_l9454_656fcbbe8d_3, local_t2p_l9455_c0366804c0_4, local_t2p_l9456_8b215d408c_5, local_t2p_l9457_f3ed07d2a3_6, local_t2p_l9458_61a6f83ac8_7, local_t2p_l9459_b8e381ecb3_8, local_t2p_l9460_bc6a0f3163_9, local_t2p_l9461_1de0301d0e_10, local_t2p_l9462_8788436e64_11, local_t2p_l9463_2eae7aa1c2_12, local_t2p_l9464_2e18119709_13, local_t2p_l9465_57943725ee_14, local_t2p_l9466_5980928689_15, local_t2p_l9467_bf97c7c8e6_16, local_t2p_l9468_c1b6093ec3_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9468_c1b6093ec3_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("dependency_31056")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9468_c1b6093ec3_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l9468_c1b6093ec3_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9451_1031c45195_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9452_ce072a826d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9453_4ba4b76a84_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9454_656fcbbe8d_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9455_c0366804c0_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9456_8b215d408c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9457_f3ed07d2a3_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9458_61a6f83ac8_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9459_b8e381ecb3_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9460_bc6a0f3163_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9461_1de0301d0e_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9462_8788436e64_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9463_2eae7aa1c2_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9464_2e18119709_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9465_57943725ee_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9466_5980928689_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9467_bf97c7c8e6_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_dee174eddc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_dee174eddc, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_dee174eddc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_5e110f34f4 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_5e110f34f4(state, local_t2p_l9509_0de0e29da7_0, local_t2p_l9510_24237ae127_1, local_t2p_l9511_5b7bc94e02_2, local_t2p_l9512_695ec753ad_3, local_t2p_l9513_7617645372_4, local_t2p_l9514_1476cc652c_5, local_t2p_l9515_fdc9adbb9a_6, local_t2p_l9516_0e72132e82_7, local_t2p_l9517_63e59f8910_8, local_t2p_l9518_ae6dcf63da_9, local_t2p_l9519_419d5f513f_10, local_t2p_l9520_f3418bde9d_11, local_t2p_l9521_b39e5eb52e_12, local_t2p_l9522_8dec0ef0b2_13, local_t2p_l9523_a6556bbe1a_14, local_t2p_l9524_4d70b2983f_15, local_t2p_l9525_5b3cada924_16, local_t2p_l9526_a2c53f4709_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_5e110f34f4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_5e110f34f4, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_5e110f34f4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_5e110f34f4 = True
    with state._heap.frame(state, (local_t2p_l9509_0de0e29da7_0, local_t2p_l9510_24237ae127_1, local_t2p_l9511_5b7bc94e02_2, local_t2p_l9512_695ec753ad_3, local_t2p_l9513_7617645372_4, local_t2p_l9514_1476cc652c_5, local_t2p_l9515_fdc9adbb9a_6, local_t2p_l9516_0e72132e82_7, local_t2p_l9517_63e59f8910_8, local_t2p_l9518_ae6dcf63da_9, local_t2p_l9519_419d5f513f_10, local_t2p_l9520_f3418bde9d_11, local_t2p_l9521_b39e5eb52e_12, local_t2p_l9522_8dec0ef0b2_13, local_t2p_l9523_a6556bbe1a_14, local_t2p_l9524_4d70b2983f_15, local_t2p_l9525_5b3cada924_16, local_t2p_l9526_a2c53f4709_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9526_a2c53f4709_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packageName_31023")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9526_a2c53f4709_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l9526_a2c53f4709_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9509_0de0e29da7_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9510_24237ae127_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9511_5b7bc94e02_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9512_695ec753ad_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9513_7617645372_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9514_1476cc652c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9515_fdc9adbb9a_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9516_0e72132e82_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9517_63e59f8910_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9518_ae6dcf63da_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9519_419d5f513f_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9520_f3418bde9d_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9521_b39e5eb52e_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9522_8dec0ef0b2_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9523_a6556bbe1a_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9524_4d70b2983f_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9525_5b3cada924_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_30394_31_c0237f4f24(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_30394_31_c0237f4f24, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_30394_31_c0237f4f24), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_e5d23f86ac = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_e5d23f86ac(state, local_t2p_l9635_bd104ead70_0, local_t2p_l9636_1e30f60dc4_1, local_t2p_l9637_88d43a482c_2, local_t2p_l9638_266b00fd9c_3, local_t2p_l9639_1bb1ba498a_4, local_t2p_l9640_04cbc1d247_5, local_t2p_l9641_86c12bef86_6, local_t2p_l9642_db9d99bce9_7, local_t2p_l9643_6a5918ef8d_8, local_t2p_l9644_206fa57414_9, local_t2p_l9645_aba464ef52_10, local_t2p_l9646_3f7dac2785_11, local_t2p_l9647_48a619953a_12, local_t2p_l9648_b614a2914e_13, local_t2p_l9649_d43b5dfdae_14, local_t2p_l9650_342551c6af_15, local_t2p_l9651_ba6df1aa07_16, local_t2p_l9652_7792daa1cf_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_e5d23f86ac"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_e5d23f86ac, unit_757fa30fdc3a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_e5d23f86ac:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_e5d23f86ac = True
    with state._heap.frame(state, (local_t2p_l9635_bd104ead70_0, local_t2p_l9636_1e30f60dc4_1, local_t2p_l9637_88d43a482c_2, local_t2p_l9638_266b00fd9c_3, local_t2p_l9639_1bb1ba498a_4, local_t2p_l9640_04cbc1d247_5, local_t2p_l9641_86c12bef86_6, local_t2p_l9642_db9d99bce9_7, local_t2p_l9643_6a5918ef8d_8, local_t2p_l9644_206fa57414_9, local_t2p_l9645_aba464ef52_10, local_t2p_l9646_3f7dac2785_11, local_t2p_l9647_48a619953a_12, local_t2p_l9648_b614a2914e_13, local_t2p_l9649_d43b5dfdae_14, local_t2p_l9650_342551c6af_15, local_t2p_l9651_ba6df1aa07_16, local_t2p_l9652_7792daa1cf_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9652_7792daa1cf_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l9652_7792daa1cf_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l9653_4d2264b6b5_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l9653_4d2264b6b5_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l9653_4d2264b6b5_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "arriveDependency"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l9654_1aebe3c742_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l9654_1aebe3c742_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l9653_4d2264b6b5_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l9654_1aebe3c742_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l9655_622f52aea5_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l9655_622f52aea5_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l9655_622f52aea5_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l9653_4d2264b6b5_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l9654_1aebe3c742_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l9652_7792daa1cf_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("row_30409")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l9652_7792daa1cf_17.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("dependency_30896")
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_53, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l9652_7792daa1cf_17.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("next_30710")
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_58, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l9652_7792daa1cf_17.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("visited_30421")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _roots.keep(_Vector([value_51, value_56, value_61, value_66], 4))
                            local_t2p_l9656_e915c8ff15_67 = _roots.bind(_Cell(value_67))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l9656_e915c8ff15_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l9652_7792daa1cf_17.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l9635_bd104ead70_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l9636_1e30f60dc4_1.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l9637_88d43a482c_2.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l9638_266b00fd9c_3.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l9639_1bb1ba498a_4.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l9640_04cbc1d247_5.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l9641_86c12bef86_6.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l9642_db9d99bce9_7.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l9643_6a5918ef8d_8.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l9644_206fa57414_9.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l9645_aba464ef52_10.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l9646_3f7dac2785_11.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l9647_48a619953a_12.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l9648_b614a2914e_13.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l9649_d43b5dfdae_14.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l9650_342551c6af_15.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l9651_ba6df1aa07_16.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                def value_112(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_30394_30_555e2e9510(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_113 = capture0.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture1.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture2.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture3.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture4.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture5.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture6.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture7.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture8.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture9.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture10.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture11.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture12.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture13.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture14.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture15.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture16.get()
                        value_146 = _Cell(value_145)
                        return value_112(value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142, value_144, value_146)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_30394_30_555e2e9510, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_30394_30_555e2e9510), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_147 = _roots.keep(value_112(value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111))
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_77, value_148)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_4a4ac100d0 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_4a4ac100d0(state, local_t2p_l10315_23e31edc4b_0, local_t2p_l10316_e014a62ff8_1, local_t2p_l10317_ee14dadcb5_2, local_t2p_l10318_a40cc606d6_3, local_t2p_l10319_d8aa1b2c93_4, local_t2p_l10320_723a821aff_5, local_t2p_l10321_34d233b779_6, local_t2p_l10322_c5470bf3cb_7, local_t2p_l10323_b190c2aa4a_8, local_t2p_l10324_66df733f87_9, local_t2p_l10325_c8d82e2917_10, local_t2p_l10326_88cc9910df_11, local_t2p_l10327_34f577bd1e_12, local_t2p_l10328_7a0913c5f2_13, local_t2p_l10329_15c42c5ef7_14, local_t2p_l10330_109bf4a32f_15, local_t2p_l10331_74767459bd_16, local_t2p_l10332_9da63603bf_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_4a4ac100d0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_4a4ac100d0, unit_73e301235121, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_4a4ac100d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_4a4ac100d0 = True
    with state._heap.frame(state, (local_t2p_l10315_23e31edc4b_0, local_t2p_l10316_e014a62ff8_1, local_t2p_l10317_ee14dadcb5_2, local_t2p_l10318_a40cc606d6_3, local_t2p_l10319_d8aa1b2c93_4, local_t2p_l10320_723a821aff_5, local_t2p_l10321_34d233b779_6, local_t2p_l10322_c5470bf3cb_7, local_t2p_l10323_b190c2aa4a_8, local_t2p_l10324_66df733f87_9, local_t2p_l10325_c8d82e2917_10, local_t2p_l10326_88cc9910df_11, local_t2p_l10327_34f577bd1e_12, local_t2p_l10328_7a0913c5f2_13, local_t2p_l10329_15c42c5ef7_14, local_t2p_l10330_109bf4a32f_15, local_t2p_l10331_74767459bd_16, local_t2p_l10332_9da63603bf_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10332_9da63603bf_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l10333_4d0ef49727_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l10333_4d0ef49727_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l10332_9da63603bf_17.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10315_23e31edc4b_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10316_e014a62ff8_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10317_ee14dadcb5_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10318_a40cc606d6_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10319_d8aa1b2c93_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10320_723a821aff_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10321_34d233b779_6.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10322_c5470bf3cb_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10323_b190c2aa4a_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10324_66df733f87_9.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10325_c8d82e2917_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10326_88cc9910df_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10327_34f577bd1e_12.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10328_7a0913c5f2_13.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10329_15c42c5ef7_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10330_109bf4a32f_15.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l10331_74767459bd_16.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_a73582ac0c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture1.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture2.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture3.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture4.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture5.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture6.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture7.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture8.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture9.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture10.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture11.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture12.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture13.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture14.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture15.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture16.get()
                        value_99 = _Cell(value_98)
                        return value_65(value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_a73582ac0c, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_a73582ac0c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_100 = _roots.keep(value_65(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_101)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640 = False
def fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640(state, local_t2p_l11020_1017808586_0, local_t2p_l11021_18da7ada2a_1, local_t2p_l11022_5d6ecfea38_2, local_t2p_l11023_f992822062_3, local_t2p_l11024_579286a1d7_4, local_t2p_l11025_7c541a90cc_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640 = True
    with state._heap.frame(state, (local_t2p_l11020_1017808586_0, local_t2p_l11021_18da7ada2a_1, local_t2p_l11022_5d6ecfea38_2, local_t2p_l11023_f992822062_3, local_t2p_l11024_579286a1d7_4, local_t2p_l11025_7c541a90cc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l11021_18da7ada2a_1.get()
                        local_t2p_l11026_8745e875ea_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l11026_8745e875ea_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l11026_8745e875ea_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolveAsset"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l11027_c7d14b940a_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l11027_c7d14b940a_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l11026_8745e875ea_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l11027_c7d14b940a_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l11028_9ac98024a3_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l11028_9ac98024a3_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l11028_9ac98024a3_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l11026_8745e875ea_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l11027_c7d14b940a_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l11025_7c541a90cc_5.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l11029_a9b6e51ea5_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l11029_a9b6e51ea5_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_7d05560880 = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_7d05560880(state, local_t2p_l11131_eef26b5965_0, local_t2p_l11132_dda90254ea_1, local_t2p_l11133_b416b5559e_2, local_t2p_l11134_117de8db41_3, local_t2p_l11135_cfd6bbe7ff_4, local_t2p_l11136_0f8fab7478_5, local_t2p_l11137_7f5bdd8a6b_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_7d05560880"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_7d05560880, unit_35b2ee1751ba, unit_757fa30fdc3a, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_7d05560880:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_7d05560880 = True
    with state._heap.frame(state, (local_t2p_l11131_eef26b5965_0, local_t2p_l11132_dda90254ea_1, local_t2p_l11133_b416b5559e_2, local_t2p_l11134_117de8db41_3, local_t2p_l11135_cfd6bbe7ff_4, local_t2p_l11136_0f8fab7478_5, local_t2p_l11137_7f5bdd8a6b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11137_7f5bdd8a6b_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l11137_7f5bdd8a6b_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l11131_eef26b5965_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l11132_dda90254ea_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l11133_b416b5559e_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11134_117de8db41_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l11135_cfd6bbe7ff_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l11136_0f8fab7478_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_33169_33_b4f4da8c02(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture1.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture3.get()
                                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                                value_37 = _Cell(value_36)
                                value_38 = capture4.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture5.get()
                                value_41 = _Cell(value_40)
                                return value_27(value_30, value_32, value_34, value_37, value_39, value_41)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_33169_33_b4f4da8c02, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_33169_33_b4f4da8c02), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_42 = _roots.keep(value_27(value_16, value_18, value_20, value_22, value_24, value_26))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l11137_7f5bdd8a6b_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l11131_eef26b5965_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l11132_dda90254ea_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l11133_b416b5559e_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l11134_117de8db41_3.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l11135_cfd6bbe7ff_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l11136_0f8fab7478_5.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33169_33_d8d5f1c029(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                                value_69 = _Cell(value_68)
                                value_70 = capture4.get()
                                value_71 = _Cell(value_70)
                                value_72 = capture5.get()
                                value_73 = _Cell(value_72)
                                return value_59(value_62, value_64, value_66, value_69, value_71, value_73)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33169_33_d8d5f1c029, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33169_33_d8d5f1c029), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_74 = _roots.keep(value_59(value_48, value_50, value_52, value_54, value_56, value_58))
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_75)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a(state, local_t2p_l11895_4d3692c540_0, local_t2p_l11896_91aa571148_1, local_t2p_l11897_6ffae17f7b_2, local_t2p_l11898_78ae3b2afc_3, local_t2p_l11899_139335efdd_4, local_t2p_l11900_56fec334d6_5, local_t2p_l11901_53b43e1cfb_6, local_t2p_l11902_0e031a991d_7, local_t2p_l11903_3bb7be77a5_8, local_t2p_l11904_d8373e2c78_9, local_t2p_l11905_dee1bda00a_10, local_t2p_l11906_1b7c702f10_11, local_t2p_l11907_fd28dd95db_12, local_t2p_l11908_3b9fda02fa_13, local_t2p_l11909_610b3e1425_14, local_t2p_l11910_dcca7aed71_15, local_t2p_l11911_e7ab8f434a_16, local_t2p_l11912_a7e10c5078_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a, unit_58ae29564c0d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a = True
    with state._heap.frame(state, (local_t2p_l11895_4d3692c540_0, local_t2p_l11896_91aa571148_1, local_t2p_l11897_6ffae17f7b_2, local_t2p_l11898_78ae3b2afc_3, local_t2p_l11899_139335efdd_4, local_t2p_l11900_56fec334d6_5, local_t2p_l11901_53b43e1cfb_6, local_t2p_l11902_0e031a991d_7, local_t2p_l11903_3bb7be77a5_8, local_t2p_l11904_d8373e2c78_9, local_t2p_l11905_dee1bda00a_10, local_t2p_l11906_1b7c702f10_11, local_t2p_l11907_fd28dd95db_12, local_t2p_l11908_3b9fda02fa_13, local_t2p_l11909_610b3e1425_14, local_t2p_l11910_dcca7aed71_15, local_t2p_l11911_e7ab8f434a_16, local_t2p_l11912_a7e10c5078_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11912_a7e10c5078_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l11912_a7e10c5078_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("loadCache")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l11913_fdc5e1257a_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l11913_fdc5e1257a_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l11913_fdc5e1257a_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "get"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l11914_5164be2236_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l11914_5164be2236_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l11913_fdc5e1257a_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l11914_5164be2236_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l11915_7d10cdb172_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l11915_7d10cdb172_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l11915_7d10cdb172_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l11913_fdc5e1257a_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l11914_5164be2236_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l11912_a7e10c5078_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_33680")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l11916_850623d321_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l11916_850623d321_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l11912_a7e10c5078_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l11895_4d3692c540_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l11896_91aa571148_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l11897_6ffae17f7b_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l11898_78ae3b2afc_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l11899_139335efdd_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l11900_56fec334d6_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l11901_53b43e1cfb_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l11902_0e031a991d_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l11903_3bb7be77a5_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l11904_d8373e2c78_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l11905_dee1bda00a_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l11906_1b7c702f10_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l11907_fd28dd95db_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l11908_3b9fda02fa_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l11909_610b3e1425_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l11910_dcca7aed71_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l11911_e7ab8f434a_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33636_33_d981853ccd(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33636_33_d981853ccd, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33636_33_d981853ccd), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6 = False
def fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6(state, local_t2p_l12146_17a35a16e3_0, local_t2p_l12147_8dd8d1fbab_1, local_t2p_l12148_f0ab7d2d63_2, local_t2p_l12149_ed8c784af0_3, local_t2p_l12150_819490a72c_4, local_t2p_l12151_0fc27c22a2_5, local_t2p_l12152_b5070a6cec_6, local_t2p_l12153_c5c9beb1f2_7, local_t2p_l12154_d74d918447_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6 = True
    with state._heap.frame(state, (local_t2p_l12146_17a35a16e3_0, local_t2p_l12147_8dd8d1fbab_1, local_t2p_l12148_f0ab7d2d63_2, local_t2p_l12149_ed8c784af0_3, local_t2p_l12150_819490a72c_4, local_t2p_l12151_0fc27c22a2_5, local_t2p_l12152_b5070a6cec_6, local_t2p_l12153_c5c9beb1f2_7, local_t2p_l12154_d74d918447_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12154_d74d918447_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12146_17a35a16e3_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l12147_8dd8d1fbab_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12148_f0ab7d2d63_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12149_ed8c784af0_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12150_819490a72c_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12151_0fc27c22a2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l12152_b5070a6cec_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l12153_c5c9beb1f2_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_35055_35_463f2a55db(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture6.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture7.get()
                        value_45 = _Cell(value_44)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_35055_35_463f2a55db, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_35055_35_463f2a55db), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_46 = _roots.keep(value_28(value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(0.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_11, value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_51af5bf8ea = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_51af5bf8ea(state, local_t2p_l12449_10abb15668_0, local_t2p_l12450_64a7577c1c_1, local_t2p_l12451_acd2783ec8_2, local_t2p_l12452_e3d8452cc6_3, local_t2p_l12453_d23b288a76_4, local_t2p_l12454_d2e4b90061_5, local_t2p_l12455_61dfa71413_6, local_t2p_l12456_150aacebd2_7, local_t2p_l12457_8825370a68_8, local_t2p_l12458_0f606adec2_9, local_t2p_l12459_a3c9a4f697_10, local_t2p_l12460_f1f15c0bc0_11, local_t2p_l12461_7c46eb463f_12, local_t2p_l12462_fd9f4cdc50_13, local_t2p_l12463_d8dfd6c12f_14, local_t2p_l12464_640d0621a3_15, local_t2p_l12465_3908626a3c_16, local_t2p_l12466_b406a98f97_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_51af5bf8ea"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_51af5bf8ea, unit_37e901b13eb8, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_51af5bf8ea:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_51af5bf8ea = True
    with state._heap.frame(state, (local_t2p_l12449_10abb15668_0, local_t2p_l12450_64a7577c1c_1, local_t2p_l12451_acd2783ec8_2, local_t2p_l12452_e3d8452cc6_3, local_t2p_l12453_d23b288a76_4, local_t2p_l12454_d2e4b90061_5, local_t2p_l12455_61dfa71413_6, local_t2p_l12456_150aacebd2_7, local_t2p_l12457_8825370a68_8, local_t2p_l12458_0f606adec2_9, local_t2p_l12459_a3c9a4f697_10, local_t2p_l12460_f1f15c0bc0_11, local_t2p_l12461_7c46eb463f_12, local_t2p_l12462_fd9f4cdc50_13, local_t2p_l12463_d8dfd6c12f_14, local_t2p_l12464_640d0621a3_15, local_t2p_l12465_3908626a3c_16, local_t2p_l12466_b406a98f97_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12466_b406a98f97_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l12466_b406a98f97_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("loadCache")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l12467_b236390e66_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l12467_b236390e66_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l12467_b236390e66_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "delete"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l12468_836c2ff811_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l12468_836c2ff811_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l12467_b236390e66_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l12468_836c2ff811_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l12469_b66cd31062_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l12469_b66cd31062_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l12469_b66cd31062_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l12467_b236390e66_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l12468_836c2ff811_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l12466_b406a98f97_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_34322")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l12470_3a22389c34_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l12470_3a22389c34_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l12466_b406a98f97_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12449_10abb15668_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12450_64a7577c1c_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l12451_acd2783ec8_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l12452_e3d8452cc6_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l12453_d23b288a76_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l12454_d2e4b90061_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l12455_61dfa71413_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l12456_150aacebd2_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l12457_8825370a68_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l12458_0f606adec2_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l12459_a3c9a4f697_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l12460_f1f15c0bc0_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l12461_7c46eb463f_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l12462_fd9f4cdc50_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l12463_d8dfd6c12f_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l12464_640d0621a3_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l12465_3908626a3c_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34213_34_9ded23e524), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0aeda09346 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_0aeda09346(state, local_t2p_l12552_94ef5ed55b_0, local_t2p_l12553_055e27bf0f_1, local_t2p_l12554_0680136217_2, local_t2p_l12555_9f96360108_3, local_t2p_l12556_a8b16386ad_4, local_t2p_l12557_9975e89850_5, local_t2p_l12558_d5db554d2a_6, local_t2p_l12559_71de8177a0_7, local_t2p_l12560_4db683f298_8, local_t2p_l12561_2eef486796_9, local_t2p_l12562_c9224116c5_10, local_t2p_l12563_4121e4cd25_11, local_t2p_l12564_539e83021f_12, local_t2p_l12565_a80190c113_13, local_t2p_l12566_9356d21156_14, local_t2p_l12567_f0d88f743c_15, local_t2p_l12568_1ada2cc412_16, local_t2p_l12569_0cefbc382d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_0aeda09346"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0aeda09346, unit_06e791b0c2d8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0aeda09346:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0aeda09346 = True
    with state._heap.frame(state, (local_t2p_l12552_94ef5ed55b_0, local_t2p_l12553_055e27bf0f_1, local_t2p_l12554_0680136217_2, local_t2p_l12555_9f96360108_3, local_t2p_l12556_a8b16386ad_4, local_t2p_l12557_9975e89850_5, local_t2p_l12558_d5db554d2a_6, local_t2p_l12559_71de8177a0_7, local_t2p_l12560_4db683f298_8, local_t2p_l12561_2eef486796_9, local_t2p_l12562_c9224116c5_10, local_t2p_l12563_4121e4cd25_11, local_t2p_l12564_539e83021f_12, local_t2p_l12565_a80190c113_13, local_t2p_l12566_9356d21156_14, local_t2p_l12567_f0d88f743c_15, local_t2p_l12568_1ada2cc412_16, local_t2p_l12569_0cefbc382d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12569_0cefbc382d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12569_0cefbc382d_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l12552_94ef5ed55b_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l12553_055e27bf0f_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12554_0680136217_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12555_9f96360108_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12556_a8b16386ad_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12557_9975e89850_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12558_d5db554d2a_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12559_71de8177a0_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12560_4db683f298_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12561_2eef486796_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12562_c9224116c5_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12563_4121e4cd25_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12564_539e83021f_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12565_a80190c113_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12566_9356d21156_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12567_f0d88f743c_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12568_1ada2cc412_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_34213_34_cb58f10916(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_34213_34_cb58f10916, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_34213_34_cb58f10916), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b(state, local_t2p_l12677_1acf22ddb6_0, local_t2p_l12678_af64cb6c57_1, local_t2p_l12679_9c06bf02d1_2, local_t2p_l12680_226f293ee8_3, local_t2p_l12681_0bca678425_4, local_t2p_l12682_68f2ad041e_5, local_t2p_l12683_a7da6bf484_6, local_t2p_l12684_02e90f1ef7_7, local_t2p_l12685_9c389928a3_8, local_t2p_l12686_5f44360b49_9, local_t2p_l12687_10e57c10e0_10, local_t2p_l12688_15251490e6_11, local_t2p_l12689_8d17dc021e_12, local_t2p_l12690_18ee06058a_13, local_t2p_l12691_39bf8ede81_14, local_t2p_l12692_515e905333_15, local_t2p_l12693_5e8d965356_16, local_t2p_l12694_508b0b716a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b, unit_2a1fc5025fbf, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b = True
    with state._heap.frame(state, (local_t2p_l12677_1acf22ddb6_0, local_t2p_l12678_af64cb6c57_1, local_t2p_l12679_9c06bf02d1_2, local_t2p_l12680_226f293ee8_3, local_t2p_l12681_0bca678425_4, local_t2p_l12682_68f2ad041e_5, local_t2p_l12683_a7da6bf484_6, local_t2p_l12684_02e90f1ef7_7, local_t2p_l12685_9c389928a3_8, local_t2p_l12686_5f44360b49_9, local_t2p_l12687_10e57c10e0_10, local_t2p_l12688_15251490e6_11, local_t2p_l12689_8d17dc021e_12, local_t2p_l12690_18ee06058a_13, local_t2p_l12691_39bf8ede81_14, local_t2p_l12692_515e905333_15, local_t2p_l12693_5e8d965356_16, local_t2p_l12694_508b0b716a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12694_508b0b716a_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l12694_508b0b716a_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l12677_1acf22ddb6_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12678_af64cb6c57_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l12679_9c06bf02d1_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12680_226f293ee8_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l12681_0bca678425_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l12682_68f2ad041e_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l12683_a7da6bf484_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l12684_02e90f1ef7_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l12685_9c389928a3_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l12686_5f44360b49_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l12687_10e57c10e0_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l12688_15251490e6_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l12689_8d17dc021e_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12690_18ee06058a_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12691_39bf8ede81_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12692_515e905333_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12693_5e8d965356_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_171a5578ce(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_171a5578ce, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_171a5578ce), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l12694_508b0b716a_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l12677_1acf22ddb6_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l12678_af64cb6c57_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l12679_9c06bf02d1_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l12680_226f293ee8_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l12681_0bca678425_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l12682_68f2ad041e_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l12683_a7da6bf484_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l12684_02e90f1ef7_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l12685_9c389928a3_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l12686_5f44360b49_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l12687_10e57c10e0_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l12688_15251490e6_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l12689_8d17dc021e_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l12690_18ee06058a_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l12691_39bf8ede81_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l12692_515e905333_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l12693_5e8d965356_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_8ed11c5b8c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_8ed11c5b8c, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34213_34_8ed11c5b8c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_b090530016 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_b090530016(state, local_t2p_l12713_2ef51b95d2_0, local_t2p_l12714_ad6e17cd8f_1, local_t2p_l12715_266bad3792_2, local_t2p_l12716_75ae8c55a8_3, local_t2p_l12717_2da0266e0c_4, local_t2p_l12718_ee4149239d_5, local_t2p_l12719_68b5955393_6, local_t2p_l12720_fb00663b2a_7, local_t2p_l12721_7553efbf63_8, local_t2p_l12722_51623a5151_9, local_t2p_l12723_5cd1518fe9_10, local_t2p_l12724_798d07df09_11, local_t2p_l12725_00edccd951_12, local_t2p_l12726_ebfeef8a50_13, local_t2p_l12727_bfbc2ea1ba_14, local_t2p_l12728_3c99f0004e_15, local_t2p_l12729_7cce9824a9_16, local_t2p_l12730_43d0f4eb40_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_b090530016"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_b090530016, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_b090530016:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_b090530016 = True
    with state._heap.frame(state, (local_t2p_l12713_2ef51b95d2_0, local_t2p_l12714_ad6e17cd8f_1, local_t2p_l12715_266bad3792_2, local_t2p_l12716_75ae8c55a8_3, local_t2p_l12717_2da0266e0c_4, local_t2p_l12718_ee4149239d_5, local_t2p_l12719_68b5955393_6, local_t2p_l12720_fb00663b2a_7, local_t2p_l12721_7553efbf63_8, local_t2p_l12722_51623a5151_9, local_t2p_l12723_5cd1518fe9_10, local_t2p_l12724_798d07df09_11, local_t2p_l12725_00edccd951_12, local_t2p_l12726_ebfeef8a50_13, local_t2p_l12727_bfbc2ea1ba_14, local_t2p_l12728_3c99f0004e_15, local_t2p_l12729_7cce9824a9_16, local_t2p_l12730_43d0f4eb40_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12730_43d0f4eb40_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_34418")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12730_43d0f4eb40_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l12730_43d0f4eb40_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12713_2ef51b95d2_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12714_ad6e17cd8f_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12715_266bad3792_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12716_75ae8c55a8_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12717_2da0266e0c_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12718_ee4149239d_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12719_68b5955393_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12720_fb00663b2a_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12721_7553efbf63_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12722_51623a5151_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12723_5cd1518fe9_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12724_798d07df09_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12725_00edccd951_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12726_ebfeef8a50_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12727_bfbc2ea1ba_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12728_3c99f0004e_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12729_7cce9824a9_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_d7237bcb30 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_d7237bcb30(state, local_t2p_l12753_33b18f9341_0, local_t2p_l12754_e4624f0bcd_1, local_t2p_l12755_4aa670bd02_2, local_t2p_l12756_fab17e6dde_3, local_t2p_l12757_2ff919db21_4, local_t2p_l12758_4e01ec51ca_5, local_t2p_l12759_d142235068_6, local_t2p_l12760_23c3a1baa2_7, local_t2p_l12761_7639eb427c_8, local_t2p_l12762_36f6fd1929_9, local_t2p_l12763_a37025a7c8_10, local_t2p_l12764_d3b08be505_11, local_t2p_l12765_268f5dd47a_12, local_t2p_l12766_60662b2951_13, local_t2p_l12767_9c122e793f_14, local_t2p_l12768_ffa268220e_15, local_t2p_l12769_fda1f888a5_16, local_t2p_l12770_1341ce9d4b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_d7237bcb30"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_d7237bcb30, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_d7237bcb30:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_d7237bcb30 = True
    with state._heap.frame(state, (local_t2p_l12753_33b18f9341_0, local_t2p_l12754_e4624f0bcd_1, local_t2p_l12755_4aa670bd02_2, local_t2p_l12756_fab17e6dde_3, local_t2p_l12757_2ff919db21_4, local_t2p_l12758_4e01ec51ca_5, local_t2p_l12759_d142235068_6, local_t2p_l12760_23c3a1baa2_7, local_t2p_l12761_7639eb427c_8, local_t2p_l12762_36f6fd1929_9, local_t2p_l12763_a37025a7c8_10, local_t2p_l12764_d3b08be505_11, local_t2p_l12765_268f5dd47a_12, local_t2p_l12766_60662b2951_13, local_t2p_l12767_9c122e793f_14, local_t2p_l12768_ffa268220e_15, local_t2p_l12769_fda1f888a5_16, local_t2p_l12770_1341ce9d4b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12770_1341ce9d4b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_34418")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("row")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l12770_1341ce9d4b_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("url_34558")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("url")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, value_27, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l12770_1341ce9d4b_17.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12753_33b18f9341_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12754_e4624f0bcd_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12755_4aa670bd02_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12756_fab17e6dde_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12757_2ff919db21_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12758_4e01ec51ca_5.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12759_d142235068_6.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12760_23c3a1baa2_7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12761_7639eb427c_8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12762_36f6fd1929_9.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12763_a37025a7c8_10.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12764_d3b08be505_11.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12765_268f5dd47a_12.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12766_60662b2951_13.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12767_9c122e793f_14.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12768_ffa268220e_15.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12769_fda1f888a5_16.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_34213_34_47001eed25(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture2.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture3.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture4.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture5.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture6.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture7.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture8.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture9.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture10.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture11.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture12.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture13.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture14.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture15.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture16.get()
                        value_101 = _Cell(value_100)
                        return value_67(value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_34213_34_47001eed25, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_34213_34_47001eed25), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_102 = _roots.keep(value_67(value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_103)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103 = False
def fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103(state, local_t2p_l13287_4fd872eac3_0, local_t2p_l13288_5d2ad5930e_1, local_t2p_l13289_eaeff9362e_2, local_t2p_l13290_12f28337ff_3, local_t2p_l13291_1314cdbfc1_4, local_t2p_l13292_1f4bd0dd2d_5, local_t2p_l13293_4274a21608_6, local_t2p_l13294_c879a35ca7_7, local_t2p_l13295_6f9ef50908_8, local_t2p_l13296_f11a560688_9, local_t2p_l13297_e53e726c57_10, local_t2p_l13298_9892dc5167_11, local_t2p_l13299_a31a5a8752_12, local_t2p_l13300_6440c245e9_13, local_t2p_l13301_550422856c_14, local_t2p_l13302_655e5c39f8_15, local_t2p_l13303_3f5a364e93_16, local_t2p_l13304_ea5d325e49_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103, unit_757fa30fdc3a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103 = True
    with state._heap.frame(state, (local_t2p_l13287_4fd872eac3_0, local_t2p_l13288_5d2ad5930e_1, local_t2p_l13289_eaeff9362e_2, local_t2p_l13290_12f28337ff_3, local_t2p_l13291_1314cdbfc1_4, local_t2p_l13292_1f4bd0dd2d_5, local_t2p_l13293_4274a21608_6, local_t2p_l13294_c879a35ca7_7, local_t2p_l13295_6f9ef50908_8, local_t2p_l13296_f11a560688_9, local_t2p_l13297_e53e726c57_10, local_t2p_l13298_9892dc5167_11, local_t2p_l13299_a31a5a8752_12, local_t2p_l13300_6440c245e9_13, local_t2p_l13301_550422856c_14, local_t2p_l13302_655e5c39f8_15, local_t2p_l13303_3f5a364e93_16, local_t2p_l13304_ea5d325e49_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13304_ea5d325e49_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("visited_35364")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("visited")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l13304_ea5d325e49_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l13287_4fd872eac3_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13288_5d2ad5930e_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13289_eaeff9362e_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13290_12f28337ff_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13291_1314cdbfc1_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13292_1f4bd0dd2d_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13293_4274a21608_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13294_c879a35ca7_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13295_6f9ef50908_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13296_f11a560688_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13297_e53e726c57_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13298_9892dc5167_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13299_a31a5a8752_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13300_6440c245e9_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13301_550422856c_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13302_655e5c39f8_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13303_3f5a364e93_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_35315_35_30243403df(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_35315_35_30243403df, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_35315_35_30243403df), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_b0c790a894 = False
def fn_boot_1_script_src_mjs_t2p_async_35315_35_b0c790a894(state, local_t2p_l13305_f67070ca50_0, local_t2p_l13306_a5ab9b28d9_1, local_t2p_l13307_bdc7ec1e51_2, local_t2p_l13308_70e2d63fd7_3, local_t2p_l13309_5a939bec6b_4, local_t2p_l13310_19eeabae3f_5, local_t2p_l13311_23093895fe_6, local_t2p_l13312_e3fa991a3e_7, local_t2p_l13313_737085744f_8, local_t2p_l13314_8ab38657b2_9, local_t2p_l13315_209902cabe_10, local_t2p_l13316_1665ecdd56_11, local_t2p_l13317_c456476752_12, local_t2p_l13318_59abbbcfa6_13, local_t2p_l13319_66e9009f24_14, local_t2p_l13320_9e54179e77_15, local_t2p_l13321_3304c73842_16, local_t2p_l13322_4f2d4d6bb1_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35315_35_b0c790a894"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_b0c790a894, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_b0c790a894:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_b0c790a894 = True
    with state._heap.frame(state, (local_t2p_l13305_f67070ca50_0, local_t2p_l13306_a5ab9b28d9_1, local_t2p_l13307_bdc7ec1e51_2, local_t2p_l13308_70e2d63fd7_3, local_t2p_l13309_5a939bec6b_4, local_t2p_l13310_19eeabae3f_5, local_t2p_l13311_23093895fe_6, local_t2p_l13312_e3fa991a3e_7, local_t2p_l13313_737085744f_8, local_t2p_l13314_8ab38657b2_9, local_t2p_l13315_209902cabe_10, local_t2p_l13316_1665ecdd56_11, local_t2p_l13317_c456476752_12, local_t2p_l13318_59abbbcfa6_13, local_t2p_l13319_66e9009f24_14, local_t2p_l13320_9e54179e77_15, local_t2p_l13321_3304c73842_16, local_t2p_l13322_4f2d4d6bb1_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13322_4f2d4d6bb1_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("generation_35346")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13322_4f2d4d6bb1_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l13322_4f2d4d6bb1_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13305_f67070ca50_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13306_a5ab9b28d9_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13307_bdc7ec1e51_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13308_70e2d63fd7_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13309_5a939bec6b_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13310_19eeabae3f_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13311_23093895fe_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13312_e3fa991a3e_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13313_737085744f_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13314_8ab38657b2_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13315_209902cabe_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13316_1665ecdd56_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13317_c456476752_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13318_59abbbcfa6_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13319_66e9009f24_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13320_9e54179e77_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13321_3304c73842_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_35315_35_28fa2e0103), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9d6880aa5a = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_9d6880aa5a(state, local_t2p_l13852_753ee286d6_0, local_t2p_l13853_9f1fd2acf4_1, local_t2p_l13854_95672f74da_2, local_t2p_l13855_19b5d051e9_3, local_t2p_l13856_f75ab5fc02_4, local_t2p_l13857_027067d30f_5, local_t2p_l13858_9856d5c5a9_6, local_t2p_l13859_4efeadee0b_7, local_t2p_l13860_b32e5ffa82_8, local_t2p_l13861_aef421e54d_9, local_t2p_l13862_c7b961abe3_10, local_t2p_l13863_67b0cd792d_11, local_t2p_l13864_27f4e9a5d9_12, local_t2p_l13865_9149e81169_13, local_t2p_l13866_5c55b9d5e2_14, local_t2p_l13867_16d3416ad8_15, local_t2p_l13868_c1ce2ed638_16, local_t2p_l13869_e67b677aa9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_9d6880aa5a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9d6880aa5a, unit_4546ae49b926, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9d6880aa5a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9d6880aa5a = True
    with state._heap.frame(state, (local_t2p_l13852_753ee286d6_0, local_t2p_l13853_9f1fd2acf4_1, local_t2p_l13854_95672f74da_2, local_t2p_l13855_19b5d051e9_3, local_t2p_l13856_f75ab5fc02_4, local_t2p_l13857_027067d30f_5, local_t2p_l13858_9856d5c5a9_6, local_t2p_l13859_4efeadee0b_7, local_t2p_l13860_b32e5ffa82_8, local_t2p_l13861_aef421e54d_9, local_t2p_l13862_c7b961abe3_10, local_t2p_l13863_67b0cd792d_11, local_t2p_l13864_27f4e9a5d9_12, local_t2p_l13865_9149e81169_13, local_t2p_l13866_5c55b9d5e2_14, local_t2p_l13867_16d3416ad8_15, local_t2p_l13868_c1ce2ed638_16, local_t2p_l13869_e67b677aa9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13869_e67b677aa9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l13869_e67b677aa9_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l13852_753ee286d6_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l13853_9f1fd2acf4_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l13854_95672f74da_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l13855_19b5d051e9_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l13856_f75ab5fc02_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l13857_027067d30f_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l13858_9856d5c5a9_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l13859_4efeadee0b_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l13860_b32e5ffa82_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l13861_aef421e54d_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l13862_c7b961abe3_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l13863_67b0cd792d_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l13864_27f4e9a5d9_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l13865_9149e81169_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l13866_5c55b9d5e2_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l13867_16d3416ad8_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l13868_c1ce2ed638_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_36_44676892be(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_36_44676892be, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_36_44676892be), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l13869_e67b677aa9_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l13852_753ee286d6_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l13853_9f1fd2acf4_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l13854_95672f74da_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l13855_19b5d051e9_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l13856_f75ab5fc02_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l13857_027067d30f_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l13858_9856d5c5a9_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l13859_4efeadee0b_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l13860_b32e5ffa82_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l13861_aef421e54d_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l13862_c7b961abe3_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l13863_67b0cd792d_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l13864_27f4e9a5d9_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l13865_9149e81169_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l13866_5c55b9d5e2_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l13867_16d3416ad8_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l13868_c1ce2ed638_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_50551b0df6 = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_50551b0df6(state, local_t2p_l14061_d5ad49b317_0, local_t2p_l14062_1fda9a0d13_1, local_t2p_l14063_1bae62774d_2, local_t2p_l14064_12bdf43598_3, local_t2p_l14065_9f3c431469_4, local_t2p_l14066_da996e31aa_5, local_t2p_l14067_3c3e8eada3_6, local_t2p_l14068_dddc2a6cbf_7, local_t2p_l14069_ed98ea406d_8, local_t2p_l14070_2d8ec63b3f_9, local_t2p_l14071_ce71b7f8c1_10, local_t2p_l14072_271744af41_11, local_t2p_l14073_c266697456_12, local_t2p_l14074_1c454c851a_13, local_t2p_l14075_f9d6fd9455_14, local_t2p_l14076_503f463864_15, local_t2p_l14077_4511ae2237_16, local_t2p_l14078_474f14cb9f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_50551b0df6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_50551b0df6, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_50551b0df6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_50551b0df6 = True
    with state._heap.frame(state, (local_t2p_l14061_d5ad49b317_0, local_t2p_l14062_1fda9a0d13_1, local_t2p_l14063_1bae62774d_2, local_t2p_l14064_12bdf43598_3, local_t2p_l14065_9f3c431469_4, local_t2p_l14066_da996e31aa_5, local_t2p_l14067_3c3e8eada3_6, local_t2p_l14068_dddc2a6cbf_7, local_t2p_l14069_ed98ea406d_8, local_t2p_l14070_2d8ec63b3f_9, local_t2p_l14071_ce71b7f8c1_10, local_t2p_l14072_271744af41_11, local_t2p_l14073_c266697456_12, local_t2p_l14074_1c454c851a_13, local_t2p_l14075_f9d6fd9455_14, local_t2p_l14076_503f463864_15, local_t2p_l14077_4511ae2237_16, local_t2p_l14078_474f14cb9f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14078_474f14cb9f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14078_474f14cb9f_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l14061_d5ad49b317_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l14062_1fda9a0d13_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14063_1bae62774d_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14064_12bdf43598_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14065_9f3c431469_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14066_da996e31aa_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14067_3c3e8eada3_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14068_dddc2a6cbf_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14069_ed98ea406d_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14070_2d8ec63b3f_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14071_ce71b7f8c1_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14072_271744af41_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14073_c266697456_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14074_1c454c851a_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14075_f9d6fd9455_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14076_503f463864_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14077_4511ae2237_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_36500_36_46e0d17fff(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_36500_36_46e0d17fff, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_36500_36_46e0d17fff), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_11d700486d = False
def fn_boot_1_script_src_mjs_t2p_async_36930_36_11d700486d(state, local_t2p_l14845_a6df2a6e66_0, local_t2p_l14846_f6a9fae489_1, local_t2p_l14847_0e57a44fb8_2, local_t2p_l14848_8cbcb0fc41_3, local_t2p_l14849_83dbd47fb8_4, local_t2p_l14850_407b43d680_5, local_t2p_l14851_ba8c135409_6, local_t2p_l14852_4076172fe5_7, local_t2p_l14853_fcca4400b9_8, local_t2p_l14854_94d520868b_9, local_t2p_l14855_0ec9ae0417_10, local_t2p_l14856_c7a483985e_11, local_t2p_l14857_66eea0c4b5_12, local_t2p_l14858_7c7f6fdf6e_13, local_t2p_l14859_8629a292a8_14, local_t2p_l14860_7ca47c6f88_15, local_t2p_l14861_ff96a0a624_16, local_t2p_l14862_1fc1a5a58a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36930_36_11d700486d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_11d700486d, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_11d700486d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_11d700486d = True
    with state._heap.frame(state, (local_t2p_l14845_a6df2a6e66_0, local_t2p_l14846_f6a9fae489_1, local_t2p_l14847_0e57a44fb8_2, local_t2p_l14848_8cbcb0fc41_3, local_t2p_l14849_83dbd47fb8_4, local_t2p_l14850_407b43d680_5, local_t2p_l14851_ba8c135409_6, local_t2p_l14852_4076172fe5_7, local_t2p_l14853_fcca4400b9_8, local_t2p_l14854_94d520868b_9, local_t2p_l14855_0ec9ae0417_10, local_t2p_l14856_c7a483985e_11, local_t2p_l14857_66eea0c4b5_12, local_t2p_l14858_7c7f6fdf6e_13, local_t2p_l14859_8629a292a8_14, local_t2p_l14860_7ca47c6f88_15, local_t2p_l14861_ff96a0a624_16, local_t2p_l14862_1fc1a5a58a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14862_1fc1a5a58a_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14845_a6df2a6e66_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l14846_f6a9fae489_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l14847_0e57a44fb8_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l14848_8cbcb0fc41_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14849_83dbd47fb8_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14850_407b43d680_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14851_ba8c135409_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14852_4076172fe5_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14853_fcca4400b9_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14854_94d520868b_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14855_0ec9ae0417_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14856_c7a483985e_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14857_66eea0c4b5_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14858_7c7f6fdf6e_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14859_8629a292a8_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14860_7ca47c6f88_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14861_ff96a0a624_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_36930_36_d9c1e784b2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture7.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture8.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture9.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture10.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture11.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture12.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture13.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture14.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture15.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture16.get()
                        value_89 = _Cell(value_88)
                        return value_55(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_36930_36_d9c1e784b2, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_36930_36_d9c1e784b2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_91)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_38127____4b6d0bc6d3 = False
def fn_boot_1_script_src_mjs_t2p_fn_38127____4b6d0bc6d3(state, local_t2p_l15070_ea0a71810d_0, local_t2p_l15071_44cbb2dd0e_1, local_t2p_l15072_59d47c5724_2, local_t2p_l15073_e5b50cca11_3, local_t2p_l15074_bb3694e0b4_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_38127____4b6d0bc6d3"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_38127____4b6d0bc6d3, unit_3d0c4d3b503e, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_38127____4b6d0bc6d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_38127____4b6d0bc6d3 = True
    with state._heap.frame(state, (local_t2p_l15070_ea0a71810d_0, local_t2p_l15071_44cbb2dd0e_1, local_t2p_l15072_59d47c5724_2, local_t2p_l15073_e5b50cca11_3, local_t2p_l15074_bb3694e0b4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l15075_2da0ee1415_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = _roots.keep(local_t2p_l15075_2da0ee1415_6)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_10 = local_t2p_l15074_bb3694e0b4_4.get()
                                        local_t2p_l15076_426ed3be5c_10 = value_10
                                        _roots.scopes[-1].append(local_t2p_l15076_426ed3be5c_10)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_12 = local_t2p_l15076_426ed3be5c_10
                                    value_13 = value_12.tag
                                    value_14 = value_13 == 0
                                    value_15 = value_14
                                    if not value_14:
                                        value_16 = local_t2p_l15076_426ed3be5c_10
                                        value_17 = value_16.tag
                                        value_18 = value_17 == 1
                                        value_15 = value_18
                                    if value_15:
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_20)
                                        value_19 = value_20
                                    else:
                                        value_21 = local_t2p_l15076_426ed3be5c_10
                                        value_22 = _Cell(value_21)
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell("edges")
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_19 = value_24
                                    value_25 = _roots.keep(value_19)
                                local_t2p_l15077_6283c4f2c3_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l15077_6283c4f2c3_25)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = local_t2p_l15077_6283c4f2c3_25
                            value_28 = value_27.tag
                            value_29 = value_28 == 0
                            value_30 = value_29
                            if not value_29:
                                value_31 = local_t2p_l15077_6283c4f2c3_25
                                value_32 = value_31.tag
                                value_33 = value_32 == 1
                                value_30 = value_33
                            if value_30:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = _Vector([], 0)
                                        local_t2p_l15078_4bad728f23_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = _roots.keep(local_t2p_l15078_4bad728f23_35)
                                    value_38 = value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_34 = value_40
                            else:
                                value_41 = local_t2p_l15077_6283c4f2c3_25
                                value_34 = value_41
                            value_42 = _roots.keep(value_34)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_9, value_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l15075_2da0ee1415_6)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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
