# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_boot_1_script_src_mjs_t2p_top_40757____61fa50f215(state) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_top_40757____61fa50f215"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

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

_linked_fn_boot_1_script_src_mjs_t2p_fn_21396____d382b3a02e = False
def fn_boot_1_script_src_mjs_t2p_fn_21396____d382b3a02e(state, local_t2p_l649_05842a0753_0, local_t2p_l650_18d74559bc_1, local_t2p_l651_34cfb1359f_2, local_t2p_l652_5894f26a25_3, local_t2p_l653_07b27e793e_4, local_t2p_l654_678a640f03_5, local_t2p_l655_353af15445_6, local_t2p_l656_cd98ff9fb5_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_21396____d382b3a02e"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_21396____d382b3a02e, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_21396____d382b3a02e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_21396____d382b3a02e = True
    with state._heap.frame(state, (local_t2p_l649_05842a0753_0, local_t2p_l650_18d74559bc_1, local_t2p_l651_34cfb1359f_2, local_t2p_l652_5894f26a25_3, local_t2p_l653_07b27e793e_4, local_t2p_l654_678a640f03_5, local_t2p_l655_353af15445_6, local_t2p_l656_cd98ff9fb5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("message")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l657_7d4f4a1a81_11 = value_11
                _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("reason")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l658_63d3135f75_15 = value_15
                _roots.scopes[-1].append(local_t2p_l658_63d3135f75_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l657_7d4f4a1a81_11
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l649_05842a0753_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l656_cd98ff9fb5_7.get()
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_26], 1)
                        local_t2p_l659_baca5b472a_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l659_baca5b472a_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("describeError")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l658_63d3135f75_15
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l657_7d4f4a1a81_11
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l660_4f8a1c8e3f_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l660_4f8a1c8e3f_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "startsWith"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l661_e945fede9b_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l661_e945fede9b_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l660_4f8a1c8e3f_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l661_e945fede9b_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l662_a458eb8ed8_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l662_a458eb8ed8_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l660_4f8a1c8e3f_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l661_e945fede9b_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l650_18d74559bc_1.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_65], 1))
                            local_t2p_l663_97fcd78a94_66 = _roots.bind(_Cell(value_66))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l663_97fcd78a94_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                if value_74:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_76 = local_t2p_l657_7d4f4a1a81_11
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                            _stmt_stack[-1].append(value_78)
                            local_t2p_l664_0e5f0726fa_78 = value_78
                            _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_78)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l664_0e5f0726fa_78
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = "slice"
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_81, value_84)
                            _stmt_stack[-1].append(value_85)
                            local_t2p_l665_f03452befc_85 = value_85
                            _roots.scopes[-1].append(local_t2p_l665_f03452befc_85)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_87 = local_t2p_l664_0e5f0726fa_78
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l665_f03452befc_85
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                            _stmt_stack[-1].append(value_91)
                            local_t2p_l666_e16dd55cc3_91 = value_91
                            _roots.scopes[-1].append(local_t2p_l666_e16dd55cc3_91)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = local_t2p_l666_e16dd55cc3_91
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l664_0e5f0726fa_78
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l665_f03452befc_85
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        with _roots.heap.scope_context:
                            try:
                                value_99 = 16.0
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                                value_101 = _Cell(value_100)
                                value_102 = _Vector([value_101], 1)
                                local_t2p_l667_78a377b956_102 = _roots.bind(_Cell(value_102))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_104 = _roots.keep(local_t2p_l667_78a377b956_102)
                            value_105 = value_104
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_94, value_96, value_98, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = value_107
                    value_75 = value_108
                else:
                    value_109 = local_t2p_l657_7d4f4a1a81_11
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_75 = value_111
                value_112 = _Cell(value_75)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_112)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_114 = local_t2p_l658_63d3135f75_15
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l668_105b601752_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l668_105b601752_116)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l668_105b601752_116
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = "includes"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l669_b5eb9cb06d_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l669_b5eb9cb06d_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l668_105b601752_116
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l669_b5eb9cb06d_123
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l670_82db0306ec_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l670_82db0306ec_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = local_t2p_l670_82db0306ec_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l668_105b601752_116
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = local_t2p_l669_b5eb9cb06d_123
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    with _roots.heap.scope_context:
                        try:
                            value_137 = local_t2p_l655_353af15445_6.get()
                            value_138 = _Cell(value_137)
                            value_139 = _Vector([value_138], 1)
                            local_t2p_l671_de96e09137_139 = _roots.bind(_Cell(value_139))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = _roots.keep(local_t2p_l671_de96e09137_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                if value_147:
                    value_149 = local_t2p_l658_63d3135f75_15
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_148 = value_151
                else:
                    value_152 = ""
                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                    _stmt_stack[-1].append(value_153)
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l655_353af15445_6.get()
                    _stmt_stack[-1].append(value_155)
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_154, value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = ": "
                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = local_t2p_l658_63d3135f75_15
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = ""
                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                    _stmt_stack[-1].append(value_171)
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_169, value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_163, value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_160, value_176)
                    _stmt_stack[-1].append(value_177)
                    value_148 = value_177
                _roots.operands[0].append(value_148)
                return value_148
            except (_Return, _Thrown) as _stmt_error:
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
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_178)
                return value_178
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_3b6e4dee9d = False
def fn_boot_1_script_src_mjs_t2p_async_22255_22_3b6e4dee9d(state, local_t2p_l800_01416cdfca_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22255_22_3b6e4dee9d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_3b6e4dee9d, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_3b6e4dee9d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_3b6e4dee9d = True
    with state._heap.frame(state, (local_t2p_l800_01416cdfca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l800_01416cdfca_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l800_01416cdfca_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_2296b46235 = False
def fn_boot_1_script_src_mjs_t2p_async_22255_22_2296b46235(state, local_t2p_l808_fcfd6368a8_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22255_22_2296b46235"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_2296b46235, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_2296b46235:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_2296b46235 = True
    with state._heap.frame(state, (local_t2p_l808_fcfd6368a8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("tasks_22265")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l808_fcfd6368a8_0.get()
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
                value_10 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22255_22_608b10c520(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22255_22_608b10c520, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22255_22_608b10c520), (state, ))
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_22374____0cbae0263c = False
def fn_boot_1_script_src_mjs_t2p_fn_22374____0cbae0263c(state, local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_22374____0cbae0263c"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_22374____0cbae0263c, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_22374____0cbae0263c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_fn_22374____0cbae0263c = True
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
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_9, value_13)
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
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_18, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_15, value_29)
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
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_12564____f55b586193:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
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
                                    value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_84, value_86)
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
    global _linked_fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
                            value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_27, value_29, value_31, value_32)
                        except (_Return, _Thrown) as _stmt_error:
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
    global _linked_fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e, unit_232313f05355, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_13304___69e771e65e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
                            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_44, value_46, value_48, value_49)
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_14196____9044bac8d0 = False
def fn_boot_1_script_src_mjs_t2p_call_14196____9044bac8d0(state, local_t2p_l2232_404e9e3f0f_0, local_t2p_l2233_2bdeed0a57_1, local_t2p_l2234_5f94661316_2, local_t2p_l2235_c0d4f60c97_3, local_t2p_l2236_4678a28fb0_4, local_t2p_l2237_6750f387a5_5, local_t2p_l2238_9b79c57cb6_6, local_t2p_l2239_37526dad64_7, local_t2p_l2240_ef94eb23d6_8, local_t2p_l2241_fc2f39dc5b_9, local_t2p_l2242_5801068fa5_10, local_t2p_l2243_4c84cda429_11, local_t2p_l2244_fba5a58686_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_14196____9044bac8d0"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_14196____9044bac8d0, unit_4546ae49b926
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_14196____9044bac8d0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        _linked_fn_boot_1_script_src_mjs_t2p_call_14196____9044bac8d0 = True
    with state._heap.frame(state, (local_t2p_l2232_404e9e3f0f_0, local_t2p_l2233_2bdeed0a57_1, local_t2p_l2234_5f94661316_2, local_t2p_l2235_c0d4f60c97_3, local_t2p_l2236_4678a28fb0_4, local_t2p_l2237_6750f387a5_5, local_t2p_l2238_9b79c57cb6_6, local_t2p_l2239_37526dad64_7, local_t2p_l2240_ef94eb23d6_8, local_t2p_l2241_fc2f39dc5b_9, local_t2p_l2242_5801068fa5_10, local_t2p_l2243_4c84cda429_11, local_t2p_l2244_fba5a58686_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2232_404e9e3f0f_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2233_2bdeed0a57_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2234_5f94661316_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2235_c0d4f60c97_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2236_4678a28fb0_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2237_6750f387a5_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2238_9b79c57cb6_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2239_37526dad64_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2240_ef94eb23d6_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2241_fc2f39dc5b_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2242_5801068fa5_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2243_4c84cda429_11.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_method_14196___86f0cf3827(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_37671df643 = False
def fn_boot_1_script_src_mjs_t2p_async_15283_15_37671df643(state, local_t2p_l2580_19b44a1460_0, local_t2p_l2581_f154437e68_1, local_t2p_l2582_efe31122bf_2, local_t2p_l2583_dabd083a48_3) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15283_15_37671df643"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_37671df643, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_37671df643:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_37671df643 = True
    with state._heap.frame(state, (local_t2p_l2580_19b44a1460_0, local_t2p_l2581_f154437e68_1, local_t2p_l2582_efe31122bf_2, local_t2p_l2583_dabd083a48_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2583_dabd083a48_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("id_15290")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2583_dabd083a48_3.get()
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
                value_13 = local_t2p_l2583_dabd083a48_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2580_19b44a1460_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2581_f154437e68_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2582_efe31122bf_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_15283_15_619ee33e24(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        return value_21(value_24, value_27, value_29)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_15283_15_619ee33e24, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_15283_15_619ee33e24), (state, capture0, capture1, capture2,))
                value_30 = _roots.keep(value_21(value_16, value_18, value_20))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_31)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_14236____09d0cf1ffd = False
def fn_boot_1_script_src_mjs_t2p_call_14236____09d0cf1ffd(state, local_t2p_l2667_ed06f3093e_0, local_t2p_l2668_88db75a495_1, local_t2p_l2669_51c0d98159_2, local_t2p_l2670_63dc496705_3, local_t2p_l2671_a152dd866f_4, local_t2p_l2672_71cba14d80_5, local_t2p_l2673_d95e56851b_6, local_t2p_l2674_2ea4419074_7, local_t2p_l2675_9c086e6359_8, local_t2p_l2676_d621fb9f8b_9, local_t2p_l2677_c0b0a795d2_10, local_t2p_l2678_e604e47136_11, local_t2p_l2679_6bc98fd03f_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_14236____09d0cf1ffd"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_14236____09d0cf1ffd, unit_58ae29564c0d, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_14236____09d0cf1ffd:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_14236____09d0cf1ffd = True
    with state._heap.frame(state, (local_t2p_l2667_ed06f3093e_0, local_t2p_l2668_88db75a495_1, local_t2p_l2669_51c0d98159_2, local_t2p_l2670_63dc496705_3, local_t2p_l2671_a152dd866f_4, local_t2p_l2672_71cba14d80_5, local_t2p_l2673_d95e56851b_6, local_t2p_l2674_2ea4419074_7, local_t2p_l2675_9c086e6359_8, local_t2p_l2676_d621fb9f8b_9, local_t2p_l2677_c0b0a795d2_10, local_t2p_l2678_e604e47136_11, local_t2p_l2679_6bc98fd03f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2667_ed06f3093e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2668_88db75a495_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2669_51c0d98159_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2670_63dc496705_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2671_a152dd866f_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2672_71cba14d80_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2673_d95e56851b_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2674_2ea4419074_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2675_9c086e6359_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2676_d621fb9f8b_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2677_c0b0a795d2_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2678_e604e47136_11.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l2679_6bc98fd03f_12.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l2679_6bc98fd03f_12.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(1.0)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_method_14236___914c74de62(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_42, value_47)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6ab4efb726 = False
def fn_boot_1_script_src_mjs_t2p_async_16379_16_6ab4efb726(state, local_t2p_l2902_bd0ea40e7b_0, local_t2p_l2903_7675bd90fe_1, local_t2p_l2904_3277d39b56_2, local_t2p_l2905_f27de97a05_3, local_t2p_l2906_b77548101b_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16379_16_6ab4efb726"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6ab4efb726, unit_06e791b0c2d8, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6ab4efb726:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_6ab4efb726 = True
    with state._heap.frame(state, (local_t2p_l2902_bd0ea40e7b_0, local_t2p_l2903_7675bd90fe_1, local_t2p_l2904_3277d39b56_2, local_t2p_l2905_f27de97a05_3, local_t2p_l2906_b77548101b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2906_b77548101b_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2906_b77548101b_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2907_8fb35d0450_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2907_8fb35d0450_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2907_8fb35d0450_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "reconcile"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2908_4886336e0d_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2908_4886336e0d_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2907_8fb35d0450_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2908_4886336e0d_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2909_b7755bb608_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2909_b7755bb608_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2909_b7755bb608_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2907_8fb35d0450_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2908_4886336e0d_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l2906_b77548101b_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("generation")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l2910_a4bd44e68c_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l2910_a4bd44e68c_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l2906_b77548101b_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2902_bd0ea40e7b_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2903_7675bd90fe_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2904_3277d39b56_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l2905_f27de97a05_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_16379_16_6749edecd5(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture3.get()
                        value_68 = _Cell(value_67)
                        return value_57(value_60, value_63, value_66, value_68)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_16379_16_6749edecd5, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_16379_16_6749edecd5), (state, capture0, capture1, capture2, capture3,))
                value_69 = _roots.keep(value_57(value_50, value_52, value_54, value_56))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_arrow_16_bbdc583968 = False
def fn_boot_1_script_src_mjs_t2p_async_arrow_16_bbdc583968(state, local_t2p_l2996_476de69057_0, local_t2p_l2997_9edd02748a_1, local_t2p_l2998_84fcc5a97f_2, local_t2p_l2999_1add79faf1_3, local_t2p_l3000_0369104f6f_4, local_t2p_l3001_4271ffbde1_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_arrow_16_bbdc583968"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_16_bbdc583968, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_16_bbdc583968:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_16_bbdc583968 = True
    with state._heap.frame(state, (local_t2p_l2996_476de69057_0, local_t2p_l2997_9edd02748a_1, local_t2p_l2998_84fcc5a97f_2, local_t2p_l2999_1add79faf1_3, local_t2p_l3000_0369104f6f_4, local_t2p_l3001_4271ffbde1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2996_476de69057_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3001_4271ffbde1_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3002_91894a82a2_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3002_91894a82a2_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l3002_91894a82a2_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l2996_476de69057_0.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l2997_9edd02748a_1.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l2998_84fcc5a97f_2.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l2999_1add79faf1_3.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            def value_25(capture0, capture1, capture2, capture3):
                                def invoke(argument4):
                                    return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_16379_16_ca4bdd60ce(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                                    value_28 = _Cell(value_27)
                                    value_29 = capture1.get()
                                    value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                                    value_31 = _Cell(value_30)
                                    value_32 = capture2.get()
                                    value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                                    value_34 = _Cell(value_33)
                                    value_35 = capture3.get()
                                    value_36 = _Cell(value_35)
                                    return value_25(value_28, value_31, value_34, value_36)
                                return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_16379_16_ca4bdd60ce, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_16379_16_ca4bdd60ce), (state, capture0, capture1, capture2, capture3,))
                            value_37 = _roots.keep(value_25(value_18, value_20, value_22, value_24))
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_38)
                            _stmt_stack[-1].append(value_39)
                            raise _Return(value_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l3003_bab5fb34ad_39 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l3002_91894a82a2_11
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l3003_bab5fb34ad_39.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_42, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l3002_91894a82a2_11
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    raise _Return(value_48)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_ce29cf274b = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_ce29cf274b(state, local_t2p_l3964_990294b1eb_0, local_t2p_l3965_c874aba7df_1, local_t2p_l3966_f57b819e72_2, local_t2p_l3967_1706607112_3, local_t2p_l3968_2f17905c87_4, local_t2p_l3969_46a3f15e86_5, local_t2p_l3970_61cc114561_6, local_t2p_l3971_c2edeb8537_7, local_t2p_l3972_7f885f5225_8, local_t2p_l3973_1c11759685_9, local_t2p_l3974_feccb46f36_10, local_t2p_l3975_583f97c7e8_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_ce29cf274b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_ce29cf274b, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_ce29cf274b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_ce29cf274b = True
    with state._heap.frame(state, (local_t2p_l3964_990294b1eb_0, local_t2p_l3965_c874aba7df_1, local_t2p_l3966_f57b819e72_2, local_t2p_l3967_1706607112_3, local_t2p_l3968_2f17905c87_4, local_t2p_l3969_46a3f15e86_5, local_t2p_l3970_61cc114561_6, local_t2p_l3971_c2edeb8537_7, local_t2p_l3972_7f885f5225_8, local_t2p_l3973_1c11759685_9, local_t2p_l3974_feccb46f36_10, local_t2p_l3975_583f97c7e8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3975_583f97c7e8_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3975_583f97c7e8_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("@t2:async:17849:17859:parameterInput")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3975_583f97c7e8_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3964_990294b1eb_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3965_c874aba7df_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3966_f57b819e72_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3967_1706607112_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3968_2f17905c87_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3969_46a3f15e86_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3970_61cc114561_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3971_c2edeb8537_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3972_7f885f5225_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3973_1c11759685_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l3974_feccb46f36_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_17828_17_17a3b006f9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_17828_17_17a3b006f9, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_17828_17_17a3b006f9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_68 = _roots.keep(value_45(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5(state, local_t2p_l4185_80fcf13c7b_0, local_t2p_l4186_0db3545368_1, local_t2p_l4187_3975e7154c_2, local_t2p_l4188_57a07224e6_3, local_t2p_l4189_d29c797048_4, local_t2p_l4190_c6f3de03d6_5, local_t2p_l4191_8fe4024c4d_6, local_t2p_l4192_b60664d868_7, local_t2p_l4193_3af312b69d_8, local_t2p_l4194_6e6c684be9_9, local_t2p_l4195_26adb01b9e_10, local_t2p_l4196_a86c80931f_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5 = True
    with state._heap.frame(state, (local_t2p_l4185_80fcf13c7b_0, local_t2p_l4186_0db3545368_1, local_t2p_l4187_3975e7154c_2, local_t2p_l4188_57a07224e6_3, local_t2p_l4189_d29c797048_4, local_t2p_l4190_c6f3de03d6_5, local_t2p_l4191_8fe4024c4d_6, local_t2p_l4192_b60664d868_7, local_t2p_l4193_3af312b69d_8, local_t2p_l4194_6e6c684be9_9, local_t2p_l4195_26adb01b9e_10, local_t2p_l4196_a86c80931f_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4196_a86c80931f_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4185_80fcf13c7b_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4186_0db3545368_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4187_3975e7154c_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4188_57a07224e6_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4189_d29c797048_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4190_c6f3de03d6_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4191_8fe4024c4d_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4192_b60664d868_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4193_3af312b69d_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4194_6e6c684be9_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4195_26adb01b9e_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18342_19_2a9615faab(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture7.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture8.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture9.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture10.get()
                        value_59 = _Cell(value_58)
                        return value_37(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18342_19_2a9615faab, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18342_19_2a9615faab), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_60 = _roots.keep(value_37(value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_61)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_cef6f76201 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_cef6f76201(state, local_t2p_l4291_a93d966478_0, local_t2p_l4292_f2f1684746_1, local_t2p_l4293_e9a95daf35_2, local_t2p_l4294_6c49dd3e9d_3, local_t2p_l4295_72d754f6b5_4, local_t2p_l4296_4536c748fc_5, local_t2p_l4297_842e97df38_6, local_t2p_l4298_4e0839c57d_7, local_t2p_l4299_c7f88130e9_8, local_t2p_l4300_0890868588_9, local_t2p_l4301_41b7b18b3e_10, local_t2p_l4302_b83e4fafd0_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_cef6f76201"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_cef6f76201, unit_2a1fc5025fbf, unit_37e901b13eb8, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_cef6f76201:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_cef6f76201 = True
    with state._heap.frame(state, (local_t2p_l4291_a93d966478_0, local_t2p_l4292_f2f1684746_1, local_t2p_l4293_e9a95daf35_2, local_t2p_l4294_6c49dd3e9d_3, local_t2p_l4295_72d754f6b5_4, local_t2p_l4296_4536c748fc_5, local_t2p_l4297_842e97df38_6, local_t2p_l4298_4e0839c57d_7, local_t2p_l4299_c7f88130e9_8, local_t2p_l4300_0890868588_9, local_t2p_l4301_41b7b18b3e_10, local_t2p_l4302_b83e4fafd0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4302_b83e4fafd0_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4302_b83e4fafd0_11.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4291_a93d966478_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4292_f2f1684746_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4293_e9a95daf35_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l4294_6c49dd3e9d_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l4295_72d754f6b5_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l4296_4536c748fc_5.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l4297_842e97df38_6.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l4298_4e0839c57d_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l4299_c7f88130e9_8.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l4300_0890868588_9.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l4301_41b7b18b3e_10.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_19_fa28d30921(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture1.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture2.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture3.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture4.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture5.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture6.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture7.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture8.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture9.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture10.get()
                                value_64 = _Cell(value_63)
                                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_19_fa28d30921, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_19_fa28d30921), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_65 = _roots.keep(value_42(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l4302_b83e4fafd0_11.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l4291_a93d966478_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l4292_f2f1684746_1.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l4293_e9a95daf35_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l4294_6c49dd3e9d_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l4295_72d754f6b5_4.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l4296_4536c748fc_5.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l4297_842e97df38_6.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l4298_4e0839c57d_7.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l4299_c7f88130e9_8.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l4300_0890868588_9.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l4301_41b7b18b3e_10.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_7299a9d095(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114)
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_7299a9d095, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_7299a9d095), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_115 = _roots.keep(value_92(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_116)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_22e1b708d9 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_22e1b708d9(state, local_t2p_l4791_b0cbd07318_0, local_t2p_l4792_b54250eeb6_1, local_t2p_l4793_540195b9e8_2, local_t2p_l4794_3555f386b6_3, local_t2p_l4795_1df9e3ce57_4, local_t2p_l4796_3728be6f79_5, local_t2p_l4797_99afa7bead_6, local_t2p_l4798_6e365cd059_7, local_t2p_l4799_b8b7c58b81_8, local_t2p_l4800_b9d8fc4742_9, local_t2p_l4801_7d2cc3fdf6_10, local_t2p_l4802_f77a654dd1_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_22e1b708d9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_22e1b708d9, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_22e1b708d9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_22e1b708d9 = True
    with state._heap.frame(state, (local_t2p_l4791_b0cbd07318_0, local_t2p_l4792_b54250eeb6_1, local_t2p_l4793_540195b9e8_2, local_t2p_l4794_3555f386b6_3, local_t2p_l4795_1df9e3ce57_4, local_t2p_l4796_3728be6f79_5, local_t2p_l4797_99afa7bead_6, local_t2p_l4798_6e365cd059_7, local_t2p_l4799_b8b7c58b81_8, local_t2p_l4800_b9d8fc4742_9, local_t2p_l4801_7d2cc3fdf6_10, local_t2p_l4802_f77a654dd1_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4802_f77a654dd1_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4791_b0cbd07318_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4792_b54250eeb6_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4793_540195b9e8_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4794_3555f386b6_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4795_1df9e3ce57_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4796_3728be6f79_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4797_99afa7bead_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4798_6e365cd059_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4799_b8b7c58b81_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4800_b9d8fc4742_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4801_7d2cc3fdf6_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18342_19_9badbd0314(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture7.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture8.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture9.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture10.get()
                        value_59 = _Cell(value_58)
                        return value_37(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18342_19_9badbd0314, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18342_19_9badbd0314), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_60 = _roots.keep(value_37(value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(0.0)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_14, value_61, value_62)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9e6decca17 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_9e6decca17(state, local_t2p_l4871_f5fbb0fa9c_0, local_t2p_l4872_d5c9bf09f1_1, local_t2p_l4873_8423ebc60c_2, local_t2p_l4874_9c559fd729_3, local_t2p_l4875_e2b7bce7f6_4, local_t2p_l4876_0a4aa37e51_5, local_t2p_l4877_a223293d71_6, local_t2p_l4878_053f4a50ce_7, local_t2p_l4879_23018b4869_8, local_t2p_l4880_d467fd5f5f_9, local_t2p_l4881_d323ad1819_10, local_t2p_l4882_e9863786b3_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_9e6decca17"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9e6decca17, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9e6decca17:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_9e6decca17 = True
    with state._heap.frame(state, (local_t2p_l4871_f5fbb0fa9c_0, local_t2p_l4872_d5c9bf09f1_1, local_t2p_l4873_8423ebc60c_2, local_t2p_l4874_9c559fd729_3, local_t2p_l4875_e2b7bce7f6_4, local_t2p_l4876_0a4aa37e51_5, local_t2p_l4877_a223293d71_6, local_t2p_l4878_053f4a50ce_7, local_t2p_l4879_23018b4869_8, local_t2p_l4880_d467fd5f5f_9, local_t2p_l4881_d323ad1819_10, local_t2p_l4882_e9863786b3_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4882_e9863786b3_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4882_e9863786b3_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4871_f5fbb0fa9c_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4872_d5c9bf09f1_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4873_8423ebc60c_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4874_9c559fd729_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4875_e2b7bce7f6_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4876_0a4aa37e51_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4877_a223293d71_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4878_053f4a50ce_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4879_23018b4869_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4880_d467fd5f5f_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4881_d323ad1819_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture9.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture10.get()
                        value_63 = _Cell(value_62)
                        return value_41(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_64 = _roots.keep(value_41(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_14, value_18, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3526a131a0 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_3526a131a0(state, local_t2p_l4927_f8a32331a2_0, local_t2p_l4928_c37911db75_1, local_t2p_l4929_646c74d494_2, local_t2p_l4930_2d3e7b4f5b_3, local_t2p_l4931_9f3a8d1eba_4, local_t2p_l4932_c7795d406e_5, local_t2p_l4933_c0887b1807_6, local_t2p_l4934_b0ef8b0e14_7, local_t2p_l4935_12912bcad8_8, local_t2p_l4936_958a568ca7_9, local_t2p_l4937_4acfc0083f_10, local_t2p_l4938_5862412e80_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_3526a131a0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3526a131a0, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3526a131a0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3526a131a0 = True
    with state._heap.frame(state, (local_t2p_l4927_f8a32331a2_0, local_t2p_l4928_c37911db75_1, local_t2p_l4929_646c74d494_2, local_t2p_l4930_2d3e7b4f5b_3, local_t2p_l4931_9f3a8d1eba_4, local_t2p_l4932_c7795d406e_5, local_t2p_l4933_c0887b1807_6, local_t2p_l4934_b0ef8b0e14_7, local_t2p_l4935_12912bcad8_8, local_t2p_l4936_958a568ca7_9, local_t2p_l4937_4acfc0083f_10, local_t2p_l4938_5862412e80_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4938_5862412e80_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4938_5862412e80_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4927_f8a32331a2_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4928_c37911db75_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4929_646c74d494_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4930_2d3e7b4f5b_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4931_9f3a8d1eba_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4932_c7795d406e_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4933_c0887b1807_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4934_b0ef8b0e14_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4935_12912bcad8_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4936_958a568ca7_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4937_4acfc0083f_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture9.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture10.get()
                        value_63 = _Cell(value_62)
                        return value_41(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_64 = _roots.keep(value_41(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_14, value_18, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_e2fb94f36a = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_e2fb94f36a(state, local_t2p_l4955_6a0079eda9_0, local_t2p_l4956_aaa4452d9f_1, local_t2p_l4957_6fe1f7b42d_2, local_t2p_l4958_81c98f62f7_3, local_t2p_l4959_40d02c64c0_4, local_t2p_l4960_cee47f3465_5, local_t2p_l4961_d731338161_6, local_t2p_l4962_152aed8a56_7, local_t2p_l4963_230953d218_8, local_t2p_l4964_e458f1b087_9, local_t2p_l4965_906a663b41_10, local_t2p_l4966_bc6da5f79b_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_e2fb94f36a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_e2fb94f36a, unit_2a1fc5025fbf, unit_37e901b13eb8, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_e2fb94f36a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_e2fb94f36a = True
    with state._heap.frame(state, (local_t2p_l4955_6a0079eda9_0, local_t2p_l4956_aaa4452d9f_1, local_t2p_l4957_6fe1f7b42d_2, local_t2p_l4958_81c98f62f7_3, local_t2p_l4959_40d02c64c0_4, local_t2p_l4960_cee47f3465_5, local_t2p_l4961_d731338161_6, local_t2p_l4962_152aed8a56_7, local_t2p_l4963_230953d218_8, local_t2p_l4964_e458f1b087_9, local_t2p_l4965_906a663b41_10, local_t2p_l4966_bc6da5f79b_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4966_bc6da5f79b_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4966_bc6da5f79b_11.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4955_6a0079eda9_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4956_aaa4452d9f_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4957_6fe1f7b42d_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l4958_81c98f62f7_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l4959_40d02c64c0_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l4960_cee47f3465_5.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l4961_d731338161_6.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l4962_152aed8a56_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l4963_230953d218_8.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l4964_e458f1b087_9.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l4965_906a663b41_10.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_da07ba2cbc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture1.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture2.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture3.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture4.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture5.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture6.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture7.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture8.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture9.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture10.get()
                                value_64 = _Cell(value_63)
                                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_da07ba2cbc, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18342_19_da07ba2cbc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_65 = _roots.keep(value_42(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l4966_bc6da5f79b_11.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l4955_6a0079eda9_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l4956_aaa4452d9f_1.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l4957_6fe1f7b42d_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l4958_81c98f62f7_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l4959_40d02c64c0_4.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l4960_cee47f3465_5.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l4961_d731338161_6.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l4962_152aed8a56_7.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l4963_230953d218_8.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l4964_e458f1b087_9.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l4965_906a663b41_10.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_95b626b154), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_115 = _roots.keep(value_92(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_116)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_c3ff00b77a = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_c3ff00b77a(state, local_t2p_l5095_9a905ebc83_0, local_t2p_l5096_dcb36aefd5_1, local_t2p_l5097_1c3b9fc206_2, local_t2p_l5098_0bf17748fd_3, local_t2p_l5099_e5e79b65eb_4, local_t2p_l5100_e87849f283_5, local_t2p_l5101_605a439bf7_6, local_t2p_l5102_9cdc7caa64_7, local_t2p_l5103_e7d95fd790_8, local_t2p_l5104_7ab4c773ea_9, local_t2p_l5105_12cbc62b74_10, local_t2p_l5106_3121d7484e_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_c3ff00b77a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_c3ff00b77a, unit_757fa30fdc3a, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_c3ff00b77a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_c3ff00b77a = True
    with state._heap.frame(state, (local_t2p_l5095_9a905ebc83_0, local_t2p_l5096_dcb36aefd5_1, local_t2p_l5097_1c3b9fc206_2, local_t2p_l5098_0bf17748fd_3, local_t2p_l5099_e5e79b65eb_4, local_t2p_l5100_e87849f283_5, local_t2p_l5101_605a439bf7_6, local_t2p_l5102_9cdc7caa64_7, local_t2p_l5103_e7d95fd790_8, local_t2p_l5104_7ab4c773ea_9, local_t2p_l5105_12cbc62b74_10, local_t2p_l5106_3121d7484e_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5106_3121d7484e_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5095_9a905ebc83_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5096_dcb36aefd5_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5097_1c3b9fc206_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5098_0bf17748fd_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5099_e5e79b65eb_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5100_e87849f283_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5101_605a439bf7_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5102_9cdc7caa64_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5103_e7d95fd790_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5104_7ab4c773ea_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5105_12cbc62b74_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_19_a2ec692d5a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture7.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture8.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture9.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture10.get()
                        value_59 = _Cell(value_58)
                        return value_37(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_19_a2ec692d5a, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_19_a2ec692d5a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_60 = _roots.keep(value_37(value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_14, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l5106_3121d7484e_11.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l5095_9a905ebc83_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l5096_dcb36aefd5_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l5097_1c3b9fc206_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l5098_0bf17748fd_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l5099_e5e79b65eb_4.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l5100_e87849f283_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l5101_605a439bf7_6.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l5102_9cdc7caa64_7.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l5103_e7d95fd790_8.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l5104_7ab4c773ea_9.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l5105_12cbc62b74_10.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_19_4f3e29249e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_88 = capture0.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture1.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture2.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture3.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture4.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture5.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture6.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture7.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture8.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture9.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture10.get()
                        value_109 = _Cell(value_108)
                        return value_87(value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_19_4f3e29249e, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_19_4f3e29249e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_110 = _roots.keep(value_87(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86))
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_64, value_111)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_f4808c96fb = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_f4808c96fb(state, local_t2p_l5171_31ac6b45f4_0, local_t2p_l5172_8e612ae135_1, local_t2p_l5173_7100727f6e_2, local_t2p_l5174_5b07d0c4c8_3, local_t2p_l5175_e830576996_4, local_t2p_l5176_2ed8b81788_5, local_t2p_l5177_d17d87b9fb_6, local_t2p_l5178_ce9567a06b_7, local_t2p_l5179_1f46eddb3f_8, local_t2p_l5180_e55b4cdb89_9, local_t2p_l5181_0683362c14_10, local_t2p_l5182_a82fb0a9d1_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_f4808c96fb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_f4808c96fb, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_f4808c96fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_f4808c96fb = True
    with state._heap.frame(state, (local_t2p_l5171_31ac6b45f4_0, local_t2p_l5172_8e612ae135_1, local_t2p_l5173_7100727f6e_2, local_t2p_l5174_5b07d0c4c8_3, local_t2p_l5175_e830576996_4, local_t2p_l5176_2ed8b81788_5, local_t2p_l5177_d17d87b9fb_6, local_t2p_l5178_ce9567a06b_7, local_t2p_l5179_1f46eddb3f_8, local_t2p_l5180_e55b4cdb89_9, local_t2p_l5181_0683362c14_10, local_t2p_l5182_a82fb0a9d1_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5182_a82fb0a9d1_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("row_18939")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("row")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, value_15, value_16, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l5182_a82fb0a9d1_11.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5171_31ac6b45f4_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5172_8e612ae135_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5173_7100727f6e_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5174_5b07d0c4c8_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5175_e830576996_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5176_2ed8b81788_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5177_d17d87b9fb_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5178_ce9567a06b_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5179_1f46eddb3f_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5180_e55b4cdb89_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5181_0683362c14_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_18_f5ce693978(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                        return value_43(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_18_f5ce693978, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18342_18_f5ce693978), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_66 = _roots.keep(value_43(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_d2cb715af5 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_d2cb715af5(state, local_t2p_l5356_fb27fe4469_0, local_t2p_l5357_fd85f1ecdc_1, local_t2p_l5358_869f1b07d6_2, local_t2p_l5359_4e81b7e6ae_3, local_t2p_l5360_c6fa0303af_4, local_t2p_l5361_a9dfc09665_5, local_t2p_l5362_04d49c2f7f_6, local_t2p_l5363_802d5c9629_7, local_t2p_l5364_da830f4043_8, local_t2p_l5365_0a5b38e574_9, local_t2p_l5366_c4aabee191_10, local_t2p_l5367_c836ffb1b1_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_d2cb715af5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_d2cb715af5, unit_4546ae49b926, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_d2cb715af5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_d2cb715af5 = True
    with state._heap.frame(state, (local_t2p_l5356_fb27fe4469_0, local_t2p_l5357_fd85f1ecdc_1, local_t2p_l5358_869f1b07d6_2, local_t2p_l5359_4e81b7e6ae_3, local_t2p_l5360_c6fa0303af_4, local_t2p_l5361_a9dfc09665_5, local_t2p_l5362_04d49c2f7f_6, local_t2p_l5363_802d5c9629_7, local_t2p_l5364_da830f4043_8, local_t2p_l5365_0a5b38e574_9, local_t2p_l5366_c4aabee191_10, local_t2p_l5367_c836ffb1b1_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5367_c836ffb1b1_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5367_c836ffb1b1_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("entry_18708")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("fiber")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l5367_c836ffb1b1_11.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5356_fb27fe4469_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5357_fd85f1ecdc_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5358_869f1b07d6_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5359_4e81b7e6ae_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5360_c6fa0303af_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5361_a9dfc09665_5.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5362_04d49c2f7f_6.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5363_802d5c9629_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5364_da830f4043_8.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5365_0a5b38e574_9.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5366_c4aabee191_10.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_18_6120e756dc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_18_6120e756dc, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_18_6120e756dc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_71 = _roots.keep(value_48(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_6bb73d6d08 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_6bb73d6d08(state, local_t2p_l5444_6ffce4990d_0, local_t2p_l5445_558274d95e_1, local_t2p_l5446_1eb4c98a24_2, local_t2p_l5447_97bca7c699_3, local_t2p_l5448_f498791492_4, local_t2p_l5449_1726031b55_5, local_t2p_l5450_680113e721_6, local_t2p_l5451_84553ad5b6_7, local_t2p_l5452_0e20634525_8, local_t2p_l5453_9198a008ac_9, local_t2p_l5454_191932f4b1_10, local_t2p_l5455_dc946a4fbb_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_6bb73d6d08"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_6bb73d6d08, unit_757fa30fdc3a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_6bb73d6d08:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_6bb73d6d08 = True
    with state._heap.frame(state, (local_t2p_l5444_6ffce4990d_0, local_t2p_l5445_558274d95e_1, local_t2p_l5446_1eb4c98a24_2, local_t2p_l5447_97bca7c699_3, local_t2p_l5448_f498791492_4, local_t2p_l5449_1726031b55_5, local_t2p_l5450_680113e721_6, local_t2p_l5451_84553ad5b6_7, local_t2p_l5452_0e20634525_8, local_t2p_l5453_9198a008ac_9, local_t2p_l5454_191932f4b1_10, local_t2p_l5455_dc946a4fbb_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5455_dc946a4fbb_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("id_18705")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5455_dc946a4fbb_11.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_14, value_15, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l5455_dc946a4fbb_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5444_6ffce4990d_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5445_558274d95e_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5446_1eb4c98a24_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5447_97bca7c699_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5448_f498791492_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5449_1726031b55_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5450_680113e721_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5451_84553ad5b6_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5452_0e20634525_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5453_9198a008ac_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5454_191932f4b1_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_f1e1121cb7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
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
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_f1e1121cb7, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_f1e1121cb7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_68 = _roots.keep(value_45(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2 = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2(state, local_t2p_l6396_55efd35139_0, local_t2p_l6397_34ee737548_1, local_t2p_l6398_639febf0e8_2, local_t2p_l6399_630e9ec092_3, local_t2p_l6400_3aea37731f_4, local_t2p_l6401_547c7200b0_5, local_t2p_l6402_c2fd9e9bf7_6, local_t2p_l6403_e4c9eb5b35_7, local_t2p_l6404_a9ebb170b3_8, local_t2p_l6405_03316d618e_9, local_t2p_l6406_97d3c15d78_10, local_t2p_l6407_eb865fe1e5_11, local_t2p_l6408_f06e313bcf_12, local_t2p_l6409_2449cbb814_13, local_t2p_l6410_539d149342_14, local_t2p_l6411_cef7b3cde4_15, local_t2p_l6412_84099ccb17_16, local_t2p_l6413_823b2a097c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2, unit_06e791b0c2d8, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2504_712026b2a2 = True
    with state._heap.frame(state, (local_t2p_l6396_55efd35139_0, local_t2p_l6397_34ee737548_1, local_t2p_l6398_639febf0e8_2, local_t2p_l6399_630e9ec092_3, local_t2p_l6400_3aea37731f_4, local_t2p_l6401_547c7200b0_5, local_t2p_l6402_c2fd9e9bf7_6, local_t2p_l6403_e4c9eb5b35_7, local_t2p_l6404_a9ebb170b3_8, local_t2p_l6405_03316d618e_9, local_t2p_l6406_97d3c15d78_10, local_t2p_l6407_eb865fe1e5_11, local_t2p_l6408_f06e313bcf_12, local_t2p_l6409_2449cbb814_13, local_t2p_l6410_539d149342_14, local_t2p_l6411_cef7b3cde4_15, local_t2p_l6412_84099ccb17_16, local_t2p_l6413_823b2a097c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6413_823b2a097c_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6396_55efd35139_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6397_34ee737548_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6398_639febf0e8_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6399_630e9ec092_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6400_3aea37731f_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6401_547c7200b0_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6402_c2fd9e9bf7_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6403_e4c9eb5b35_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6404_a9ebb170b3_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6405_03316d618e_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6406_97d3c15d78_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6407_eb865fe1e5_11.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6408_f06e313bcf_12.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6409_2449cbb814_13.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6410_539d149342_14.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6411_cef7b3cde4_15.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6412_84099ccb17_16.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_genmethod_2504_5d8c4ae9d1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                        value_82 = capture12.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture13.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture14.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture15.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture16.get()
                        value_91 = _Cell(value_90)
                        return value_57(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_genmethod_2504_5d8c4ae9d1, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_genmethod_2504_5d8c4ae9d1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_92 = _roots.keep(value_57(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_20, value_22, value_93)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093 = False
def fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093(state, local_t2p_l6599_315fffee87_0, local_t2p_l6600_c3925d6da4_1, local_t2p_l6601_11b1616e90_2, local_t2p_l6602_7d6cf6ec0c_3, local_t2p_l6603_6a3c30d62e_4, local_t2p_l6604_535c4ad1ca_5, local_t2p_l6605_5e0f8fdbf0_6, local_t2p_l6606_aa83c08f5a_7, local_t2p_l6607_193a618702_8, local_t2p_l6608_19dc96d70e_9, local_t2p_l6609_caeaa03b76_10, local_t2p_l6610_9a07cbf52f_11, local_t2p_l6611_e902162309_12, local_t2p_l6612_588c408449_13, local_t2p_l6613_2aa09bbf27_14, local_t2p_l6614_844309ae70_15, local_t2p_l6615_af58ee4183_16, local_t2p_l6616_ae02293f16_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093, unit_2a1fc5025fbf, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_48a24c8093 = True
    with state._heap.frame(state, (local_t2p_l6599_315fffee87_0, local_t2p_l6600_c3925d6da4_1, local_t2p_l6601_11b1616e90_2, local_t2p_l6602_7d6cf6ec0c_3, local_t2p_l6603_6a3c30d62e_4, local_t2p_l6604_535c4ad1ca_5, local_t2p_l6605_5e0f8fdbf0_6, local_t2p_l6606_aa83c08f5a_7, local_t2p_l6607_193a618702_8, local_t2p_l6608_19dc96d70e_9, local_t2p_l6609_caeaa03b76_10, local_t2p_l6610_9a07cbf52f_11, local_t2p_l6611_e902162309_12, local_t2p_l6612_588c408449_13, local_t2p_l6613_2aa09bbf27_14, local_t2p_l6614_844309ae70_15, local_t2p_l6615_af58ee4183_16, local_t2p_l6616_ae02293f16_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6616_ae02293f16_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l6616_ae02293f16_17.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l6599_315fffee87_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l6600_c3925d6da4_1.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l6601_11b1616e90_2.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6602_7d6cf6ec0c_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l6603_6a3c30d62e_4.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l6604_535c4ad1ca_5.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l6605_5e0f8fdbf0_6.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l6606_aa83c08f5a_7.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l6607_193a618702_8.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l6608_19dc96d70e_9.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l6609_caeaa03b76_10.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l6610_9a07cbf52f_11.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l6611_e902162309_12.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l6612_588c408449_13.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l6613_2aa09bbf27_14.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6614_844309ae70_15.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l6615_af58ee4183_16.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        def value_58(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_19b7f2bb7a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_59 = capture0.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture1.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture2.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture3.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture4.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture5.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture6.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture7.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture8.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture9.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture10.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture11.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture12.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture13.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture14.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture15.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture16.get()
                                value_92 = _Cell(value_91)
                                return value_58(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_19b7f2bb7a, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_19b7f2bb7a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_93 = _roots.keep(value_58(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57))
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_94)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_96 = local_t2p_l6616_ae02293f16_17.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l6599_315fffee87_0.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l6600_c3925d6da4_1.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l6601_11b1616e90_2.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l6602_7d6cf6ec0c_3.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l6603_6a3c30d62e_4.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l6604_535c4ad1ca_5.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l6605_5e0f8fdbf0_6.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l6606_aa83c08f5a_7.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l6607_193a618702_8.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l6608_19dc96d70e_9.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l6609_caeaa03b76_10.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l6610_9a07cbf52f_11.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l6611_e902162309_12.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l6612_588c408449_13.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l6613_2aa09bbf27_14.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l6614_844309ae70_15.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l6615_af58ee4183_16.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        def value_132(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_25225_25_540fbc6293(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_133 = capture0.get()
                                value_134 = _Cell(value_133)
                                value_135 = capture1.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture2.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture3.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture4.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture5.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture6.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture7.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture8.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture9.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture10.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture11.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture12.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture13.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture14.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture15.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture16.get()
                                value_166 = _Cell(value_165)
                                return value_132(value_134, value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_25225_25_540fbc6293, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_25225_25_540fbc6293), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_167 = _roots.keep(value_132(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131))
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_97, value_168)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_method_27205___91781eaf80 = False
def fn_boot_1_script_src_mjs_t2p_method_27205___91781eaf80(state, local_t2p_l7106_fef015c9d7_0, local_t2p_l7107_13f55b085a_1, local_t2p_l7108_a5f0511182_2, local_t2p_l7109_378186fc0b_3, local_t2p_l7110_9346cdbb20_4, local_t2p_l7111_848ff13d99_5, local_t2p_l7112_a4d5508b91_6, local_t2p_l7113_444fee84aa_7, local_t2p_l7114_18273877da_8, local_t2p_l7115_890062c2b7_9, local_t2p_l7116_1dfa39886f_10, local_t2p_l7117_a0e4c9cb9a_11, local_t2p_l7118_636b69c97b_12, local_t2p_l7119_79fa7df389_13, local_t2p_l7120_64bbfde737_14, local_t2p_l7121_38af7748f8_15, local_t2p_l7122_31516f33cc_16, local_t2p_l7123_4a16e8de32_17, local_t2p_l7124_9f20be127c_18, local_t2p_l7125_759f156c21_19):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_27205___91781eaf80"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_27205___91781eaf80, unit_232313f05355, unit_2a1fc5025fbf, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_27205___91781eaf80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_method_27205___91781eaf80 = True
    with state._heap.frame(state, (local_t2p_l7106_fef015c9d7_0, local_t2p_l7107_13f55b085a_1, local_t2p_l7108_a5f0511182_2, local_t2p_l7109_378186fc0b_3, local_t2p_l7110_9346cdbb20_4, local_t2p_l7111_848ff13d99_5, local_t2p_l7112_a4d5508b91_6, local_t2p_l7113_444fee84aa_7, local_t2p_l7114_18273877da_8, local_t2p_l7115_890062c2b7_9, local_t2p_l7116_1dfa39886f_10, local_t2p_l7117_a0e4c9cb9a_11, local_t2p_l7118_636b69c97b_12, local_t2p_l7119_79fa7df389_13, local_t2p_l7120_64bbfde737_14, local_t2p_l7121_38af7748f8_15, local_t2p_l7122_31516f33cc_16, local_t2p_l7123_4a16e8de32_17, local_t2p_l7124_9f20be127c_18, local_t2p_l7125_759f156c21_19,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_21 = _Cell("ownerId")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l7126_2416c2cc89_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l7126_2416c2cc89_23.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7124_9f20be127c_18.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("id")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = local_t2p_l7124_9f20be127c_18.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("chunk")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        with _roots.heap.scope_context:
                            try:
                                value_38 = 0.0
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_42)
                        value_44 = not (value_43)
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l7127_cfdbdd42f9_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l7127_cfdbdd42f9_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = local_t2p_l7127_cfdbdd42f9_46
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                    if value_50:
                        value_52 = local_t2p_l7127_cfdbdd42f9_46
                        value_51 = value_52
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = local_t2p_l7123_4a16e8de32_17.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell("manifest")
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell("plugins")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                        _stmt_stack[-1].append(value_59)
                                        local_t2p_l7128_18e3346238_59 = value_59
                                        _roots.scopes[-1].append(local_t2p_l7128_18e3346238_59)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = local_t2p_l7128_18e3346238_59
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = "find"
                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                                        _stmt_stack[-1].append(value_66)
                                        local_t2p_l7129_7b562e78c6_66 = value_66
                                        _roots.scopes[-1].append(local_t2p_l7129_7b562e78c6_66)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l7128_18e3346238_59
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = local_t2p_l7129_7b562e78c6_66
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                                        _stmt_stack[-1].append(value_72)
                                        local_t2p_l7130_49ca8705f0_72 = value_72
                                        _roots.scopes[-1].append(local_t2p_l7130_49ca8705f0_72)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_74 = local_t2p_l7130_49ca8705f0_72
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l7128_18e3346238_59
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l7129_7b562e78c6_66
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_80 = _Cell("")
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell("row=>row.id===ownerId")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(False)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(True)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = local_t2p_l7106_fef015c9d7_0.get()
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = local_t2p_l7126_2416c2cc89_23.get()
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            def value_89(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_27329____de5a19c77a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_90 = capture0.get()
                                                    value_91 = _Cell(value_90)
                                                    value_92 = capture1.get()
                                                    value_93 = _Cell(value_92)
                                                    return value_89(value_91, value_93)
                                                return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_27329____de5a19c77a, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_27329____de5a19c77a), (state, capture0, capture1,))
                                            value_94 = _roots.keep(value_89(value_86, value_88))
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_80, value_81, value_82, value_83, value_84, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _roots.keep(_Vector([value_97], 1))
                                            local_t2p_l7131_5041ce7323_98 = _roots.bind(_Cell(value_98))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_100 = _roots.keep(local_t2p_l7131_5041ce7323_98)
                                        value_101 = value_100
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = value_103
                                local_t2p_l7132_a775118c67_104 = value_104
                                _roots.scopes[-1].append(local_t2p_l7132_a775118c67_104)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_106 = local_t2p_l7132_a775118c67_104
                            value_107 = value_106.tag
                            value_108 = value_107 == 0
                            value_109 = value_108
                            if not value_108:
                                value_110 = local_t2p_l7132_a775118c67_104
                                value_111 = value_110.tag
                                value_112 = value_111 == 1
                                value_109 = value_112
                            if value_109:
                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_114)
                                value_113 = value_114
                            else:
                                value_115 = local_t2p_l7132_a775118c67_104
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell("immediately")
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                _stmt_stack[-1].append(value_118)
                                value_113 = value_118
                            value_119 = _roots.keep(value_113)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = True
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_120, value_123)
                        value_125 = not (value_124)
                        value_126 = value_125
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_51 = value_127
                    value_128 = _roots.keep(value_51)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_129)
                if value_130:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_131 = _Cell("subject")
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(False)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_131, value_132)
                            _stmt_stack[-1].append(value_133)
                            local_t2p_l7133_8dfd97db4b_133 = value_133
                            _roots.scopes[-1].append(local_t2p_l7133_8dfd97db4b_133)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_135 = local_t2p_l7133_8dfd97db4b_133
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l7124_9f20be127c_18.get()
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell("chunk")
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            with _roots.heap.scope_context:
                                try:
                                    value_142 = 0.0
                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_142,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_144)
                                value_145 = value_144
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_141, value_146)
                            value_148 = value_147
                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                            if value_151:
                                value_153 = "\""
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l7126_2416c2cc89_23.get()
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = "\""
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_161, value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_155, value_166)
                                _stmt_stack[-1].append(value_167)
                                value_152 = value_167
                            else:
                                value_168 = "chunk "
                                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = local_t2p_l7124_9f20be127c_18.get()
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell("chunk")
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_172, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_170, value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = " of \""
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = local_t2p_l7126_2416c2cc89_23.get()
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = "\""
                                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_188, value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_182, value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_179, value_195)
                                _stmt_stack[-1].append(value_196)
                                value_152 = value_196
                            value_197 = _Cell(value_152)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_197)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_199 = _Cell("Error")
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(True)
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_199, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_203 = "client-modules: "
                                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l7133_8dfd97db4b_133
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = " cannot provide module ids: only the entry registration of a package whose boot graph row is immediately may"
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_211, value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_205, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _roots.keep(_Vector([value_218], 1))
                                    local_t2p_l7134_217926ea04_219 = _roots.bind(_Cell(value_219))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_221 = _roots.keep(local_t2p_l7134_217926ea04_219)
                                value_222 = value_221
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_202, value_223)
                            _stmt_stack[-1].append(value_224)
                            raise _Thrown("_exception_e18b50ad06c684", value_224, True)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_225 = local_t2p_l7125_759f156c21_19.get()
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_226)
                        _stmt_stack[-1].append(value_227)
                        local_t2p_l7135_58a40f94b0_227 = _roots.bind(_Cell(value_227))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l7135_58a40f94b0_227.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(0.0)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_230, value_231)
                        local_t2p_l7136_d2aa2beaf6_232 = value_232
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_234 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_236 = local_t2p_l7136_d2aa2beaf6_232
                                            value_237 = value_236 >= 0.0
                                            value_238 = value_237
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_238:
                                            break
                                        try:
                                            def value_239():
                                                nonlocal local_t2p_l7136_d2aa2beaf6_232
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_240 = local_t2p_l7135_58a40f94b0_227.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = _Cell(value_240)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = local_t2p_l7136_d2aa2beaf6_232
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_241, value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        local_t2p_l7137_e72ec5f4c4_244 = _roots.bind(_Cell(value_244))
                                                    with _roots.heap.statement_context:
                                                        value_246 = _Cell("provider")
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(False)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_246, value_247)
                                                        _stmt_stack[-1].append(value_248)
                                                        local_t2p_l7138_8732e0b34f_248 = value_248
                                                        _roots.scopes[-1].append(local_t2p_l7138_8732e0b34f_248)
                                                    with _roots.heap.statement_context:
                                                        value_250 = local_t2p_l7138_8732e0b34f_248
                                                        value_251 = _Cell(value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_252 = local_t2p_l7123_4a16e8de32_17.get()
                                                                        _stmt_stack[-1].append(value_252)
                                                                        value_253 = _Cell(value_252)
                                                                        _stmt_stack[-1].append(value_253)
                                                                        value_254 = _Cell("provided")
                                                                        _stmt_stack[-1].append(value_254)
                                                                        value_255 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_253, value_254)
                                                                        _stmt_stack[-1].append(value_255)
                                                                        local_t2p_l7139_9dede0aacb_255 = value_255
                                                                        _roots.scopes[-1].append(local_t2p_l7139_9dede0aacb_255)
                                                                    with _roots.heap.statement_context:
                                                                        value_257 = local_t2p_l7139_9dede0aacb_255
                                                                        value_258 = _Cell(value_257)
                                                                        _stmt_stack[-1].append(value_258)
                                                                        value_259 = "get"
                                                                        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                                                        _stmt_stack[-1].append(value_260)
                                                                        value_261 = _Cell(value_260)
                                                                        _stmt_stack[-1].append(value_261)
                                                                        value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_258, value_261)
                                                                        _stmt_stack[-1].append(value_262)
                                                                        local_t2p_l7140_3d31041614_262 = value_262
                                                                        _roots.scopes[-1].append(local_t2p_l7140_3d31041614_262)
                                                                    with _roots.heap.statement_context:
                                                                        value_264 = local_t2p_l7139_9dede0aacb_255
                                                                        value_265 = _Cell(value_264)
                                                                        _stmt_stack[-1].append(value_265)
                                                                        value_266 = local_t2p_l7140_3d31041614_262
                                                                        value_267 = _Cell(value_266)
                                                                        _stmt_stack[-1].append(value_267)
                                                                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_265, value_267)
                                                                        _stmt_stack[-1].append(value_268)
                                                                        local_t2p_l7141_c1e15c783c_268 = value_268
                                                                        _roots.scopes[-1].append(local_t2p_l7141_c1e15c783c_268)
                                                                    value_270 = local_t2p_l7141_c1e15c783c_268
                                                                    value_271 = _Cell(value_270)
                                                                    _stmt_stack[-1].append(value_271)
                                                                    value_272 = local_t2p_l7139_9dede0aacb_255
                                                                    value_273 = _Cell(value_272)
                                                                    _stmt_stack[-1].append(value_273)
                                                                    value_274 = local_t2p_l7140_3d31041614_262
                                                                    value_275 = _Cell(value_274)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_276 = local_t2p_l7137_e72ec5f4c4_244.get()
                                                                            value_277 = _Cell(value_276)
                                                                            value_278 = _Vector([value_277], 1)
                                                                            local_t2p_l7142_647f47d9ed_278 = _roots.bind(_Cell(value_278))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_280 = _roots.keep(local_t2p_l7142_647f47d9ed_278)
                                                                        value_281 = value_280
                                                                    value_282 = _Cell(value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    value_283 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_271, value_273, value_275, value_282)
                                                                    _stmt_stack[-1].append(value_283)
                                                                    value_284 = value_283
                                                                local_t2p_l7143_1adb6e9c1b_284 = value_284
                                                                _roots.scopes[-1].append(local_t2p_l7143_1adb6e9c1b_284)
                                                            value_286 = local_t2p_l7143_1adb6e9c1b_284
                                                            value_287 = value_286.tag
                                                            value_288 = value_287 == 0
                                                            value_289 = value_288
                                                            if not value_288:
                                                                value_290 = local_t2p_l7143_1adb6e9c1b_284
                                                                value_291 = value_290.tag
                                                                value_292 = value_291 == 1
                                                                value_289 = value_292
                                                            if value_289:
                                                                value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_294)
                                                                value_293 = value_294
                                                            else:
                                                                value_295 = local_t2p_l7143_1adb6e9c1b_284
                                                                value_296 = _Cell(value_295)
                                                                _stmt_stack[-1].append(value_296)
                                                                value_297 = _Cell("manifest")
                                                                _stmt_stack[-1].append(value_297)
                                                                value_298 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_296, value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = _Cell(value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                value_300 = _Cell("id")
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_299, value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                value_293 = value_301
                                                            value_302 = _roots.keep(value_293)
                                                        value_303 = _Cell(value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_251, value_303)
                                                    with _roots.heap.statement_context:
                                                        value_305 = local_t2p_l7138_8732e0b34f_248
                                                        value_306 = _Cell(value_305)
                                                        _stmt_stack[-1].append(value_306)
                                                        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = _Cell(value_307)
                                                        _stmt_stack[-1].append(value_308)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_309 = 0.0
                                                                value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_309,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_311)
                                                            value_312 = value_311
                                                        value_313 = _Cell(value_312)
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_308, value_313)
                                                        value_315 = not (value_314)
                                                        value_316 = value_315
                                                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_318)
                                                        if value_319:
                                                            with _roots.heap.statement_context:
                                                                value_320 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell(True)
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_320, value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                value_323 = _Cell(value_322)
                                                                _stmt_stack[-1].append(value_323)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_324 = "client-modules: \""
                                                                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = _Cell(value_325)
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = local_t2p_l7126_2416c2cc89_23.get()
                                                                        _stmt_stack[-1].append(value_327)
                                                                        value_328 = _Cell(value_327)
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = _Cell(value_329)
                                                                        _stmt_stack[-1].append(value_330)
                                                                        value_331 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_330)
                                                                        _stmt_stack[-1].append(value_331)
                                                                        value_332 = _Cell(value_331)
                                                                        _stmt_stack[-1].append(value_332)
                                                                        value_333 = "\" cannot provide \""
                                                                        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                                                                        _stmt_stack[-1].append(value_334)
                                                                        value_335 = _Cell(value_334)
                                                                        _stmt_stack[-1].append(value_335)
                                                                        value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_332, value_335)
                                                                        _stmt_stack[-1].append(value_336)
                                                                        value_337 = _Cell(value_336)
                                                                        _stmt_stack[-1].append(value_337)
                                                                        value_338 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_326, value_337)
                                                                        _stmt_stack[-1].append(value_338)
                                                                        value_339 = _Cell(value_338)
                                                                        _stmt_stack[-1].append(value_339)
                                                                        value_340 = local_t2p_l7137_e72ec5f4c4_244.get()
                                                                        _stmt_stack[-1].append(value_340)
                                                                        value_341 = _Cell(value_340)
                                                                        _stmt_stack[-1].append(value_341)
                                                                        value_342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_341)
                                                                        _stmt_stack[-1].append(value_342)
                                                                        value_343 = _Cell(value_342)
                                                                        _stmt_stack[-1].append(value_343)
                                                                        value_344 = "\": \""
                                                                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                                                                        _stmt_stack[-1].append(value_345)
                                                                        value_346 = _Cell(value_345)
                                                                        _stmt_stack[-1].append(value_346)
                                                                        value_347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_343, value_346)
                                                                        _stmt_stack[-1].append(value_347)
                                                                        value_348 = _Cell(value_347)
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = local_t2p_l7138_8732e0b34f_248
                                                                        value_350 = _Cell(value_349)
                                                                        _stmt_stack[-1].append(value_350)
                                                                        value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                                                                        _stmt_stack[-1].append(value_351)
                                                                        value_352 = _Cell(value_351)
                                                                        _stmt_stack[-1].append(value_352)
                                                                        value_353 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_352)
                                                                        _stmt_stack[-1].append(value_353)
                                                                        value_354 = _Cell(value_353)
                                                                        _stmt_stack[-1].append(value_354)
                                                                        value_355 = "\" already provides it"
                                                                        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                                                                        _stmt_stack[-1].append(value_356)
                                                                        value_357 = _Cell(value_356)
                                                                        _stmt_stack[-1].append(value_357)
                                                                        value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_354, value_357)
                                                                        _stmt_stack[-1].append(value_358)
                                                                        value_359 = _Cell(value_358)
                                                                        _stmt_stack[-1].append(value_359)
                                                                        value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_348, value_359)
                                                                        _stmt_stack[-1].append(value_360)
                                                                        value_361 = _Cell(value_360)
                                                                        _stmt_stack[-1].append(value_361)
                                                                        value_362 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_339, value_361)
                                                                        _stmt_stack[-1].append(value_362)
                                                                        value_363 = _Cell(value_362)
                                                                        _stmt_stack[-1].append(value_363)
                                                                        value_364 = _roots.keep(_Vector([value_363], 1))
                                                                        local_t2p_l7144_4647cb632a_364 = _roots.bind(_Cell(value_364))
                                                                    value_366 = _roots.keep(local_t2p_l7144_4647cb632a_364)
                                                                    value_367 = value_366
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_323, value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_369, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_370 = local_t2p_l7123_4a16e8de32_17.get()
                                                                        _stmt_stack[-1].append(value_370)
                                                                        value_371 = _Cell(value_370)
                                                                        _stmt_stack[-1].append(value_371)
                                                                        value_372 = _Cell("loadCache")
                                                                        _stmt_stack[-1].append(value_372)
                                                                        value_373 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_371, value_372)
                                                                        _stmt_stack[-1].append(value_373)
                                                                        local_t2p_l7145_262534f77e_373 = value_373
                                                                        _roots.scopes[-1].append(local_t2p_l7145_262534f77e_373)
                                                                    with _roots.heap.statement_context:
                                                                        value_375 = local_t2p_l7145_262534f77e_373
                                                                        value_376 = _Cell(value_375)
                                                                        _stmt_stack[-1].append(value_376)
                                                                        value_377 = "has"
                                                                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                                                                        _stmt_stack[-1].append(value_378)
                                                                        value_379 = _Cell(value_378)
                                                                        _stmt_stack[-1].append(value_379)
                                                                        value_380 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_376, value_379)
                                                                        _stmt_stack[-1].append(value_380)
                                                                        local_t2p_l7146_9b14933544_380 = value_380
                                                                        _roots.scopes[-1].append(local_t2p_l7146_9b14933544_380)
                                                                    with _roots.heap.statement_context:
                                                                        value_382 = local_t2p_l7145_262534f77e_373
                                                                        value_383 = _Cell(value_382)
                                                                        _stmt_stack[-1].append(value_383)
                                                                        value_384 = local_t2p_l7146_9b14933544_380
                                                                        value_385 = _Cell(value_384)
                                                                        _stmt_stack[-1].append(value_385)
                                                                        value_386 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_383, value_385)
                                                                        _stmt_stack[-1].append(value_386)
                                                                        local_t2p_l7147_0f963edd59_386 = value_386
                                                                        _roots.scopes[-1].append(local_t2p_l7147_0f963edd59_386)
                                                                    value_388 = local_t2p_l7147_0f963edd59_386
                                                                    value_389 = _Cell(value_388)
                                                                    _stmt_stack[-1].append(value_389)
                                                                    value_390 = local_t2p_l7145_262534f77e_373
                                                                    value_391 = _Cell(value_390)
                                                                    _stmt_stack[-1].append(value_391)
                                                                    value_392 = local_t2p_l7146_9b14933544_380
                                                                    value_393 = _Cell(value_392)
                                                                    _stmt_stack[-1].append(value_393)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_394 = local_t2p_l7137_e72ec5f4c4_244.get()
                                                                            value_395 = _Cell(value_394)
                                                                            value_396 = _Vector([value_395], 1)
                                                                            local_t2p_l7148_52c2d6a4a7_396 = _roots.bind(_Cell(value_396))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_398 = _roots.keep(local_t2p_l7148_52c2d6a4a7_396)
                                                                        value_399 = value_398
                                                                    value_400 = _Cell(value_399)
                                                                    _stmt_stack[-1].append(value_400)
                                                                    value_401 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_389, value_391, value_393, value_400)
                                                                    _stmt_stack[-1].append(value_401)
                                                                    value_402 = value_401
                                                                local_t2p_l7149_b1a7c1430e_402 = _roots.bind(_Cell(value_402))
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_404 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_404:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_405 = local_t2p_l7149_b1a7c1430e_402.get()
                                                                            _stmt_stack[-1].append(value_405)
                                                                            value_406 = _Cell(value_405)
                                                                            _stmt_stack[-1].append(value_406)
                                                                            value_407 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_406)
                                                                            value_408 = not (value_407)
                                                                            if value_408:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_409 = local_t2p_l7123_4a16e8de32_17.get()
                                                                                            _stmt_stack[-1].append(value_409)
                                                                                            value_410 = _Cell(value_409)
                                                                                            _stmt_stack[-1].append(value_410)
                                                                                            value_411 = _Cell("factories")
                                                                                            _stmt_stack[-1].append(value_411)
                                                                                            value_412 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_410, value_411)
                                                                                            _stmt_stack[-1].append(value_412)
                                                                                            local_t2p_l7150_1b3cd048f8_412 = value_412
                                                                                            _roots.scopes[-1].append(local_t2p_l7150_1b3cd048f8_412)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_414 = local_t2p_l7150_1b3cd048f8_412
                                                                                            value_415 = _Cell(value_414)
                                                                                            _stmt_stack[-1].append(value_415)
                                                                                            value_416 = "has"
                                                                                            value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_416,))
                                                                                            _stmt_stack[-1].append(value_417)
                                                                                            value_418 = _Cell(value_417)
                                                                                            _stmt_stack[-1].append(value_418)
                                                                                            value_419 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_415, value_418)
                                                                                            _stmt_stack[-1].append(value_419)
                                                                                            local_t2p_l7151_150b11d732_419 = value_419
                                                                                            _roots.scopes[-1].append(local_t2p_l7151_150b11d732_419)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_421 = local_t2p_l7150_1b3cd048f8_412
                                                                                            value_422 = _Cell(value_421)
                                                                                            _stmt_stack[-1].append(value_422)
                                                                                            value_423 = local_t2p_l7151_150b11d732_419
                                                                                            value_424 = _Cell(value_423)
                                                                                            _stmt_stack[-1].append(value_424)
                                                                                            value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_422, value_424)
                                                                                            _stmt_stack[-1].append(value_425)
                                                                                            local_t2p_l7152_3445aa0bfa_425 = value_425
                                                                                            _roots.scopes[-1].append(local_t2p_l7152_3445aa0bfa_425)
                                                                                        value_427 = local_t2p_l7152_3445aa0bfa_425
                                                                                        value_428 = _Cell(value_427)
                                                                                        _stmt_stack[-1].append(value_428)
                                                                                        value_429 = local_t2p_l7150_1b3cd048f8_412
                                                                                        value_430 = _Cell(value_429)
                                                                                        _stmt_stack[-1].append(value_430)
                                                                                        value_431 = local_t2p_l7151_150b11d732_419
                                                                                        value_432 = _Cell(value_431)
                                                                                        _stmt_stack[-1].append(value_432)
                                                                                        def value_433():
                                                                                            nonlocal local_t2p_l7136_d2aa2beaf6_232
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_434 = local_t2p_l7137_e72ec5f4c4_244.get()
                                                                                                    value_435 = _Cell(value_434)
                                                                                                    value_436 = _Vector([value_435], 1)
                                                                                                    local_t2p_l7153_74c4e8ba4f_436 = _roots.bind(_Cell(value_436))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_438 = _roots.keep(local_t2p_l7153_74c4e8ba4f_436)
                                                                                                value_439 = value_438
                                                                                            return value_439
                                                                                        value_440 = _roots.keep(value_433())
                                                                                        value_441 = _Cell(value_440)
                                                                                        _stmt_stack[-1].append(value_441)
                                                                                        value_442 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_428, value_430, value_432, value_441)
                                                                                        _stmt_stack[-1].append(value_442)
                                                                                        value_443 = value_442
                                                                                    local_t2p_l7149_b1a7c1430e_402.value = value_443
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_444 = local_t2p_l7149_b1a7c1430e_402.get()
                                                                            _stmt_stack[-1].append(value_444)
                                                                            value_445 = _Cell(value_444)
                                                                            _stmt_stack[-1].append(value_445)
                                                                            value_446 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_445)
                                                                            value_447 = not (value_446)
                                                                            if value_447:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_448 = local_t2p_l7123_4a16e8de32_17.get()
                                                                                            _stmt_stack[-1].append(value_448)
                                                                                            value_449 = _Cell(value_448)
                                                                                            _stmt_stack[-1].append(value_449)
                                                                                            value_450 = _Cell("graphRows")
                                                                                            _stmt_stack[-1].append(value_450)
                                                                                            value_451 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_449, value_450)
                                                                                            _stmt_stack[-1].append(value_451)
                                                                                            local_t2p_l7154_1ded42d1b1_451 = value_451
                                                                                            _roots.scopes[-1].append(local_t2p_l7154_1ded42d1b1_451)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_453 = local_t2p_l7154_1ded42d1b1_451
                                                                                            value_454 = _Cell(value_453)
                                                                                            _stmt_stack[-1].append(value_454)
                                                                                            value_455 = "has"
                                                                                            value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
                                                                                            _stmt_stack[-1].append(value_456)
                                                                                            value_457 = _Cell(value_456)
                                                                                            _stmt_stack[-1].append(value_457)
                                                                                            value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_454, value_457)
                                                                                            _stmt_stack[-1].append(value_458)
                                                                                            local_t2p_l7155_01e396395e_458 = value_458
                                                                                            _roots.scopes[-1].append(local_t2p_l7155_01e396395e_458)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_460 = local_t2p_l7154_1ded42d1b1_451
                                                                                            value_461 = _Cell(value_460)
                                                                                            _stmt_stack[-1].append(value_461)
                                                                                            value_462 = local_t2p_l7155_01e396395e_458
                                                                                            value_463 = _Cell(value_462)
                                                                                            _stmt_stack[-1].append(value_463)
                                                                                            value_464 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_461, value_463)
                                                                                            _stmt_stack[-1].append(value_464)
                                                                                            local_t2p_l7156_8dd8acf1ec_464 = value_464
                                                                                            _roots.scopes[-1].append(local_t2p_l7156_8dd8acf1ec_464)
                                                                                        value_466 = local_t2p_l7156_8dd8acf1ec_464
                                                                                        value_467 = _Cell(value_466)
                                                                                        _stmt_stack[-1].append(value_467)
                                                                                        value_468 = local_t2p_l7154_1ded42d1b1_451
                                                                                        value_469 = _Cell(value_468)
                                                                                        _stmt_stack[-1].append(value_469)
                                                                                        value_470 = local_t2p_l7155_01e396395e_458
                                                                                        value_471 = _Cell(value_470)
                                                                                        _stmt_stack[-1].append(value_471)
                                                                                        def value_472():
                                                                                            nonlocal local_t2p_l7136_d2aa2beaf6_232
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_473 = local_t2p_l7137_e72ec5f4c4_244.get()
                                                                                                    value_474 = _Cell(value_473)
                                                                                                    value_475 = _Vector([value_474], 1)
                                                                                                    local_t2p_l7157_6ce1a2790f_475 = _roots.bind(_Cell(value_475))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_477 = _roots.keep(local_t2p_l7157_6ce1a2790f_475)
                                                                                                value_478 = value_477
                                                                                            return value_478
                                                                                        value_479 = _roots.keep(value_472())
                                                                                        value_480 = _Cell(value_479)
                                                                                        _stmt_stack[-1].append(value_480)
                                                                                        value_481 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_467, value_469, value_471, value_480)
                                                                                        _stmt_stack[-1].append(value_481)
                                                                                        value_482 = value_481
                                                                                    local_t2p_l7149_b1a7c1430e_402.value = value_482
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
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
                                                            value_483 = local_t2p_l7149_b1a7c1430e_402.get()
                                                            _stmt_stack[-1].append(value_483)
                                                            value_484 = value_483
                                                        value_485 = _Cell(value_484)
                                                        _stmt_stack[-1].append(value_485)
                                                        value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_485)
                                                        if value_486:
                                                            with _roots.heap.statement_context:
                                                                value_487 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = _Cell(True)
                                                                _stmt_stack[-1].append(value_488)
                                                                value_489 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_487, value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = _Cell(value_489)
                                                                _stmt_stack[-1].append(value_490)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_491 = "client-modules: \""
                                                                        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
                                                                        _stmt_stack[-1].append(value_492)
                                                                        value_493 = _Cell(value_492)
                                                                        _stmt_stack[-1].append(value_493)
                                                                        value_494 = local_t2p_l7126_2416c2cc89_23.get()
                                                                        _stmt_stack[-1].append(value_494)
                                                                        value_495 = _Cell(value_494)
                                                                        _stmt_stack[-1].append(value_495)
                                                                        value_496 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_495)
                                                                        _stmt_stack[-1].append(value_496)
                                                                        value_497 = _Cell(value_496)
                                                                        _stmt_stack[-1].append(value_497)
                                                                        value_498 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_497)
                                                                        _stmt_stack[-1].append(value_498)
                                                                        value_499 = _Cell(value_498)
                                                                        _stmt_stack[-1].append(value_499)
                                                                        value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_493, value_499)
                                                                        _stmt_stack[-1].append(value_500)
                                                                        value_501 = _Cell(value_500)
                                                                        _stmt_stack[-1].append(value_501)
                                                                        value_502 = "\" cannot provide \""
                                                                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
                                                                        _stmt_stack[-1].append(value_503)
                                                                        value_504 = _Cell(value_503)
                                                                        _stmt_stack[-1].append(value_504)
                                                                        value_505 = local_t2p_l7137_e72ec5f4c4_244.get()
                                                                        _stmt_stack[-1].append(value_505)
                                                                        value_506 = _Cell(value_505)
                                                                        _stmt_stack[-1].append(value_506)
                                                                        value_507 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_506)
                                                                        _stmt_stack[-1].append(value_507)
                                                                        value_508 = _Cell(value_507)
                                                                        _stmt_stack[-1].append(value_508)
                                                                        value_509 = "\": that id already names a registered module or a boot graph row"
                                                                        value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_509,))
                                                                        _stmt_stack[-1].append(value_510)
                                                                        value_511 = _Cell(value_510)
                                                                        _stmt_stack[-1].append(value_511)
                                                                        value_512 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_508, value_511)
                                                                        _stmt_stack[-1].append(value_512)
                                                                        value_513 = _Cell(value_512)
                                                                        _stmt_stack[-1].append(value_513)
                                                                        value_514 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_504, value_513)
                                                                        _stmt_stack[-1].append(value_514)
                                                                        value_515 = _Cell(value_514)
                                                                        _stmt_stack[-1].append(value_515)
                                                                        value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_501, value_515)
                                                                        _stmt_stack[-1].append(value_516)
                                                                        value_517 = _Cell(value_516)
                                                                        _stmt_stack[-1].append(value_517)
                                                                        value_518 = _roots.keep(_Vector([value_517], 1))
                                                                        local_t2p_l7158_71e094e511_518 = _roots.bind(_Cell(value_518))
                                                                    value_520 = _roots.keep(local_t2p_l7158_71e094e511_518)
                                                                    value_521 = value_520
                                                                value_522 = _Cell(value_521)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_490, value_522)
                                                                _stmt_stack[-1].append(value_523)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_523, True)
                                                        else:
                                                            pass
                                            value_239()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_524():
                                                nonlocal local_t2p_l7136_d2aa2beaf6_232
                                                _stmt_stack.append([])
                                                try:
                                                    value_525 = local_t2p_l7135_58a40f94b0_227.get()
                                                    _stmt_stack[-1].append(value_525)
                                                    value_526 = _Cell(value_525)
                                                    _stmt_stack[-1].append(value_526)
                                                    value_527 = local_t2p_l7136_d2aa2beaf6_232
                                                    value_528 = value_527 + 1.0
                                                    value_529 = _Cell(value_528)
                                                    _stmt_stack[-1].append(value_529)
                                                    value_530 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_526, value_529)
                                                    local_t2p_l7136_d2aa2beaf6_232 = value_530
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_524()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_235:
                                if value_235.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l7159_843748307f_530 = _roots.bind(_Cell(value_235.value))
                                        with _roots.heap.statement_context:
                                            value_532 = None
                                            try:
                                                try:
                                                    def value_534():
                                                        nonlocal local_t2p_l7136_d2aa2beaf6_232
                                                        with _roots.heap.statement_context:
                                                            value_535 = local_t2p_l7135_58a40f94b0_227.get()
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = _Cell(value_535)
                                                            _stmt_stack[-1].append(value_536)
                                                            value_537 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_536)
                                                    value_534()
                                                except _Thrown as value_533:
                                                    if value_533.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l7160_4254081a2a_537 = _roots.bind(_Cell(value_533.value))
                                                    else:
                                                        raise
                                            except BaseException as value_533:
                                                value_532 = value_533
                                            if not isinstance(value_532, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_532):
                                                        pass
                                                except BaseException as value_533:
                                                    value_532 = value_533
                                            if value_532 is not None:
                                                raise value_532
                                        _stmt_stack.append([])
                                        try:
                                            value_539 = local_t2p_l7159_843748307f_530.get()
                                            _stmt_stack[-1].append(value_539)
                                            raise _Thrown("_exception_e18b50ad06c684", value_539, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_235:
                            value_234 = value_235
                        if not isinstance(value_234, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_234):
                                    _stmt_stack.append([])
                                    try:
                                        value_540 = local_t2p_l7135_58a40f94b0_227.get()
                                        _stmt_stack[-1].append(value_540)
                                        value_541 = _Cell(value_540)
                                        _stmt_stack[-1].append(value_541)
                                        value_542 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_541)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_235:
                                value_234 = value_235
                        if value_234 is not None:
                            raise value_234
            _stmt_stack.append([])
            try:
                value_543 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_543)
                raise _Return(value_543)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_e0885c3fb8 = False
def fn_boot_1_script_src_mjs_t2p_async_28482_28_e0885c3fb8(state, local_t2p_l7337_6ba8584dee_0, local_t2p_l7338_386ec58693_1, local_t2p_l7339_be8c5a9905_2, local_t2p_l7340_3bc6b82cb2_3, local_t2p_l7341_c89516fb78_4, local_t2p_l7342_26c75cb0ec_5, local_t2p_l7343_227009da12_6, local_t2p_l7344_a53074faa6_7, local_t2p_l7345_202141966a_8, local_t2p_l7346_86c3b3aec3_9, local_t2p_l7347_7bb4902e48_10, local_t2p_l7348_6759dc18f0_11, local_t2p_l7349_3a7c2b1e07_12, local_t2p_l7350_450cd1398f_13, local_t2p_l7351_f1dc5ec59a_14, local_t2p_l7352_1ea92d1b6e_15, local_t2p_l7353_28030c9d8f_16, local_t2p_l7354_78ef34dc36_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28482_28_e0885c3fb8"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_e0885c3fb8, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_e0885c3fb8:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_e0885c3fb8 = True
    with state._heap.frame(state, (local_t2p_l7337_6ba8584dee_0, local_t2p_l7338_386ec58693_1, local_t2p_l7339_be8c5a9905_2, local_t2p_l7340_3bc6b82cb2_3, local_t2p_l7341_c89516fb78_4, local_t2p_l7342_26c75cb0ec_5, local_t2p_l7343_227009da12_6, local_t2p_l7344_a53074faa6_7, local_t2p_l7345_202141966a_8, local_t2p_l7346_86c3b3aec3_9, local_t2p_l7347_7bb4902e48_10, local_t2p_l7348_6759dc18f0_11, local_t2p_l7349_3a7c2b1e07_12, local_t2p_l7350_450cd1398f_13, local_t2p_l7351_f1dc5ec59a_14, local_t2p_l7352_1ea92d1b6e_15, local_t2p_l7353_28030c9d8f_16, local_t2p_l7354_78ef34dc36_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7354_78ef34dc36_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7354_78ef34dc36_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7337_6ba8584dee_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7338_386ec58693_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7339_be8c5a9905_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7340_3bc6b82cb2_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7341_c89516fb78_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7342_26c75cb0ec_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7343_227009da12_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7344_a53074faa6_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7345_202141966a_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7346_86c3b3aec3_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7347_7bb4902e48_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7348_6759dc18f0_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7349_3a7c2b1e07_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7350_450cd1398f_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7351_f1dc5ec59a_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7352_1ea92d1b6e_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7353_28030c9d8f_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28482_28_cda6700fdb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28482_28_cda6700fdb, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28482_28_cda6700fdb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83 = False
def fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83(state, local_t2p_l7463_ac96170ecb_0, local_t2p_l7464_72aa16aa80_1, local_t2p_l7465_6255869751_2, local_t2p_l7466_a5ffe1ba1f_3, local_t2p_l7467_1546ada094_4, local_t2p_l7468_75972f86a6_5, local_t2p_l7469_e7314b75ab_6, local_t2p_l7470_ed0b1d2409_7, local_t2p_l7471_824f4533f9_8, local_t2p_l7472_8f9b81dd03_9, local_t2p_l7473_471c6e580f_10, local_t2p_l7474_111806bafb_11, local_t2p_l7475_cd7045d455_12, local_t2p_l7476_9d07146617_13, local_t2p_l7477_3bc80ce26a_14, local_t2p_l7478_180ef6ff50_15, local_t2p_l7479_6564d24fbe_16, local_t2p_l7480_e4d1d38e92_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_f65c36cb83 = True
    with state._heap.frame(state, (local_t2p_l7463_ac96170ecb_0, local_t2p_l7464_72aa16aa80_1, local_t2p_l7465_6255869751_2, local_t2p_l7466_a5ffe1ba1f_3, local_t2p_l7467_1546ada094_4, local_t2p_l7468_75972f86a6_5, local_t2p_l7469_e7314b75ab_6, local_t2p_l7470_ed0b1d2409_7, local_t2p_l7471_824f4533f9_8, local_t2p_l7472_8f9b81dd03_9, local_t2p_l7473_471c6e580f_10, local_t2p_l7474_111806bafb_11, local_t2p_l7475_cd7045d455_12, local_t2p_l7476_9d07146617_13, local_t2p_l7477_3bc80ce26a_14, local_t2p_l7478_180ef6ff50_15, local_t2p_l7479_6564d24fbe_16, local_t2p_l7480_e4d1d38e92_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7480_e4d1d38e92_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("generation_28606")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7480_e4d1d38e92_17.get()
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
                value_27 = local_t2p_l7480_e4d1d38e92_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7463_ac96170ecb_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7464_72aa16aa80_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7465_6255869751_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7466_a5ffe1ba1f_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7467_1546ada094_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7468_75972f86a6_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7469_e7314b75ab_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7470_ed0b1d2409_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7471_824f4533f9_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7472_8f9b81dd03_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7473_471c6e580f_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7474_111806bafb_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7475_cd7045d455_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7476_9d07146617_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7477_3bc80ce26a_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7478_180ef6ff50_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7479_6564d24fbe_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_7e3c862837 = False
def fn_boot_1_script_src_mjs_t2p_async_28482_28_7e3c862837(state, local_t2p_l7617_ff64fe8ec5_0, local_t2p_l7618_8c1d7139c7_1, local_t2p_l7619_dcf1aa620a_2, local_t2p_l7620_30387fcadc_3, local_t2p_l7621_15c0a8f770_4, local_t2p_l7622_93345c5db6_5, local_t2p_l7623_5cea46b4db_6, local_t2p_l7624_188405bfa2_7, local_t2p_l7625_3e7bdcfa9f_8, local_t2p_l7626_b28a2a82d6_9, local_t2p_l7627_01f967a6b5_10, local_t2p_l7628_1c9d53eba8_11, local_t2p_l7629_92b21bee1b_12, local_t2p_l7630_83c2f5d35a_13, local_t2p_l7631_db6b142b6e_14, local_t2p_l7632_4e62133237_15, local_t2p_l7633_4913572f6f_16, local_t2p_l7634_49af10e8e6_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28482_28_7e3c862837"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_7e3c862837, unit_72981a21d3ff, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_7e3c862837:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_7e3c862837 = True
    with state._heap.frame(state, (local_t2p_l7617_ff64fe8ec5_0, local_t2p_l7618_8c1d7139c7_1, local_t2p_l7619_dcf1aa620a_2, local_t2p_l7620_30387fcadc_3, local_t2p_l7621_15c0a8f770_4, local_t2p_l7622_93345c5db6_5, local_t2p_l7623_5cea46b4db_6, local_t2p_l7624_188405bfa2_7, local_t2p_l7625_3e7bdcfa9f_8, local_t2p_l7626_b28a2a82d6_9, local_t2p_l7627_01f967a6b5_10, local_t2p_l7628_1c9d53eba8_11, local_t2p_l7629_92b21bee1b_12, local_t2p_l7630_83c2f5d35a_13, local_t2p_l7631_db6b142b6e_14, local_t2p_l7632_4e62133237_15, local_t2p_l7633_4913572f6f_16, local_t2p_l7634_49af10e8e6_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7634_49af10e8e6_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l7634_49af10e8e6_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l7635_71f616bdaa_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l7635_71f616bdaa_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l7635_71f616bdaa_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "arriveScript"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l7636_28338a1012_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l7636_28338a1012_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l7635_71f616bdaa_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l7636_28338a1012_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l7637_f7ce9b2c3c_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l7637_f7ce9b2c3c_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l7637_f7ce9b2c3c_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l7635_71f616bdaa_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l7636_28338a1012_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l7634_49af10e8e6_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("row_28489")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l7638_06b614c371_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l7638_06b614c371_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l7634_49af10e8e6_17.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l7617_ff64fe8ec5_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l7618_8c1d7139c7_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l7619_dcf1aa620a_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l7620_30387fcadc_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l7621_15c0a8f770_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l7622_93345c5db6_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l7623_5cea46b4db_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l7624_188405bfa2_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l7625_3e7bdcfa9f_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l7626_b28a2a82d6_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l7627_01f967a6b5_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l7628_1c9d53eba8_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l7629_92b21bee1b_12.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l7630_83c2f5d35a_13.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l7631_db6b142b6e_14.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l7632_4e62133237_15.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l7633_4913572f6f_16.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_28482_28_dba4cb989e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture1.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture2.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture3.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture4.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture5.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture6.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture7.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture8.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture9.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture10.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture11.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture12.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture13.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture14.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture15.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture16.get()
                        value_128 = _Cell(value_127)
                        return value_94(value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_28482_28_dba4cb989e, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_28482_28_dba4cb989e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_129 = _roots.keep(value_94(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93))
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_130)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_ba0efe247c = False
def fn_boot_1_script_src_mjs_t2p_async_28824_30_ba0efe247c(state, local_t2p_l7732_186dda14ec_0, local_t2p_l7733_ea7942a133_1, local_t2p_l7734_5feff3cfc7_2, local_t2p_l7735_805441fb0f_3, local_t2p_l7736_f8543ccd3b_4, local_t2p_l7737_a6d180136e_5, local_t2p_l7738_0d8bed4ccd_6, local_t2p_l7739_cdf8c1b8bf_7, local_t2p_l7740_55d08ec6a1_8, local_t2p_l7741_a932d2d956_9, local_t2p_l7742_d2b30c471c_10, local_t2p_l7743_013cab30e2_11, local_t2p_l7744_3f58768e93_12, local_t2p_l7745_84b3eaea98_13, local_t2p_l7746_f547b8bc4a_14, local_t2p_l7747_7f45993f3c_15, local_t2p_l7748_2843912035_16, local_t2p_l7749_b92c754a73_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_30_ba0efe247c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_ba0efe247c, unit_35b2ee1751ba, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_ba0efe247c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_ba0efe247c = True
    with state._heap.frame(state, (local_t2p_l7732_186dda14ec_0, local_t2p_l7733_ea7942a133_1, local_t2p_l7734_5feff3cfc7_2, local_t2p_l7735_805441fb0f_3, local_t2p_l7736_f8543ccd3b_4, local_t2p_l7737_a6d180136e_5, local_t2p_l7738_0d8bed4ccd_6, local_t2p_l7739_cdf8c1b8bf_7, local_t2p_l7740_55d08ec6a1_8, local_t2p_l7741_a932d2d956_9, local_t2p_l7742_d2b30c471c_10, local_t2p_l7743_013cab30e2_11, local_t2p_l7744_3f58768e93_12, local_t2p_l7745_84b3eaea98_13, local_t2p_l7746_f547b8bc4a_14, local_t2p_l7747_7f45993f3c_15, local_t2p_l7748_2843912035_16, local_t2p_l7749_b92c754a73_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l7749_b92c754a73_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("reloadTargets")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l7750_515f583112_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l7750_515f583112_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l7750_515f583112_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "delete"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l7751_e6b5b06c58_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l7751_e6b5b06c58_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l7750_515f583112_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l7751_e6b5b06c58_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l7752_c062c664ab_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l7752_c062c664ab_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l7752_c062c664ab_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l7750_515f583112_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l7751_e6b5b06c58_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l7749_b92c754a73_17.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("id_28848")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l7753_22956f7e86_50 = _roots.bind(_Cell(value_50))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l7753_22956f7e86_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l7749_b92c754a73_17.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7732_186dda14ec_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7733_ea7942a133_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7734_5feff3cfc7_2.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l7735_805441fb0f_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l7736_f8543ccd3b_4.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l7737_a6d180136e_5.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l7738_0d8bed4ccd_6.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l7739_cdf8c1b8bf_7.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l7740_55d08ec6a1_8.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l7741_a932d2d956_9.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l7742_d2b30c471c_10.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l7743_013cab30e2_11.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l7744_3f58768e93_12.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l7745_84b3eaea98_13.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l7746_f547b8bc4a_14.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l7747_7f45993f3c_15.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l7748_2843912035_16.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                def value_93(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_28_fa2b5f32ce(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_94 = capture0.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture1.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture2.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture3.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture4.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture5.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture6.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture7.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture8.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture9.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture10.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture11.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture12.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture13.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture14.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture15.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture16.get()
                        value_127 = _Cell(value_126)
                        return value_93(value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_28_fa2b5f32ce, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_28_fa2b5f32ce), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_128 = _roots.keep(value_93(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92))
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_58, value_129)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_32703340d9 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_32703340d9(state, local_t2p_l8349_5ed7097a55_0, local_t2p_l8350_a0bfd075c0_1, local_t2p_l8351_5a5bd8be31_2, local_t2p_l8352_a651aca646_3, local_t2p_l8353_2a7f1d2a30_4, local_t2p_l8354_08cf25d922_5, local_t2p_l8355_fd8e825ef7_6, local_t2p_l8356_a3909a00e3_7, local_t2p_l8357_4974fa05fb_8, local_t2p_l8358_05cc65efe3_9, local_t2p_l8359_739e637201_10, local_t2p_l8360_2384f4814a_11, local_t2p_l8361_de8bf9000c_12, local_t2p_l8362_7cbc20e91d_13, local_t2p_l8363_fdd532bd87_14, local_t2p_l8364_7b32179f50_15, local_t2p_l8365_ce9c0fddf1_16, local_t2p_l8366_0ce941b295_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_32703340d9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_32703340d9, unit_75a536f41d06, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_32703340d9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_32703340d9 = True
    with state._heap.frame(state, (local_t2p_l8349_5ed7097a55_0, local_t2p_l8350_a0bfd075c0_1, local_t2p_l8351_5a5bd8be31_2, local_t2p_l8352_a651aca646_3, local_t2p_l8353_2a7f1d2a30_4, local_t2p_l8354_08cf25d922_5, local_t2p_l8355_fd8e825ef7_6, local_t2p_l8356_a3909a00e3_7, local_t2p_l8357_4974fa05fb_8, local_t2p_l8358_05cc65efe3_9, local_t2p_l8359_739e637201_10, local_t2p_l8360_2384f4814a_11, local_t2p_l8361_de8bf9000c_12, local_t2p_l8362_7cbc20e91d_13, local_t2p_l8363_fdd532bd87_14, local_t2p_l8364_7b32179f50_15, local_t2p_l8365_ce9c0fddf1_16, local_t2p_l8366_0ce941b295_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8366_0ce941b295_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8366_0ce941b295_17.get()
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
                        local_t2p_l8367_68281571a0_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l8367_68281571a0_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l8367_68281571a0_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l8368_b2f078def2_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l8368_b2f078def2_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l8367_68281571a0_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l8368_b2f078def2_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l8369_04ec14fcd2_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l8369_04ec14fcd2_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l8369_04ec14fcd2_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l8367_68281571a0_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l8368_b2f078def2_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l8366_0ce941b295_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("preferred_29109")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l8370_3fc7f25d05_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l8370_3fc7f25d05_52)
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
                value_61 = local_t2p_l8366_0ce941b295_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8349_5ed7097a55_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8350_a0bfd075c0_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l8351_5a5bd8be31_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l8352_a651aca646_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l8353_2a7f1d2a30_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l8354_08cf25d922_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l8355_fd8e825ef7_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l8356_a3909a00e3_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l8357_4974fa05fb_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l8358_05cc65efe3_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l8359_739e637201_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l8360_2384f4814a_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l8361_de8bf9000c_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l8362_7cbc20e91d_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l8363_fdd532bd87_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l8364_7b32179f50_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l8365_ce9c0fddf1_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28824_29_55872044db(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28824_29_55872044db, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28824_29_55872044db), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_8ff453043f = False
def fn_boot_1_script_src_mjs_t2p_async_29246_29_8ff453043f(state, local_t2p_l8425_f87ba29855_0, local_t2p_l8426_c828370043_1, local_t2p_l8427_f4168eb73a_2, local_t2p_l8428_363705b4bf_3, local_t2p_l8429_8ad231fc05_4, local_t2p_l8430_82bbb981a5_5, local_t2p_l8431_c29a3cc311_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29246_29_8ff453043f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_8ff453043f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_8ff453043f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_8ff453043f = True
    with state._heap.frame(state, (local_t2p_l8425_f87ba29855_0, local_t2p_l8426_c828370043_1, local_t2p_l8427_f4168eb73a_2, local_t2p_l8428_363705b4bf_3, local_t2p_l8429_8ad231fc05_4, local_t2p_l8430_82bbb981a5_5, local_t2p_l8431_c29a3cc311_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8431_c29a3cc311_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_44b1d02131 = False
def fn_boot_1_script_src_mjs_t2p_async_29246_29_44b1d02131(state, local_t2p_l8489_0d55963ede_0, local_t2p_l8490_b78b9d8c3f_1, local_t2p_l8491_9f5979bfe2_2, local_t2p_l8492_25b2c9d7ee_3, local_t2p_l8493_792749389b_4, local_t2p_l8494_1c2dde83e2_5, local_t2p_l8495_4a49b95622_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29246_29_44b1d02131"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_44b1d02131, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_44b1d02131:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_44b1d02131 = True
    with state._heap.frame(state, (local_t2p_l8489_0d55963ede_0, local_t2p_l8490_b78b9d8c3f_1, local_t2p_l8491_9f5979bfe2_2, local_t2p_l8492_25b2c9d7ee_3, local_t2p_l8493_792749389b_4, local_t2p_l8494_1c2dde83e2_5, local_t2p_l8495_4a49b95622_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8495_4a49b95622_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8489_0d55963ede_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8490_b78b9d8c3f_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8491_9f5979bfe2_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8492_25b2c9d7ee_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8493_792749389b_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8494_1c2dde83e2_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_29246_29_ae8782892c(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture3.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture4.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture5.get()
                        value_35 = _Cell(value_34)
                        return value_22(value_25, value_27, value_29, value_31, value_33, value_35)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_29246_29_ae8782892c, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_29246_29_ae8782892c), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_36 = _roots.keep(value_22(value_11, value_13, value_15, value_17, value_19, value_21))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_9, value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_cbad344ee9 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_28_cbad344ee9(state, local_t2p_l9001_7febbc696b_0, local_t2p_l9002_78eb36ec59_1, local_t2p_l9003_accb0a0985_2, local_t2p_l9004_89423af7bf_3, local_t2p_l9005_156d2bafa2_4, local_t2p_l9006_cc542106e7_5, local_t2p_l9007_619f57dea1_6, local_t2p_l9008_d66c6d4e1d_7, local_t2p_l9009_db7789d067_8, local_t2p_l9010_3abb8e8358_9, local_t2p_l9011_451451d09d_10, local_t2p_l9012_718a44fb99_11, local_t2p_l9013_88059b3968_12, local_t2p_l9014_2279ca7bb0_13, local_t2p_l9015_83d5120ca1_14, local_t2p_l9016_91cd6a31da_15, local_t2p_l9017_7a3ba8b528_16, local_t2p_l9018_a79464e63b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_28_cbad344ee9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_cbad344ee9, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_cbad344ee9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_cbad344ee9 = True
    with state._heap.frame(state, (local_t2p_l9001_7febbc696b_0, local_t2p_l9002_78eb36ec59_1, local_t2p_l9003_accb0a0985_2, local_t2p_l9004_89423af7bf_3, local_t2p_l9005_156d2bafa2_4, local_t2p_l9006_cc542106e7_5, local_t2p_l9007_619f57dea1_6, local_t2p_l9008_d66c6d4e1d_7, local_t2p_l9009_db7789d067_8, local_t2p_l9010_3abb8e8358_9, local_t2p_l9011_451451d09d_10, local_t2p_l9012_718a44fb99_11, local_t2p_l9013_88059b3968_12, local_t2p_l9014_2279ca7bb0_13, local_t2p_l9015_83d5120ca1_14, local_t2p_l9016_91cd6a31da_15, local_t2p_l9017_7a3ba8b528_16, local_t2p_l9018_a79464e63b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9018_a79464e63b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9018_a79464e63b_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_28837")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l9018_a79464e63b_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9001_7febbc696b_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9002_78eb36ec59_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9003_accb0a0985_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9004_89423af7bf_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9005_156d2bafa2_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9006_cc542106e7_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9007_619f57dea1_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9008_d66c6d4e1d_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9009_db7789d067_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9010_3abb8e8358_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9011_451451d09d_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9012_718a44fb99_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9013_88059b3968_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9014_2279ca7bb0_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9015_83d5120ca1_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9016_91cd6a31da_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9017_7a3ba8b528_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28824_28_7441dc84ea(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28824_28_7441dc84ea, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28824_28_7441dc84ea), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_462be397df = False
def fn_boot_1_script_src_mjs_t2p_async_30372_31_462be397df(state, local_t2p_l9233_8b3f6a0b9a_0, local_t2p_l9234_e4a12f1257_1, local_t2p_l9235_36e0e83286_2, local_t2p_l9236_ba7b8f3c57_3, local_t2p_l9237_de426cfa2a_4, local_t2p_l9238_c84f76c681_5, local_t2p_l9239_0d8b30be85_6, local_t2p_l9240_c475f27ae3_7, local_t2p_l9241_8c8ea00829_8, local_t2p_l9242_00d4986395_9, local_t2p_l9243_f998fa8cb6_10, local_t2p_l9244_15571a8d21_11, local_t2p_l9245_4820503085_12, local_t2p_l9246_c490624ae1_13, local_t2p_l9247_62688ede0f_14, local_t2p_l9248_69edc1768f_15, local_t2p_l9249_2e4b543177_16, local_t2p_l9250_21b8173bb1_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_31_462be397df"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_462be397df, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_462be397df:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_462be397df = True
    with state._heap.frame(state, (local_t2p_l9233_8b3f6a0b9a_0, local_t2p_l9234_e4a12f1257_1, local_t2p_l9235_36e0e83286_2, local_t2p_l9236_ba7b8f3c57_3, local_t2p_l9237_de426cfa2a_4, local_t2p_l9238_c84f76c681_5, local_t2p_l9239_0d8b30be85_6, local_t2p_l9240_c475f27ae3_7, local_t2p_l9241_8c8ea00829_8, local_t2p_l9242_00d4986395_9, local_t2p_l9243_f998fa8cb6_10, local_t2p_l9244_15571a8d21_11, local_t2p_l9245_4820503085_12, local_t2p_l9246_c490624ae1_13, local_t2p_l9247_62688ede0f_14, local_t2p_l9248_69edc1768f_15, local_t2p_l9249_2e4b543177_16, local_t2p_l9250_21b8173bb1_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9250_21b8173bb1_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("dependency_31034")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9250_21b8173bb1_17.get()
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
                value_27 = local_t2p_l9250_21b8173bb1_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9233_8b3f6a0b9a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9234_e4a12f1257_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9235_36e0e83286_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9236_ba7b8f3c57_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9237_de426cfa2a_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9238_c84f76c681_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9239_0d8b30be85_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9240_c475f27ae3_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9241_8c8ea00829_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9242_00d4986395_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9243_f998fa8cb6_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9244_15571a8d21_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9245_4820503085_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9246_c490624ae1_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9247_62688ede0f_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9248_69edc1768f_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9249_2e4b543177_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30372_31_a39527da2f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30372_31_a39527da2f, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30372_31_a39527da2f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_01c1166b77 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_01c1166b77(state, local_t2p_l9551_8350928ae4_0, local_t2p_l9552_3f7940f449_1, local_t2p_l9553_d574305d58_2, local_t2p_l9554_90b25362a0_3, local_t2p_l9555_b7c6c7dac6_4, local_t2p_l9556_acc8b0c502_5, local_t2p_l9557_95cf376922_6, local_t2p_l9558_64a9309ce4_7, local_t2p_l9559_081e026a80_8, local_t2p_l9560_9cb96a6d6f_9, local_t2p_l9561_4fda1576ca_10, local_t2p_l9562_06ae1ef6e9_11, local_t2p_l9563_9324675532_12, local_t2p_l9564_f4a64a3fcc_13, local_t2p_l9565_93804b041a_14, local_t2p_l9566_8d5e09b927_15, local_t2p_l9567_1da2004c57_16, local_t2p_l9568_f6f55f77b4_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_01c1166b77"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_01c1166b77, unit_8312887ac02f, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_01c1166b77:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_01c1166b77 = True
    with state._heap.frame(state, (local_t2p_l9551_8350928ae4_0, local_t2p_l9552_3f7940f449_1, local_t2p_l9553_d574305d58_2, local_t2p_l9554_90b25362a0_3, local_t2p_l9555_b7c6c7dac6_4, local_t2p_l9556_acc8b0c502_5, local_t2p_l9557_95cf376922_6, local_t2p_l9558_64a9309ce4_7, local_t2p_l9559_081e026a80_8, local_t2p_l9560_9cb96a6d6f_9, local_t2p_l9561_4fda1576ca_10, local_t2p_l9562_06ae1ef6e9_11, local_t2p_l9563_9324675532_12, local_t2p_l9564_f4a64a3fcc_13, local_t2p_l9565_93804b041a_14, local_t2p_l9566_8d5e09b927_15, local_t2p_l9567_1da2004c57_16, local_t2p_l9568_f6f55f77b4_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9568_f6f55f77b4_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l9568_f6f55f77b4_17.get()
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
                                local_t2p_l9569_15c89a0bcf_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l9569_15c89a0bcf_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l9569_15c89a0bcf_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "has"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l9570_4105ebc12d_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l9570_4105ebc12d_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l9569_15c89a0bcf_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l9570_4105ebc12d_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l9571_347dc07a9b_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l9571_347dc07a9b_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l9571_347dc07a9b_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l9569_15c89a0bcf_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l9570_4105ebc12d_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l9568_f6f55f77b4_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("id_30751")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l9572_f641a6989f_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l9572_f641a6989f_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        local_t2p_l9573_3950298219_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l9573_3950298219_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l9573_3950298219_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l9573_3950298219_58
                        value_63 = value_64
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = local_t2p_l9568_f6f55f77b4_17.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell("factories")
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                        _stmt_stack[-1].append(value_70)
                                        local_t2p_l9574_6b351eaf17_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l9574_6b351eaf17_70)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_72 = local_t2p_l9574_6b351eaf17_70
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = "has"
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l9575_dd658a1fb2_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l9575_dd658a1fb2_77)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_79 = local_t2p_l9574_6b351eaf17_70
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l9575_dd658a1fb2_77
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                                        _stmt_stack[-1].append(value_83)
                                        local_t2p_l9576_31d2a73af7_83 = value_83
                                        _roots.scopes[-1].append(local_t2p_l9576_31d2a73af7_83)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_85 = local_t2p_l9576_31d2a73af7_83
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l9574_6b351eaf17_70
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l9575_dd658a1fb2_77
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_91 = local_t2p_l9568_f6f55f77b4_17.get()
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("id_30751")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_92, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _roots.keep(_Vector([value_95], 1))
                                            local_t2p_l9577_124fcbd474_96 = _roots.bind(_Cell(value_96))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_98 = _roots.keep(local_t2p_l9577_124fcbd474_96)
                                        value_99 = value_98
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = value_101
                                local_t2p_l9578_10caaafc77_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l9578_10caaafc77_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_104 = local_t2p_l9578_10caaafc77_102
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                            if value_106:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = local_t2p_l9568_f6f55f77b4_17.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell("graphRows")
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                        _stmt_stack[-1].append(value_113)
                                        local_t2p_l9579_e1aa74a073_113 = value_113
                                        _roots.scopes[-1].append(local_t2p_l9579_e1aa74a073_113)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = local_t2p_l9579_e1aa74a073_113
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = "has"
                                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_116, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        local_t2p_l9580_d8c1175347_120 = value_120
                                        _roots.scopes[-1].append(local_t2p_l9580_d8c1175347_120)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_122 = local_t2p_l9579_e1aa74a073_113
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l9580_d8c1175347_120
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_123, value_125)
                                        _stmt_stack[-1].append(value_126)
                                        local_t2p_l9581_f7d5cd2fa1_126 = value_126
                                        _roots.scopes[-1].append(local_t2p_l9581_f7d5cd2fa1_126)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_128 = local_t2p_l9581_f7d5cd2fa1_126
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l9579_e1aa74a073_113
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l9580_d8c1175347_120
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_134 = local_t2p_l9568_f6f55f77b4_17.get()
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell("id_30751")
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_135, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _roots.keep(_Vector([value_138], 1))
                                            local_t2p_l9582_7696693ea0_139 = _roots.bind(_Cell(value_139))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_141 = _roots.keep(local_t2p_l9582_7696693ea0_139)
                                        value_142 = value_141
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_129, value_131, value_133, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = value_144
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                value_148 = not (value_147)
                                value_149 = value_148
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_107 = value_150
                            else:
                                value_151 = local_t2p_l9578_10caaafc77_102
                                value_107 = value_151
                            value_152 = _roots.keep(value_107)
                        value_63 = value_152
                    value_153 = _roots.keep(value_63)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l9568_f6f55f77b4_17.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l9551_8350928ae4_0.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l9552_3f7940f449_1.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l9553_d574305d58_2.get()
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l9554_90b25362a0_3.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l9555_b7c6c7dac6_4.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l9556_acc8b0c502_5.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l9557_95cf376922_6.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l9558_64a9309ce4_7.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l9559_081e026a80_8.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l9560_9cb96a6d6f_9.get()
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = local_t2p_l9561_4fda1576ca_10.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = local_t2p_l9562_06ae1ef6e9_11.get()
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l9563_9324675532_12.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l9564_f4a64a3fcc_13.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l9565_93804b041a_14.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l9566_8d5e09b927_15.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = local_t2p_l9567_1da2004c57_16.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                def value_192(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_193 = capture0.get()
                        value_194 = _Cell(value_193)
                        value_195 = capture1.get()
                        value_196 = _Cell(value_195)
                        value_197 = capture2.get()
                        value_198 = _Cell(value_197)
                        value_199 = capture3.get()
                        value_200 = _Cell(value_199)
                        value_201 = capture4.get()
                        value_202 = _Cell(value_201)
                        value_203 = capture5.get()
                        value_204 = _Cell(value_203)
                        value_205 = capture6.get()
                        value_206 = _Cell(value_205)
                        value_207 = capture7.get()
                        value_208 = _Cell(value_207)
                        value_209 = capture8.get()
                        value_210 = _Cell(value_209)
                        value_211 = capture9.get()
                        value_212 = _Cell(value_211)
                        value_213 = capture10.get()
                        value_214 = _Cell(value_213)
                        value_215 = capture11.get()
                        value_216 = _Cell(value_215)
                        value_217 = capture12.get()
                        value_218 = _Cell(value_217)
                        value_219 = capture13.get()
                        value_220 = _Cell(value_219)
                        value_221 = capture14.get()
                        value_222 = _Cell(value_221)
                        value_223 = capture15.get()
                        value_224 = _Cell(value_223)
                        value_225 = capture16.get()
                        value_226 = _Cell(value_225)
                        return value_192(value_194, value_196, value_198, value_200, value_202, value_204, value_206, value_208, value_210, value_212, value_214, value_216, value_218, value_220, value_222, value_224, value_226)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_30372_30_1a367dc9ec), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_227 = _roots.keep(value_192(value_159, value_161, value_163, value_165, value_167, value_169, value_171, value_173, value_175, value_177, value_179, value_181, value_183, value_185, value_187, value_189, value_191))
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_157, value_228)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6(state, local_t2p_l10061_77493b54d2_0, local_t2p_l10062_3c04703eb3_1, local_t2p_l10063_5c98e95302_2, local_t2p_l10064_f41b9db3ff_3, local_t2p_l10065_944baa7417_4, local_t2p_l10066_ad4058643a_5, local_t2p_l10067_4f7b039c8d_6, local_t2p_l10068_016ffa6c72_7, local_t2p_l10069_817c40d437_8, local_t2p_l10070_3c484b19eb_9, local_t2p_l10071_0051f30581_10, local_t2p_l10072_8aec521917_11, local_t2p_l10073_0b5b437c85_12, local_t2p_l10074_ea416cd5a5_13, local_t2p_l10075_100d18ddc8_14, local_t2p_l10076_d6d5ec7f0b_15, local_t2p_l10077_4f675884cd_16, local_t2p_l10078_2dfb27ed8f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6 = True
    with state._heap.frame(state, (local_t2p_l10061_77493b54d2_0, local_t2p_l10062_3c04703eb3_1, local_t2p_l10063_5c98e95302_2, local_t2p_l10064_f41b9db3ff_3, local_t2p_l10065_944baa7417_4, local_t2p_l10066_ad4058643a_5, local_t2p_l10067_4f7b039c8d_6, local_t2p_l10068_016ffa6c72_7, local_t2p_l10069_817c40d437_8, local_t2p_l10070_3c484b19eb_9, local_t2p_l10071_0051f30581_10, local_t2p_l10072_8aec521917_11, local_t2p_l10073_0b5b437c85_12, local_t2p_l10074_ea416cd5a5_13, local_t2p_l10075_100d18ddc8_14, local_t2p_l10076_d6d5ec7f0b_15, local_t2p_l10077_4f675884cd_16, local_t2p_l10078_2dfb27ed8f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10078_2dfb27ed8f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10078_2dfb27ed8f_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:30399:30414:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10078_2dfb27ed8f_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10061_77493b54d2_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10062_3c04703eb3_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10063_5c98e95302_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10064_f41b9db3ff_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10065_944baa7417_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10066_ad4058643a_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10067_4f7b039c8d_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10068_016ffa6c72_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10069_817c40d437_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10070_3c484b19eb_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10071_0051f30581_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10072_8aec521917_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10073_0b5b437c85_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10074_ea416cd5a5_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10075_100d18ddc8_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10076_d6d5ec7f0b_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10077_4f675884cd_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30372_30_cbb1b7068b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30372_30_cbb1b7068b, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30372_30_cbb1b7068b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_3_50a4c022d9 = False
def fn_boot_1_script_src_mjs_t2p_async_method_3_50a4c022d9(state, local_t2p_l10188_7b9ad4946a_0, local_t2p_l10189_ce96763410_1, local_t2p_l10190_ea0db78a92_2, local_t2p_l10191_2c59714774_3, local_t2p_l10192_09b21d4611_4, local_t2p_l10193_9041ba5276_5, local_t2p_l10194_c2e2c34e70_6, local_t2p_l10195_8a834ea0a1_7, local_t2p_l10196_8a5f131e9c_8, local_t2p_l10197_3150bb9929_9, local_t2p_l10198_e1fea643af_10, local_t2p_l10199_9e08536ece_11, local_t2p_l10200_a32f5e96d4_12, local_t2p_l10201_754fb86ca3_13, local_t2p_l10202_ec54185539_14, local_t2p_l10203_5f97ab85f9_15, local_t2p_l10204_2fa018f4bd_16, local_t2p_l10205_1fe7716ffd_17, local_t2p_l10206_9ec5e7b8c4_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_3_50a4c022d9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_50a4c022d9, unit_75a536f41d06, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_50a4c022d9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_50a4c022d9 = True
    with state._heap.frame(state, (local_t2p_l10188_7b9ad4946a_0, local_t2p_l10189_ce96763410_1, local_t2p_l10190_ea0db78a92_2, local_t2p_l10191_2c59714774_3, local_t2p_l10192_09b21d4611_4, local_t2p_l10193_9041ba5276_5, local_t2p_l10194_c2e2c34e70_6, local_t2p_l10195_8a834ea0a1_7, local_t2p_l10196_8a5f131e9c_8, local_t2p_l10197_3150bb9929_9, local_t2p_l10198_e1fea643af_10, local_t2p_l10199_9e08536ece_11, local_t2p_l10200_a32f5e96d4_12, local_t2p_l10201_754fb86ca3_13, local_t2p_l10202_ec54185539_14, local_t2p_l10203_5f97ab85f9_15, local_t2p_l10204_2fa018f4bd_16, local_t2p_l10205_1fe7716ffd_17, local_t2p_l10206_9ec5e7b8c4_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l10205_1fe7716ffd_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10206_9ec5e7b8c4_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l10207_ce2d24a980_24 = value_24
                _roots.scopes[-1].append(local_t2p_l10207_ce2d24a980_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_28 = local_t2p_l10207_ce2d24a980_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:30387:30390:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l10206_9ec5e7b8c4_18.get()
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
                            value_37 = local_t2p_l10207_ce2d24a980_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("@t2:async:30391:30398:parameterInput")
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l10206_9ec5e7b8c4_18.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_38, value_39, value_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l10207_ce2d24a980_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("@t2:async:30399:30414:parameterInput")
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l10206_9ec5e7b8c4_18.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(2.0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_47, value_48, value_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l10207_ce2d24a980_24
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("row_30387")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("row")
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(True)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_56, value_57, value_58, value_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l10207_ce2d24a980_24
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("open_30391")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("open")
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(True)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_62, value_63, value_64, value_65)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_67 = local_t2p_l10207_ce2d24a980_24
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("visited_30399")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("visited")
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(True)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_68, value_69, value_70, value_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l10207_ce2d24a980_24
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l10188_7b9ad4946a_0.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l10189_ce96763410_1.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l10190_ea0db78a92_2.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l10191_2c59714774_3.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l10192_09b21d4611_4.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l10193_9041ba5276_5.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l10194_c2e2c34e70_6.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l10195_8a834ea0a1_7.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l10196_8a5f131e9c_8.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l10197_3150bb9929_9.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l10198_e1fea643af_10.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l10199_9e08536ece_11.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l10200_a32f5e96d4_12.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l10201_754fb86ca3_13.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l10202_ec54185539_14.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l10203_5f97ab85f9_15.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l10204_2fa018f4bd_16.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            def value_109(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_30372_30_34da3a46ef(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                                def clone():
                                    value_110 = capture0.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = capture1.get()
                                    value_113 = _Cell(value_112)
                                    value_114 = capture2.get()
                                    value_115 = _Cell(value_114)
                                    value_116 = capture3.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = capture4.get()
                                    value_119 = _Cell(value_118)
                                    value_120 = capture5.get()
                                    value_121 = _Cell(value_120)
                                    value_122 = capture6.get()
                                    value_123 = _Cell(value_122)
                                    value_124 = capture7.get()
                                    value_125 = _Cell(value_124)
                                    value_126 = capture8.get()
                                    value_127 = _Cell(value_126)
                                    value_128 = capture9.get()
                                    value_129 = _Cell(value_128)
                                    value_130 = capture10.get()
                                    value_131 = _Cell(value_130)
                                    value_132 = capture11.get()
                                    value_133 = _Cell(value_132)
                                    value_134 = capture12.get()
                                    value_135 = _Cell(value_134)
                                    value_136 = capture13.get()
                                    value_137 = _Cell(value_136)
                                    value_138 = capture14.get()
                                    value_139 = _Cell(value_138)
                                    value_140 = capture15.get()
                                    value_141 = _Cell(value_140)
                                    value_142 = capture16.get()
                                    value_143 = _Cell(value_142)
                                    return value_109(value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141, value_143)
                                return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_30372_30_34da3a46ef, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_30372_30_34da3a46ef), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                            value_144 = _roots.keep(value_109(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108))
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_74, value_145)
                            _stmt_stack[-1].append(value_146)
                            raise _Return(value_146)
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l10208_6b22410eb8_146 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l10207_ce2d24a980_24
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l10208_6b22410eb8_146.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_149, value_151)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l10207_ce2d24a980_24
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_154)
                                    _stmt_stack[-1].append(value_155)
                                    raise _Return(value_155)
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_556fb7097c = False
def fn_boot_1_script_src_mjs_t2p_async_31207_31_556fb7097c(state, local_t2p_l10245_af1bef8ecb_0, local_t2p_l10246_79288b5470_1, local_t2p_l10247_d4a982ca29_2, local_t2p_l10248_c5c80ab5c8_3, local_t2p_l10249_f2b88025ff_4, local_t2p_l10250_860af63818_5, local_t2p_l10251_dc372a5304_6, local_t2p_l10252_d5c97f79b1_7, local_t2p_l10253_a26570e95d_8, local_t2p_l10254_2769fc0a29_9, local_t2p_l10255_7abc01dab2_10, local_t2p_l10256_9b2f818a0c_11, local_t2p_l10257_6ee7be8535_12, local_t2p_l10258_6e9d6ffefd_13, local_t2p_l10259_a11c2663cf_14, local_t2p_l10260_c0d442cc29_15, local_t2p_l10261_afe8d7ab75_16, local_t2p_l10262_16815508bf_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31207_31_556fb7097c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_556fb7097c, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_556fb7097c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_556fb7097c = True
    with state._heap.frame(state, (local_t2p_l10245_af1bef8ecb_0, local_t2p_l10246_79288b5470_1, local_t2p_l10247_d4a982ca29_2, local_t2p_l10248_c5c80ab5c8_3, local_t2p_l10249_f2b88025ff_4, local_t2p_l10250_860af63818_5, local_t2p_l10251_dc372a5304_6, local_t2p_l10252_d5c97f79b1_7, local_t2p_l10253_a26570e95d_8, local_t2p_l10254_2769fc0a29_9, local_t2p_l10255_7abc01dab2_10, local_t2p_l10256_9b2f818a0c_11, local_t2p_l10257_6ee7be8535_12, local_t2p_l10258_6e9d6ffefd_13, local_t2p_l10259_a11c2663cf_14, local_t2p_l10260_c0d442cc29_15, local_t2p_l10261_afe8d7ab75_16, local_t2p_l10262_16815508bf_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10262_16815508bf_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10262_16815508bf_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_dbefb31915 = False
def fn_boot_1_script_src_mjs_t2p_async_31207_31_dbefb31915(state, local_t2p_l10378_b3a2e39472_0, local_t2p_l10379_5775568c32_1, local_t2p_l10380_425e6a880e_2, local_t2p_l10381_a021c052f0_3, local_t2p_l10382_b0f2189af4_4, local_t2p_l10383_4f50515636_5, local_t2p_l10384_202df98f8c_6, local_t2p_l10385_45b9979a66_7, local_t2p_l10386_806d4c90e8_8, local_t2p_l10387_ff11721a47_9, local_t2p_l10388_222aa1981c_10, local_t2p_l10389_100a23a11c_11, local_t2p_l10390_d06e644cbd_12, local_t2p_l10391_cbc2080e0f_13, local_t2p_l10392_d00dc78fa0_14, local_t2p_l10393_0dd399d2e8_15, local_t2p_l10394_22d4c59665_16, local_t2p_l10395_37521400d4_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31207_31_dbefb31915"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_dbefb31915, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_dbefb31915:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_dbefb31915 = True
    with state._heap.frame(state, (local_t2p_l10378_b3a2e39472_0, local_t2p_l10379_5775568c32_1, local_t2p_l10380_425e6a880e_2, local_t2p_l10381_a021c052f0_3, local_t2p_l10382_b0f2189af4_4, local_t2p_l10383_4f50515636_5, local_t2p_l10384_202df98f8c_6, local_t2p_l10385_45b9979a66_7, local_t2p_l10386_806d4c90e8_8, local_t2p_l10387_ff11721a47_9, local_t2p_l10388_222aa1981c_10, local_t2p_l10389_100a23a11c_11, local_t2p_l10390_d06e644cbd_12, local_t2p_l10391_cbc2080e0f_13, local_t2p_l10392_d00dc78fa0_14, local_t2p_l10393_0dd399d2e8_15, local_t2p_l10394_22d4c59665_16, local_t2p_l10395_37521400d4_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10395_37521400d4_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10378_b3a2e39472_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10379_5775568c32_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l10380_425e6a880e_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10381_a021c052f0_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10382_b0f2189af4_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10383_4f50515636_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10384_202df98f8c_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10385_45b9979a66_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10386_806d4c90e8_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10387_ff11721a47_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10388_222aa1981c_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10389_100a23a11c_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10390_d06e644cbd_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10391_cbc2080e0f_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10392_d00dc78fa0_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10393_0dd399d2e8_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10394_22d4c59665_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_31207_31_38ff0bde21(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_31207_31_38ff0bde21, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_31207_31_38ff0bde21), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_33093____ab850a9ad4 = False
def fn_boot_1_script_src_mjs_t2p_fn_33093____ab850a9ad4(state, local_t2p_l10802_b1d2111e08_0, local_t2p_l10803_a698cea140_1, local_t2p_l10804_ea957d7e39_2, local_t2p_l10805_210563e4f5_3, local_t2p_l10806_d43b4de812_4, local_t2p_l10807_71c8f9dc51_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_33093____ab850a9ad4"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_33093____ab850a9ad4, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_33093____ab850a9ad4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_33093____ab850a9ad4 = True
    with state._heap.frame(state, (local_t2p_l10802_b1d2111e08_0, local_t2p_l10803_a698cea140_1, local_t2p_l10804_ea957d7e39_2, local_t2p_l10805_210563e4f5_3, local_t2p_l10806_d43b4de812_4, local_t2p_l10807_71c8f9dc51_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l10803_a698cea140_1.get()
                        local_t2p_l10808_f6bc0c9df7_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l10808_f6bc0c9df7_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l10808_f6bc0c9df7_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolveAsset"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l10809_0acd7664fa_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l10809_0acd7664fa_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l10808_f6bc0c9df7_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l10809_0acd7664fa_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l10810_4a2d2282cd_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l10810_4a2d2282cd_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l10810_4a2d2282cd_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l10808_f6bc0c9df7_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l10809_0acd7664fa_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l10807_71c8f9dc51_5.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l10811_a5854116ec_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l10811_a5854116ec_30)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3 = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3(state, local_t2p_l10978_23c942749e_0, local_t2p_l10979_be79cba6c1_1, local_t2p_l10980_25ea71043f_2, local_t2p_l10981_d1dad9fa23_3, local_t2p_l10982_feb2082898_4, local_t2p_l10983_d88ef2dfbf_5, local_t2p_l10984_b870bac4aa_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_399088e9a3 = True
    with state._heap.frame(state, (local_t2p_l10978_23c942749e_0, local_t2p_l10979_be79cba6c1_1, local_t2p_l10980_25ea71043f_2, local_t2p_l10981_d1dad9fa23_3, local_t2p_l10982_feb2082898_4, local_t2p_l10983_d88ef2dfbf_5, local_t2p_l10984_b870bac4aa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10984_b870bac4aa_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l10984_b870bac4aa_6.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l10985_c823ba6d36_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l10985_c823ba6d36_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l10985_c823ba6d36_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "import"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l10986_a4986710dd_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l10986_a4986710dd_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l10985_c823ba6d36_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l10986_a4986710dd_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l10987_df691f44e2_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l10987_df691f44e2_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l10987_df691f44e2_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l10985_c823ba6d36_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l10986_a4986710dd_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l10984_b870bac4aa_6.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("spec_33153")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l10988_22f1c2ead5_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l10988_22f1c2ead5_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l10984_b870bac4aa_6.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10978_23c942749e_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10979_be79cba6c1_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10980_25ea71043f_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10981_d1dad9fa23_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10982_feb2082898_4.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10983_d88ef2dfbf_5.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33147_33_8689a45e62(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                        value_64 = _Cell(value_63)
                        value_65 = capture1.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture3.get()
                        value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        return value_61(value_64, value_66, value_68, value_71, value_73, value_75)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33147_33_8689a45e62, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33147_33_8689a45e62), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_76 = _roots.keep(value_61(value_50, value_52, value_54, value_56, value_58, value_60))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_e0f9d40008 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_34_e0f9d40008(state, local_t2p_l11301_5db87a4d73_0, local_t2p_l11302_39aef5fbb8_1, local_t2p_l11303_045e9e3b7c_2, local_t2p_l11304_88147ba5c6_3, local_t2p_l11305_d03a82decb_4, local_t2p_l11306_8da1a87006_5, local_t2p_l11307_9ce63b09f3_6, local_t2p_l11308_b109941e73_7, local_t2p_l11309_89c8c0fd1a_8, local_t2p_l11310_725e2fb508_9, local_t2p_l11311_9ec9d80c22_10, local_t2p_l11312_eb90a593f4_11, local_t2p_l11313_ce6068e283_12, local_t2p_l11314_cedbb420e7_13, local_t2p_l11315_066aab5477_14, local_t2p_l11316_9578548e29_15, local_t2p_l11317_8541ef4d02_16, local_t2p_l11318_9d4346d346_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_34_e0f9d40008"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_e0f9d40008, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_e0f9d40008:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_e0f9d40008 = True
    with state._heap.frame(state, (local_t2p_l11301_5db87a4d73_0, local_t2p_l11302_39aef5fbb8_1, local_t2p_l11303_045e9e3b7c_2, local_t2p_l11304_88147ba5c6_3, local_t2p_l11305_d03a82decb_4, local_t2p_l11306_8da1a87006_5, local_t2p_l11307_9ce63b09f3_6, local_t2p_l11308_b109941e73_7, local_t2p_l11309_89c8c0fd1a_8, local_t2p_l11310_725e2fb508_9, local_t2p_l11311_9ec9d80c22_10, local_t2p_l11312_eb90a593f4_11, local_t2p_l11313_ce6068e283_12, local_t2p_l11314_cedbb420e7_13, local_t2p_l11315_066aab5477_14, local_t2p_l11316_9578548e29_15, local_t2p_l11317_8541ef4d02_16, local_t2p_l11318_9d4346d346_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11318_9d4346d346_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11318_9d4346d346_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l11301_5db87a4d73_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l11302_39aef5fbb8_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11303_045e9e3b7c_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11304_88147ba5c6_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11305_d03a82decb_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11306_8da1a87006_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11307_9ce63b09f3_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11308_b109941e73_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11309_89c8c0fd1a_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11310_725e2fb508_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11311_9ec9d80c22_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11312_eb90a593f4_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11313_ce6068e283_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11314_cedbb420e7_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11315_066aab5477_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11316_9578548e29_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11317_8541ef4d02_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_34_fb6c9efa88(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_34_fb6c9efa88, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_34_fb6c9efa88), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_33912____ec615b9634 = False
def fn_boot_1_script_src_mjs_t2p_fn_33912____ec615b9634(state, local_t2p_l11458_03451fa46b_0, local_t2p_l11459_4a3594fe96_1, local_t2p_l11460_b8ed534e15_2, local_t2p_l11461_8be2e7fea1_3, local_t2p_l11462_2ecddaaa7e_4, local_t2p_l11463_8b8bb36f25_5, local_t2p_l11464_58f7f35636_6, local_t2p_l11465_2029952fe7_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_33912____ec615b9634"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_33912____ec615b9634, unit_4d89f1d7a209, unit_58ae29564c0d, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_33912____ec615b9634:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_33912____ec615b9634 = True
    with state._heap.frame(state, (local_t2p_l11458_03451fa46b_0, local_t2p_l11459_4a3594fe96_1, local_t2p_l11460_b8ed534e15_2, local_t2p_l11461_8be2e7fea1_3, local_t2p_l11462_2ecddaaa7e_4, local_t2p_l11463_8b8bb36f25_5, local_t2p_l11464_58f7f35636_6, local_t2p_l11465_2029952fe7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_9 = local_t2p_l11459_4a3594fe96_1.get()
                                local_t2p_l11466_c375db8532_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l11466_c375db8532_9)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l11466_c375db8532_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "arriveChunk"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l11467_f07650d696_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l11467_f07650d696_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l11466_c375db8532_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l11467_f07650d696_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l11468_1baedef1f6_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l11468_1baedef1f6_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l11468_1baedef1f6_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l11466_c375db8532_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l11467_f07650d696_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l11460_b8ed534e15_2.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l11465_2029952fe7_7.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l11461_8be2e7fea1_3.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("Set")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_44 = _Vector([], 0)
                                            local_t2p_l11469_99c9d13174_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l11469_99c9d13174_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_43, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_33, value_35, value_39, value_50], 4))
                                    local_t2p_l11470_bee50e7fcc_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l11470_bee50e7fcc_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        local_t2p_l11471_d063579b65_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l11471_d063579b65_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l11471_d063579b65_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "catch"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l11472_81b7d41666_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l11472_81b7d41666_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l11471_d063579b65_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l11472_81b7d41666_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l11473_efa7b42650_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l11473_efa7b42650_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l11473_efa7b42650_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l11471_d063579b65_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l11472_81b7d41666_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("")
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(0.0)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("()=>void 0")
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(False)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(True)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l11458_03451fa46b_0.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            def value_85(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_33978____83bf19c899(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_86 = capture0.get()
                                    value_87 = _Cell(value_86)
                                    return value_85(value_87)
                                return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_33978____83bf19c899, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_call_33978____83bf19c899), (state, capture0,))
                            value_88 = _roots.keep(value_85(value_84))
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_78, value_79, value_80, value_81, value_82, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _roots.keep(_Vector([value_91], 1))
                            local_t2p_l11474_1affa1b3e5_92 = _roots.bind(_Cell(value_92))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l11474_1affa1b3e5_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_73, value_75, value_77, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_0ca4497271 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_33_0ca4497271(state, local_t2p_l11505_28117b3395_0, local_t2p_l11506_c1d948c179_1, local_t2p_l11507_8185303feb_2, local_t2p_l11508_67abf8d2c8_3, local_t2p_l11509_fe362be46b_4, local_t2p_l11510_775548c32c_5, local_t2p_l11511_670e1e6fe8_6, local_t2p_l11512_305110dab0_7, local_t2p_l11513_d3c3cddca9_8, local_t2p_l11514_f74a649263_9, local_t2p_l11515_aed7c3c74e_10, local_t2p_l11516_2b0df11755_11, local_t2p_l11517_14015fcfcc_12, local_t2p_l11518_0849ab473f_13, local_t2p_l11519_e9b41d691f_14, local_t2p_l11520_2986a80be5_15, local_t2p_l11521_1cb59576fb_16, local_t2p_l11522_4007df3b7d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_33_0ca4497271"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_0ca4497271, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_0ca4497271:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_0ca4497271 = True
    with state._heap.frame(state, (local_t2p_l11505_28117b3395_0, local_t2p_l11506_c1d948c179_1, local_t2p_l11507_8185303feb_2, local_t2p_l11508_67abf8d2c8_3, local_t2p_l11509_fe362be46b_4, local_t2p_l11510_775548c32c_5, local_t2p_l11511_670e1e6fe8_6, local_t2p_l11512_305110dab0_7, local_t2p_l11513_d3c3cddca9_8, local_t2p_l11514_f74a649263_9, local_t2p_l11515_aed7c3c74e_10, local_t2p_l11516_2b0df11755_11, local_t2p_l11517_14015fcfcc_12, local_t2p_l11518_0849ab473f_13, local_t2p_l11519_e9b41d691f_14, local_t2p_l11520_2986a80be5_15, local_t2p_l11521_1cb59576fb_16, local_t2p_l11522_4007df3b7d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11522_4007df3b7d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("arrival_33826")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11522_4007df3b7d_17.get()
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
                value_27 = local_t2p_l11522_4007df3b7d_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11505_28117b3395_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11506_c1d948c179_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11507_8185303feb_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11508_67abf8d2c8_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11509_fe362be46b_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11510_775548c32c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11511_670e1e6fe8_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11512_305110dab0_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11513_d3c3cddca9_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11514_f74a649263_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11515_aed7c3c74e_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11516_2b0df11755_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11517_14015fcfcc_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11518_0849ab473f_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11519_e9b41d691f_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11520_2986a80be5_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11521_1cb59576fb_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_33_79a51d3538(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_33_79a51d3538, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_33_79a51d3538), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_c1882354b7 = False
def fn_boot_1_script_src_mjs_t2p_async_35033_35_c1882354b7(state, local_t2p_l11937_afa84865d3_0, local_t2p_l11938_558ca85d00_1, local_t2p_l11939_bd085f23ba_2, local_t2p_l11940_52dcc61a8e_3, local_t2p_l11941_6c10e8cf8e_4, local_t2p_l11942_dd74b279a7_5, local_t2p_l11943_38a44db718_6, local_t2p_l11944_6de203a1eb_7, local_t2p_l11945_c17d9dff80_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35033_35_c1882354b7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_c1882354b7, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_c1882354b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_c1882354b7 = True
    with state._heap.frame(state, (local_t2p_l11937_afa84865d3_0, local_t2p_l11938_558ca85d00_1, local_t2p_l11939_bd085f23ba_2, local_t2p_l11940_52dcc61a8e_3, local_t2p_l11941_6c10e8cf8e_4, local_t2p_l11942_dd74b279a7_5, local_t2p_l11943_38a44db718_6, local_t2p_l11944_6de203a1eb_7, local_t2p_l11945_c17d9dff80_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l11945_c17d9dff80_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11945_c17d9dff80_8.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_11, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca(state, local_t2p_l12374_55811cf424_0, local_t2p_l12375_d889a5bd94_1, local_t2p_l12376_4c548fcf6f_2, local_t2p_l12377_50eeb6fc2b_3, local_t2p_l12378_6da67deaef_4, local_t2p_l12379_2283663a9b_5, local_t2p_l12380_bf9e5e6cc7_6, local_t2p_l12381_cc08d13f46_7, local_t2p_l12382_f13e53106f_8, local_t2p_l12383_6430902fc7_9, local_t2p_l12384_dcb4f86232_10, local_t2p_l12385_c448b2cf19_11, local_t2p_l12386_1e9228f2de_12, local_t2p_l12387_b25b9d3bfd_13, local_t2p_l12388_0083a1bf7c_14, local_t2p_l12389_e7d3aeef14_15, local_t2p_l12390_88773657cf_16, local_t2p_l12391_6f77529baa_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca = True
    with state._heap.frame(state, (local_t2p_l12374_55811cf424_0, local_t2p_l12375_d889a5bd94_1, local_t2p_l12376_4c548fcf6f_2, local_t2p_l12377_50eeb6fc2b_3, local_t2p_l12378_6da67deaef_4, local_t2p_l12379_2283663a9b_5, local_t2p_l12380_bf9e5e6cc7_6, local_t2p_l12381_cc08d13f46_7, local_t2p_l12382_f13e53106f_8, local_t2p_l12383_6430902fc7_9, local_t2p_l12384_dcb4f86232_10, local_t2p_l12385_c448b2cf19_11, local_t2p_l12386_1e9228f2de_12, local_t2p_l12387_b25b9d3bfd_13, local_t2p_l12388_0083a1bf7c_14, local_t2p_l12389_e7d3aeef14_15, local_t2p_l12390_88773657cf_16, local_t2p_l12391_6f77529baa_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12391_6f77529baa_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("url_34536")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12391_6f77529baa_17.get()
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
                value_27 = local_t2p_l12391_6f77529baa_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12374_55811cf424_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12375_d889a5bd94_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12376_4c548fcf6f_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12377_50eeb6fc2b_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12378_6da67deaef_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12379_2283663a9b_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12380_bf9e5e6cc7_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12381_cc08d13f46_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12382_f13e53106f_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12383_6430902fc7_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12384_dcb4f86232_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12385_c448b2cf19_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12386_1e9228f2de_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12387_b25b9d3bfd_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12388_0083a1bf7c_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12389_e7d3aeef14_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12390_88773657cf_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34191_34_53fdaa5008(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34191_34_53fdaa5008, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34191_34_53fdaa5008), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_79a1ca77e1 = False
def fn_boot_1_script_src_mjs_t2p_async_35905_36_79a1ca77e1(state, local_t2p_l13419_c746323feb_0, local_t2p_l13420_c425cf8044_1, local_t2p_l13421_8b81adda01_2, local_t2p_l13422_9621824403_3, local_t2p_l13423_625215c428_4, local_t2p_l13424_c0189c1919_5, local_t2p_l13425_db42ce565b_6, local_t2p_l13426_9e6a2ee148_7, local_t2p_l13427_a06ccd66a3_8, local_t2p_l13428_cd42b1fd43_9, local_t2p_l13429_81088c4f7c_10, local_t2p_l13430_3f70b8c7f6_11, local_t2p_l13431_a1b280c34c_12, local_t2p_l13432_a1c912836d_13, local_t2p_l13433_57fc612f03_14, local_t2p_l13434_e64cc71dd1_15, local_t2p_l13435_2bbcd79dcc_16, local_t2p_l13436_0f005266be_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_36_79a1ca77e1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_79a1ca77e1, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_79a1ca77e1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_79a1ca77e1 = True
    with state._heap.frame(state, (local_t2p_l13419_c746323feb_0, local_t2p_l13420_c425cf8044_1, local_t2p_l13421_8b81adda01_2, local_t2p_l13422_9621824403_3, local_t2p_l13423_625215c428_4, local_t2p_l13424_c0189c1919_5, local_t2p_l13425_db42ce565b_6, local_t2p_l13426_9e6a2ee148_7, local_t2p_l13427_a06ccd66a3_8, local_t2p_l13428_cd42b1fd43_9, local_t2p_l13429_81088c4f7c_10, local_t2p_l13430_3f70b8c7f6_11, local_t2p_l13431_a1b280c34c_12, local_t2p_l13432_a1c912836d_13, local_t2p_l13433_57fc612f03_14, local_t2p_l13434_e64cc71dd1_15, local_t2p_l13435_2bbcd79dcc_16, local_t2p_l13436_0f005266be_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13436_0f005266be_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13436_0f005266be_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_36804____0594a00c67 = False
def fn_boot_1_script_src_mjs_t2p_fn_36804____0594a00c67(state, local_t2p_l13861_aef421e54d_0, local_t2p_l13862_c7b961abe3_1, local_t2p_l13863_67b0cd792d_2, local_t2p_l13864_27f4e9a5d9_3, local_t2p_l13865_9149e81169_4, local_t2p_l13866_5c55b9d5e2_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_36804____0594a00c67"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_36804____0594a00c67, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_36804____0594a00c67:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_36804____0594a00c67 = True
    with state._heap.frame(state, (local_t2p_l13861_aef421e54d_0, local_t2p_l13862_c7b961abe3_1, local_t2p_l13863_67b0cd792d_2, local_t2p_l13864_27f4e9a5d9_3, local_t2p_l13865_9149e81169_4, local_t2p_l13866_5c55b9d5e2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l13862_c7b961abe3_1.get()
                        local_t2p_l13867_16d3416ad8_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l13867_16d3416ad8_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l13867_16d3416ad8_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "arriveGraphRow"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l13868_c1ce2ed638_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l13868_c1ce2ed638_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l13867_16d3416ad8_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l13868_c1ce2ed638_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l13869_e67b677aa9_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l13869_e67b677aa9_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l13869_e67b677aa9_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l13867_16d3416ad8_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l13868_c1ce2ed638_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l13863_67b0cd792d_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l13870_588dcb94cb_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l13870_588dcb94cb_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_246b96535c = False
def fn_boot_1_script_src_mjs_t2p_async_36478_36_246b96535c(state, local_t2p_l14206_ffaad01709_0, local_t2p_l14207_fb5fed17e1_1, local_t2p_l14208_931b8812ba_2, local_t2p_l14209_867a066faa_3, local_t2p_l14210_456befd04a_4, local_t2p_l14211_2a4bb48970_5, local_t2p_l14212_2c3171230e_6, local_t2p_l14213_c6ac140cfd_7, local_t2p_l14214_389bb66a79_8, local_t2p_l14215_60aa0895ca_9, local_t2p_l14216_525c04fad6_10, local_t2p_l14217_0091c54c07_11, local_t2p_l14218_5cb67881fe_12, local_t2p_l14219_d49a81e4e2_13, local_t2p_l14220_abd19b1643_14, local_t2p_l14221_bf41a99e80_15, local_t2p_l14222_1be8972f82_16, local_t2p_l14223_8aad30726a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36478_36_246b96535c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_246b96535c, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_246b96535c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_246b96535c = True
    with state._heap.frame(state, (local_t2p_l14206_ffaad01709_0, local_t2p_l14207_fb5fed17e1_1, local_t2p_l14208_931b8812ba_2, local_t2p_l14209_867a066faa_3, local_t2p_l14210_456befd04a_4, local_t2p_l14211_2a4bb48970_5, local_t2p_l14212_2c3171230e_6, local_t2p_l14213_c6ac140cfd_7, local_t2p_l14214_389bb66a79_8, local_t2p_l14215_60aa0895ca_9, local_t2p_l14216_525c04fad6_10, local_t2p_l14217_0091c54c07_11, local_t2p_l14218_5cb67881fe_12, local_t2p_l14219_d49a81e4e2_13, local_t2p_l14220_abd19b1643_14, local_t2p_l14221_bf41a99e80_15, local_t2p_l14222_1be8972f82_16, local_t2p_l14223_8aad30726a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14223_8aad30726a_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14223_8aad30726a_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:36487:36489:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l14223_8aad30726a_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14206_ffaad01709_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14207_fb5fed17e1_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14208_931b8812ba_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14209_867a066faa_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14210_456befd04a_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14211_2a4bb48970_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14212_2c3171230e_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14213_c6ac140cfd_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14214_389bb66a79_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14215_60aa0895ca_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14216_525c04fad6_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14217_0091c54c07_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14218_5cb67881fe_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14219_d49a81e4e2_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14220_abd19b1643_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l14221_bf41a99e80_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l14222_1be8972f82_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_36478_36_130768d8bb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_36478_36_130768d8bb, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_36478_36_130768d8bb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3 = False
def fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3(state, local_t2p_l14402_15d2facd47_0, local_t2p_l14403_5283843297_1, local_t2p_l14404_5ea9018c5e_2, local_t2p_l14405_81629d957c_3, local_t2p_l14406_53aa94e71e_4, local_t2p_l14407_754972a211_5, local_t2p_l14408_c03f63b158_6, local_t2p_l14409_3c2a6829af_7, local_t2p_l14410_9b20c6fe73_8, local_t2p_l14411_4509dcbeaa_9, local_t2p_l14412_b76349a04f_10, local_t2p_l14413_5b55c20f91_11, local_t2p_l14414_1793d9e465_12, local_t2p_l14415_32fb70c050_13, local_t2p_l14416_8f616e8441_14, local_t2p_l14417_f61a830b67_15, local_t2p_l14418_b0ac8aac12_16, local_t2p_l14419_083b9bb2dd_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3 = True
    with state._heap.frame(state, (local_t2p_l14402_15d2facd47_0, local_t2p_l14403_5283843297_1, local_t2p_l14404_5ea9018c5e_2, local_t2p_l14405_81629d957c_3, local_t2p_l14406_53aa94e71e_4, local_t2p_l14407_754972a211_5, local_t2p_l14408_c03f63b158_6, local_t2p_l14409_3c2a6829af_7, local_t2p_l14410_9b20c6fe73_8, local_t2p_l14411_4509dcbeaa_9, local_t2p_l14412_b76349a04f_10, local_t2p_l14413_5b55c20f91_11, local_t2p_l14414_1793d9e465_12, local_t2p_l14415_32fb70c050_13, local_t2p_l14416_8f616e8441_14, local_t2p_l14417_f61a830b67_15, local_t2p_l14418_b0ac8aac12_16, local_t2p_l14419_083b9bb2dd_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14419_083b9bb2dd_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14419_083b9bb2dd_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("graphRows")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l14420_13c969e79a_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l14420_13c969e79a_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l14420_13c969e79a_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l14421_e28f1b1c30_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l14421_e28f1b1c30_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l14420_13c969e79a_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l14421_e28f1b1c30_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l14422_2555815710_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l14422_2555815710_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l14422_2555815710_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l14420_13c969e79a_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l14421_e28f1b1c30_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l14419_083b9bb2dd_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_36929")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l14423_19d760d0c5_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l14423_19d760d0c5_52)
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
                value_61 = local_t2p_l14419_083b9bb2dd_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l14402_15d2facd47_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l14403_5283843297_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l14404_5ea9018c5e_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l14405_81629d957c_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l14406_53aa94e71e_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l14407_754972a211_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l14408_c03f63b158_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l14409_3c2a6829af_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l14410_9b20c6fe73_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l14411_4509dcbeaa_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l14412_b76349a04f_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l14413_5b55c20f91_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l14414_1793d9e465_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l14415_32fb70c050_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l14416_8f616e8441_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l14417_f61a830b67_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l14418_b0ac8aac12_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36908_37_a4f3eabe44(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36908_37_a4f3eabe44, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36908_37_a4f3eabe44), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_0361f05239 = False
def fn_boot_1_script_src_mjs_t2p_async_36908_37_0361f05239(state, local_t2p_l14424_8d23eb889c_0, local_t2p_l14425_edcfcdc61d_1, local_t2p_l14426_0942107fca_2, local_t2p_l14427_adf5bb9fc0_3, local_t2p_l14428_a2c08bb396_4, local_t2p_l14429_1f2de884e2_5, local_t2p_l14430_eb5b7af2d6_6, local_t2p_l14431_adc94363ed_7, local_t2p_l14432_f7c769f15a_8, local_t2p_l14433_2cc9476d73_9, local_t2p_l14434_558b068718_10, local_t2p_l14435_3a31a6d9b6_11, local_t2p_l14436_019ec57eeb_12, local_t2p_l14437_256d1c2b88_13, local_t2p_l14438_b9df7f658a_14, local_t2p_l14439_2b7c5ed730_15, local_t2p_l14440_c8b350ef56_16, local_t2p_l14441_cb751f4861_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36908_37_0361f05239"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_0361f05239, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_0361f05239:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_0361f05239 = True
    with state._heap.frame(state, (local_t2p_l14424_8d23eb889c_0, local_t2p_l14425_edcfcdc61d_1, local_t2p_l14426_0942107fca_2, local_t2p_l14427_adf5bb9fc0_3, local_t2p_l14428_a2c08bb396_4, local_t2p_l14429_1f2de884e2_5, local_t2p_l14430_eb5b7af2d6_6, local_t2p_l14431_adc94363ed_7, local_t2p_l14432_f7c769f15a_8, local_t2p_l14433_2cc9476d73_9, local_t2p_l14434_558b068718_10, local_t2p_l14435_3a31a6d9b6_11, local_t2p_l14436_019ec57eeb_12, local_t2p_l14437_256d1c2b88_13, local_t2p_l14438_b9df7f658a_14, local_t2p_l14439_2b7c5ed730_15, local_t2p_l14440_c8b350ef56_16, local_t2p_l14441_cb751f4861_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14441_cb751f4861_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14424_8d23eb889c_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l14425_edcfcdc61d_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l14426_0942107fca_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l14427_adf5bb9fc0_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14428_a2c08bb396_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14429_1f2de884e2_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14430_eb5b7af2d6_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14431_adc94363ed_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14432_f7c769f15a_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14433_2cc9476d73_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14434_558b068718_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14435_3a31a6d9b6_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14436_019ec57eeb_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14437_256d1c2b88_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14438_b9df7f658a_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14439_2b7c5ed730_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14440_c8b350ef56_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_36908_37_57153534b3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_23746____daf99b5d85 = False
def fn_boot_1_script_src_mjs_t2p_fn_23746____daf99b5d85(state, local_t2p_l15246_7addb31966_0, local_t2p_l15247_44b9d5d9eb_1, local_t2p_l15248_d57812e047_2, local_t2p_l15249_dc7a6b93f0_3, local_t2p_l15250_168a728b02_4, local_t2p_l15251_8c19430968_5, local_t2p_l15252_8982afbbf3_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_23746____daf99b5d85"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_23746____daf99b5d85, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_23746____daf99b5d85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_23746____daf99b5d85 = True
    with state._heap.frame(state, (local_t2p_l15246_7addb31966_0, local_t2p_l15247_44b9d5d9eb_1, local_t2p_l15248_d57812e047_2, local_t2p_l15249_dc7a6b93f0_3, local_t2p_l15250_168a728b02_4, local_t2p_l15251_8c19430968_5, local_t2p_l15252_8982afbbf3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l15247_44b9d5d9eb_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("bootstrapIds")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l15253_f8adb679cd_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l15253_f8adb679cd_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l15253_f8adb679cd_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "has"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l15254_68af68c106_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l15254_68af68c106_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l15253_f8adb679cd_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l15254_68af68c106_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l15255_18df342704_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l15255_18df342704_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l15255_18df342704_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l15253_f8adb679cd_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l15254_68af68c106_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l15251_8c19430968_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l15256_6a25efac11_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l15256_6a25efac11_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("Error")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = "client-modules: replacing bootstrap module "
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l15251_8c19430968_5.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = " requires a page reload"
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_53, value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_49, value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _roots.keep(_Vector([value_60], 1))
                                local_t2p_l15257_bcd9199433_61 = _roots.bind(_Cell(value_61))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l15257_bcd9199433_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_46, value_65)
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
                    try:
                        value_67 = local_t2p_l15247_44b9d5d9eb_1.get()
                        local_t2p_l15258_9b4ddf8274_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l15258_9b4ddf8274_67)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l15258_9b4ddf8274_67
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "drop"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l15259_fbff032a2a_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l15259_fbff032a2a_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l15258_9b4ddf8274_67
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l15259_fbff032a2a_74
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l15260_acfcd6de7b_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l15260_acfcd6de7b_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l15260_acfcd6de7b_80
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l15258_9b4ddf8274_67
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = local_t2p_l15259_fbff032a2a_74
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        try:
                            value_88 = local_t2p_l15251_8c19430968_5.get()
                            value_89 = _Cell(value_88)
                            value_90 = local_t2p_l15252_8982afbbf3_6.get()
                            value_91 = _Cell(value_90)
                            value_92 = True
                            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                            value_94 = _Cell(value_93)
                            value_95 = _Vector([value_89, value_91, value_94], 3)
                            local_t2p_l15261_eaf0d74acd_95 = _roots.bind(_Cell(value_95))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_97 = _roots.keep(local_t2p_l15261_eaf0d74acd_95)
                        value_98 = value_97
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_102)
                raise _Return(value_102)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_24001____a98e38282a = False
def fn_boot_1_script_src_mjs_t2p_call_24001____a98e38282a(state, local_t2p_l15302_dc0ac5abc7_0, local_t2p_l15303_0ad6e8c792_1, local_t2p_l15304_34680097f0_2, local_t2p_l15305_fdfc90a23f_3, local_t2p_l15306_8770384f3f_4, local_t2p_l15307_32a3a05327_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_24001____a98e38282a"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_24001____a98e38282a, unit_4546ae49b926, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_24001____a98e38282a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_24001____a98e38282a = True
    with state._heap.frame(state, (local_t2p_l15302_dc0ac5abc7_0, local_t2p_l15303_0ad6e8c792_1, local_t2p_l15304_34680097f0_2, local_t2p_l15305_fdfc90a23f_3, local_t2p_l15306_8770384f3f_4, local_t2p_l15307_32a3a05327_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l15302_dc0ac5abc7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l15303_0ad6e8c792_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l15307_32a3a05327_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l15304_34680097f0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l15305_fdfc90a23f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l15307_32a3a05327_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_fn_24001____526f4492c0(state, value_8, value_10, value_12, value_14, value_16, value_21)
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
